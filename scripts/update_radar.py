#!/usr/bin/env python3
"""
Daily Niche Open-Source Radar for xam3zenig.
Queries GitHub's public Search API for active repositories in:
- AI Video & Motion Graphics
- Local LLMs & Agent Tooling
- Algorithmic Trading (MQL5 / MT5)

Updates RADAR.md and data/radar_history.json only when new repositories are found.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
RADAR_MD = ROOT_DIR / "RADAR.md"
HISTORY_JSON = ROOT_DIR / "data" / "radar_history.json"

TOPICS = [
    ("AI Video & Motion Graphics", "remotion OR ffmpeg video motion"),
    ("Local LLMs & Coding Agents", "local llm llama.cpp coding agent"),
    ("Algorithmic Trading (MQL5 / MT5)", "mql5 OR metatrader5"),
]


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


def github_get(url: str, token: str | None) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "xam3zenig-radar-bot/1.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def load_history() -> dict:
    if HISTORY_JSON.exists():
        return json.loads(HISTORY_JSON.read_text(encoding="utf-8"))
    return {"seen": {}, "last_updated": None}


def fetch_repos(query: str, pushed_since: str, per_page: int, token: str | None) -> list[dict]:
    full_q = f"{query} pushed:>={pushed_since} stars:>=5 fork:false"
    params = urllib.parse.urlencode(
        {"q": full_q, "sort": "updated", "order": "desc", "per_page": per_page}
    )
    url = f"https://api.github.com/search/repositories?{params}"
    data = github_get(url, token)
    return data.get("items", [])


def render_markdown(categories: list[tuple[str, list[dict]]], updated_utc: str) -> str:
    lines = [
        "# Open-Source Niche Radar",
        "",
        f"*Last updated: {updated_utc} · Curated automatically for [xam3zenig](https://github.com/xam3zenig)*",
        "",
        "Discoveries across **AI Video & Motion Graphics**, **Local LLMs & Coding Agents**, and **Algorithmic Trading**.",
        "",
    ]
    for title, repos in categories:
        lines.append(f"## {title}")
        lines.append("")
        if not repos:
            lines.append("_No new repositories matched this cycle._")
            lines.append("")
            continue
        lines.append("| Repository | Stars | Language | License | Summary |")
        lines.append("|---|---:|---|---|---|")
        for r in repos:
            full_name = r["full_name"]
            url = r["html_url"]
            stars = r.get("stargazers_count", 0)
            lang = r.get("language") or "—"
            lic = (r.get("license") or {}).get("spdx_id") or "—"
            desc = (r.get("description") or "No description").replace("|", "\\|").strip()
            if len(desc) > 110:
                desc = desc[:107] + "..."
            lines.append(f"| [{full_name}]({url}) | {stars:,} | {lang} | {lic} | {desc} |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Update RADAR.md with active niche repos.")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing files.")
    parser.add_argument("--limit", type=int, default=5, help="Max repos per category.")
    parser.add_argument("--days", type=int, default=14, help="Lookback window in days.")
    args = parser.parse_args()

    token = get_github_token()
    pushed_since = (datetime.now(timezone.utc) - timedelta(days=args.days)).strftime("%Y-%m-%d")
    updated_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    history = load_history()
    seen: dict = history.get("seen", {})
    categories: list[tuple[str, list[dict]]] = []
    new_count = 0

    for title, query in TOPICS:
        try:
            items = fetch_repos(query, pushed_since, args.limit, token)
        except urllib.error.HTTPError as err:
            print(f"[WARN] GitHub API error for '{title}': {err.code} {err.reason}")
            items = []
        categories.append((title, items))
        for item in items:
            key = item["full_name"]
            if key not in seen:
                new_count += 1
            seen[key] = {
                "url": item["html_url"],
                "stars": item.get("stargazers_count", 0),
                "last_seen": updated_utc,
            }

    md_content = render_markdown(categories, updated_utc)

    if args.dry_run:
        print(f"[DRY-RUN] Found {new_count} new repos across {len(TOPICS)} categories.")
        print(md_content[:1200])
        return 0

    if new_count == 0 and RADAR_MD.exists():
        print("[INFO] No new repositories found; skipping write to avoid empty commits.")
        return 0

    HISTORY_JSON.parent.mkdir(parents=True, exist_ok=True)
    HISTORY_JSON.write_text(
        json.dumps({"seen": seen, "last_updated": updated_utc}, indent=2),
        encoding="utf-8",
    )
    RADAR_MD.write_text(md_content, encoding="utf-8")
    print(f"[OK] Updated RADAR.md ({new_count} new repositories recorded).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
