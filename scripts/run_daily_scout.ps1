<#
.SYNOPSIS
    Daily local GitHub automation runner for xam3zenig (9:00 AM PH time).
.DESCRIPTION
    1. Syncs latest Radar updates from origin/main (git pull --ff-only).
    2. Runs community_scout.py to stage new, deduplicated drafts in Outbox_For_Approval/.
    3. Appends a structured daily status summary to _Logs/YYYY-MM-DD.md.
#>

[CmdletBinding()]
param(
    [int]$Limit = 3
)

$ErrorActionPreference = "Continue"
$RootDir = Split-Path -Parent $PSScriptRoot
$OutboxDir = Join-Path $RootDir "Outbox_For_Approval"
$LogsDir = Join-Path $RootDir "_Logs"
$Today = (Get-Date).ToString("yyyy-MM-dd")
$NowStr = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss zzz")
$LogFile = Join-Path $LogsDir "$Today.md"

New-Item -ItemType Directory -Force -Path $LogsDir | Out-Null
New-Item -ItemType Directory -Force -Path $OutboxDir | Out-Null

Push-Location $RootDir

# 1. Sync latest remote Radar commits cleanly
$PullOut = git pull --ff-only origin main 2>&1 | Out-String

# 2. Run read-only Community Scout (skips already staged/posted issues)
$ScoutOut = python (Join-Path $RootDir "scripts\community_scout.py") --limit $Limit 2>&1 | Out-String

Pop-Location

# 3. Collect current pending drafts for visibility
$PendingFiles = Get-ChildItem -Path $OutboxDir -Filter "*.md" -ErrorAction SilentlyContinue | Sort-Object Name
$PendingLines = @()
foreach ($File in $PendingFiles) {
    $Raw = Get-Content -Path $File.FullName -Raw -ErrorAction SilentlyContinue
    $Title = "(Untitled)"
    $Url = ""
    if ($Raw -match "\*\*Title:\*\*\s*(.+)") { $Title = $Matches[1].Trim() }
    if ($Raw -match "\*\*URL:\*\*\s*(.+)") { $Url = $Matches[1].Trim() }
    $PendingLines += "- ``$($File.Name)`` — $Title ($Url)"
}
if ($PendingLines.Count -eq 0) {
    $PendingSection = "- No pending drafts in ``Outbox_For_Approval/``."
} else {
    $PendingSection = $PendingLines -join "`n"
}

$Entry = @"
## Automated Morning Run ($NowStr)

### Sync (`git pull --ff-only origin main`)
``````text
$($PullOut.Trim())
``````

### Community Scout (`community_scout.py --limit $Limit`)
``````text
$($ScoutOut.Trim())
``````

### Pending Drafts Requiring Max's Approval ($($PendingFiles.Count) total)
$PendingSection

---

"@

if (-not (Test-Path $LogFile)) {
    $Header = @"
# Daily GitHub Activity Log — $Today

**Account:** [xam3zenig (Max Ginez 3)](https://github.com/xam3zenig)  
**Workspace:** ``D:\OpenCode Projects\_myGithub repo``

---

"@
    Set-Content -Path $LogFile -Value ($Header + $Entry) -Encoding UTF8
} else {
    Add-Content -Path $LogFile -Value $Entry -Encoding UTF8
}

Write-Host "[OK] Daily scout finished and logged to $LogFile"
