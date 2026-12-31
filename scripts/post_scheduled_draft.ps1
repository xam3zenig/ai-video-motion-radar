<#
.SYNOPSIS
    Posts one specific approved draft from Outbox_For_Approval/, logs it to _Logs/YYYY-MM-DD.md,
    and deletes the draft file (and optional one-shot Scheduled Task) once posted cleanly.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$DraftFileName,

    [string]$TaskNameToRemove = ""
)

$ErrorActionPreference = "Stop"
$RootDir = Split-Path -Parent $PSScriptRoot
$OutboxDir = Join-Path $RootDir "Outbox_For_Approval"
$LogsDir = Join-Path $RootDir "_Logs"
$DraftPath = Join-Path $OutboxDir $DraftFileName
$gh = "C:\Program Files\GitHub CLI\gh.exe"
$Today = (Get-Date).ToString("yyyy-MM-dd")
$NowStr = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss zzz")
$LogFile = Join-Path $LogsDir "$Today.md"

New-Item -ItemType Directory -Force -Path $LogsDir | Out-Null

if (-not (Test-Path $DraftPath)) {
    Write-Warning "Draft not found (already deleted or moved): $DraftPath"
    exit 0
}

$Raw = Get-Content -Path $DraftPath -Raw -Encoding UTF8
if ($Raw -notmatch "repo:\s*(.+)" ) { throw "Missing repo metadata in $DraftFileName" }
$Repo = $Matches[1].Trim()
if ($Raw -notmatch "issue_number:\s*(\d+)") { throw "Missing issue_number metadata in $DraftFileName" }
$IssueNum = $Matches[1].Trim()
if ($Raw -notmatch "(?s)## Draft Reply \(Edit Before Approving\)\r?\n(.+?)\r?\n## Approval Command") {
    throw "Could not parse Draft Reply in $DraftFileName"
}
$ReplyBody = $Matches[1].Trim()

$CommentUrl = (& $gh issue comment $IssueNum --repo $Repo --body $ReplyBody 2>&1 | Out-String).Trim()
if ($LASTEXITCODE -ne 0) {
    $ErrEntry = @"
## Scheduled Post FAILED ($NowStr)
- **Draft:** ``$DraftFileName``
- **Target:** ``$Repo #$IssueNum``
- **Error:** ``$CommentUrl``

---

"@
    Add-Content -Path $LogFile -Value $ErrEntry -Encoding UTF8
    throw "gh issue comment failed: $CommentUrl"
}

# Record handled key so community_scout.py never re-stages this issue, then delete draft
$HandledFile = Join-Path $LogsDir "handled_keys.txt"
$IssueKey = "$($Repo -replace '/', '__')-issue-$IssueNum"
Add-Content -Path $HandledFile -Value $IssueKey -Encoding UTF8
Remove-Item -Path $DraftPath -Force

$OkEntry = @"
## Scheduled Community Reply Posted ($NowStr)
- **Target:** [$Repo #$IssueNum](https://github.com/$Repo/issues/$IssueNum)
- **Draft Removed:** ``$DraftFileName`` (deleted from ``Outbox_For_Approval/``)
- **Comment URL:** $CommentUrl
- **Posted Message:**
> $($ReplyBody -replace "`r?`n", "`n> ")

---

"@

if (-not (Test-Path $LogFile)) {
    $Header = @"
# Daily GitHub Activity Log — $Today

**Account:** [xam3zenig (Max Ginez 3)](https://github.com/xam3zenig)  
**Workspace:** ``D:\OpenCode Projects\_myGithub repo``

---

"@
    Set-Content -Path $LogFile -Value ($Header + $OkEntry) -Encoding UTF8
} else {
    Add-Content -Path $LogFile -Value $OkEntry -Encoding UTF8
}

if ($TaskNameToRemove) {
    Unregister-ScheduledTask -TaskName $TaskNameToRemove -Confirm:$false -ErrorAction SilentlyContinue
}

Write-Host "[OK] Posted $Repo #$IssueNum, logged to $LogFile, and cleaned up $DraftFileName."
