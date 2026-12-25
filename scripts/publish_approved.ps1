<#
.SYNOPSIS
    Review and publish approved GitHub issue comments from Outbox_For_Approval/.
.DESCRIPTION
    Human-in-the-loop helper: displays each pending draft, lets you approve, skip,
    or quit, posts via `gh issue comment` only after explicit 'y' confirmation,
    and archives posted drafts to _Logs/posted/.
#>

[CmdletBinding()]
param()

$RootDir = Split-Path -Parent $PSScriptRoot
$OutboxDir = Join-Path $RootDir "Outbox_For_Approval"
$PostedDir = Join-Path $RootDir "_Logs\posted"

if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    Write-Error "GitHub CLI (gh) is not installed or not in PATH. Run: winget install --id GitHub.cli"
    exit 1
}

if (-not (Test-Path $OutboxDir)) {
    Write-Host "No Outbox_For_Approval directory found. Run scripts/community_scout.py first."
    exit 0
}

$Drafts = Get-ChildItem -Path $OutboxDir -Filter "*.md" | Sort-Object Name
if ($Drafts.Count -eq 0) {
    Write-Host "Outbox_For_Approval is empty. Nothing to review."
    exit 0
}

New-Item -ItemType Directory -Force -Path $PostedDir | Out-Null

foreach ($Draft in $Drafts) {
    $Raw = Get-Content -Path $Draft.FullName -Raw
    if ($Raw -notmatch "repo:\s*(.+)" -or $Raw -notmatch "issue_number:\s*(\d+)") {
        Write-Warning "Skipping $($Draft.Name): missing repo or issue_number metadata."
        continue
    }
    $Repo = $Matches[1].Trim()
    $Raw -match "issue_number:\s*(\d+)" | Out-Null
    $IssueNum = $Matches[1].Trim()

    if ($Raw -match "(?s)## Draft Reply \(Edit Before Approving\)\r?\n(.+?)\r?\n## Approval Command") {
        $ReplyBody = $Matches[1].Trim()
    } else {
        Write-Warning "Skipping $($Draft.Name): could not parse Draft Reply section."
        continue
    }

    Write-Host "`n========================================" -ForegroundColor Cyan
    Write-Host "Draft: $($Draft.Name)" -ForegroundColor Cyan
    Write-Host "Target: $Repo #$IssueNum" -ForegroundColor Yellow
    Write-Host "Reply:`n$ReplyBody"
    Write-Host "========================================" -ForegroundColor Cyan

    $Choice = Read-Host "Action: [y] Post comment, [s] Skip, [q] Quit"
    if ($Choice -eq "q") { break }
    if ($Choice -ne "y") { continue }

    gh issue comment $IssueNum --repo $Repo --body $ReplyBody
    if ($LASTEXITCODE -eq 0) {
        Move-Item -Path $Draft.FullName -Destination (Join-Path $PostedDir $Draft.Name) -Force
        Write-Host "Posted and archived $($Draft.Name)." -ForegroundColor Green
    } else {
        Write-Warning "gh issue comment failed for $Repo #$IssueNum. Draft kept in Outbox."
    }
}
