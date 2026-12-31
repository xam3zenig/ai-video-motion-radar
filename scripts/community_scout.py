#!/usr/bin/env python3
"""
Community Contribution Scout for xam3zenig (Read-Only + Draft Outbox).
Scans starred & forked repositories for beginner-friendly / unanswered open issues
('good first issue', 'help wanted', 'documentation', 'question') and writes
human-reviewable drafts to Outbox_For_Approval/.

Never posts anything automatically.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUTBOX_DIR = ROOT_DIR / "Outbox_For_Approval"
POSTED_DIR = ROOT_DIR / "_Logs" / "posted"
HANDLED_KEYS_FILE = ROOT_DIR / "_Logs" / "handled_keys.txt"

DEFAULT_USERNAME = "xam3zenig"
TARGET_LABELS = ("good first issue", "help wanted", "documentation", "question")


def get_known_issue_keys() -> set[str]:
    """Return 'owner__repo-issue-N' keys already staged, posted, or handled."""
    known: set[str] = set()
    for folder in (OUTBOX_DIR, POSTED_DIR):
        if not folder.exists():
            continue
        for md in folder.glob("*.md"):
            # Filenames follow YYYY-MM-DD-owner__repo-issue-N.md
            parts = md.stem.split("-", 3)
            if len(parts) == 4:
                known.add(parts[3])
    if HANDLED_KEYS_FILE.exists():
        for line in HANDLED_KEYS_FILE.read_text(encoding="utf-8").splitlines():
            key = line.strip()
            if key:
                known.add(key)
    return known


def get_github_token() -> str | None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip()
    for gh_bin in ("gh", r"C:\Program Files\GitHub CLI\gh.exe"):
        try:
            res = subprocess.run(
                [gh_bin, "auth", "token"],
                capture_output=True,
                text=True,
                timeout=5,
                check=False,
            )
            if res.returncode == 0 and res.stdout.strip():
                return res.stdout.strip()
        except FileNotFoundError:
            continue
    return None


def github_get(url: str, token: str | None) -> object:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "xam3zenig-community-scout/1.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_candidate_repos(username: str, token: str | None, max_repos: int = 15) -> list[str]:
    repos: list[str] = []
    # 1. Starred repos
    try:
        starred = github_get(
            f"https://api.github.com/users/{username}/starred?per_page={max_repos}",
            token,
        )
        for r in starred:
            if isinstance(r, dict) and r.get("full_name"):
                repos.append(r["full_name"])
    except urllib.error.HTTPError as err:
        print(f"[WARN] Could not fetch starred repos: {err.code} {err.reason}")

    # 2. Upstream parents of forked repos
    try:
        own = github_get(
            f"https://api.github.com/users/{username}/repos?type=forks&sort=updated&per_page={max_repos}",
            token,
        )
        for r in own:
            if isinstance(r, dict) and r.get("fork"):
                detail = github_get(r["url"], token)
                parent = (detail.get("parent") or {}).get("full_name")
                if parent and parent not in repos:
                    repos.append(parent)
    except urllib.error.HTTPError as err:
        print(f"[WARN] Could not fetch forked repo parents: {err.code} {err.reason}")

    return repos[:max_repos]


def find_open_issues(repo_full_name: str, token: str | None, per_repo: int = 5) -> list[dict]:
    url = f"https://api.github.com/repos/{repo_full_name}/issues?state=open&sort=updated&per_page={per_repo}"
    try:
        items = github_get(url, token)
    except urllib.error.HTTPError:
        return []

    matches: list[dict] = []
    for item in items:
        if not isinstance(item, dict) or "pull_request" in item:
            continue
        title = item.get("title") or ""
        body_raw = (item.get("body") or "").strip()
        lower_title = title.lower()
        if (
            lower_title.startswith("[showcase]")
            or lower_title.startswith("[bot]")
            or "your video title" in lower_title
            or len(body_raw) < 25
        ):
            continue
        labels = [lb.get("name", "").lower() for lb in item.get("labels", [])]
        comments = item.get("comments", 0)
        if comments <= 2 or any(lbl in TARGET_LABELS for lbl in labels):
            matches.append(
                {
                    "repo": repo_full_name,
                    "number": item["number"],
                    "title": title,
                    "url": item["html_url"],
                    "comments": comments,
                    "labels": labels,
                    "body": (item.get("body") or "")[:400].strip(),
                }
            )
    return matches


def write_draft(issue: dict, today_str: str) -> Path:
    safe_repo = issue["repo"].replace("/", "__")
    filename = f"{today_str}-{safe_repo}-issue-{issue['number']}.md"
    path = OUTBOX_DIR / filename
    labels_str = ", ".join(issue["labels"]) if issue["labels"] else "none"
    content = f"""---
repo: {issue['repo']}
issue_number: {issue['number']}
issue_url: {issue['url']}
status: pending_approval
---

# Contribution Opportunity: {issue['repo']} #{issue['number']}

- **Title:** {issue['title']}
- **URL:** {issue['url']}
- **Labels:** {labels_str}
- **Existing comments:** {issue['comments']}

## Issue Excerpt
> {issue['body'] or '(No description provided)'}

## Draft Reply (Edit Before Approving)
Hi! Thanks for raising this — I'd love to help look into it.
Could you share which OS/runtime version you're using so I can reproduce this cleanly and submit a fix or documentation update?

## Approval Command
```powershell
gh issue comment {issue['number']} --repo {issue['repo']} --body-file "<edited_reply.txt>"
```
"""
    path.write_text(content, encoding="utf-8")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description="Scout respectful GitHub contribution opportunities.")
    parser.add_argument("--username", default=DEFAULT_USERNAME)
    parser.add_argument("--limit", type=int, default=5, help="Max drafts to generate.")
    parser.add_argument("--dry-run", action="store_true", help="Print findings without writing files.")
    args = parser.parse_args()

    token = get_github_token()
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    repos = get_candidate_repos(args.username, token)
    known_keys = get_known_issue_keys()
    print(f"[INFO] Scanning {len(repos)} starred/upstream repos for {args.username}...")

    collected: list[dict] = []
    for repo in repos:
        if len(collected) >= args.limit:
            break
        issues = find_open_issues(repo, token, per_repo=10)
        for iss in issues:
            key = f"{iss['repo'].replace('/', '__')}-issue-{iss['number']}"
            if key in known_keys:
                continue
            collected.append(iss)
            known_keys.add(key)
            break

    if args.dry_run:
        print(f"[DRY-RUN] Found {len(collected)} candidate issues:")
        for iss in collected:
            print(f"  - {iss['repo']}#{iss['number']}: {iss['title']} ({iss['url']})")
        return 0

    OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
    for iss in collected:
        out_path = write_draft(iss, today_str)
        print(f"[DRAFT] {out_path.name}")

    print(f"[OK] Staged {len(collected)} drafts in {OUTBOX_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
