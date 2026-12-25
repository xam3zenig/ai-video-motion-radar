# Implementation Plan: Ethical GitHub Activity & Community Automation (`xam3zenig`)

## Goal Description
Transform [xam3zenig (Max Ginez 3)](https://github.com/xam3zenig) from a mostly fork-only profile (0 followers, 29 contributions/year) into an active, respected open-source builder and community contributor in **AI Video / Motion Graphics, Local LLMs, and Trading Automation**—without resorting to spam, fake engagement, or empty commits.

We will build a **two-part automation system** on top of the existing scaffold in [D:\OpenCode Projects\_myGithub repo](file:///D:/OpenCode%20Projects/_myGithub%20repo):
1. **Autonomous Value Publishing (GitHub Actions):** Daily automated curation of real open-source releases/trending tools in your niche (`ai-video-motion-radar`), plus automated profile README stats updates.
2. **Human-in-the-Loop (HITL) Community Scout (`Outbox_For_Approval/`):** An automated daily scout that finds `good first issue`, `help wanted`, and unanswered community questions across your starred/forked repos, drafts respectful, high-signal responses or PR fixes locally, and lets you review & publish with one command via GitHub CLI (`gh`).

---

## User Review Required

> [!IMPORTANT]
> **Anti-Spam & GitHub Policy Guardrail:**
> Automated **unsupervised** commenting, opening PRs, auto-following, or auto-starring other users' repos violates GitHub's Acceptable Use Policies and damages reputation.
> - **Fully Automated:** Repo maintenance, niche radar digests, stats updates, and *reading/scouting* issues + drafting replies locally.
> - **Human-Approved (1-Click):** Actually posting comments, opening PRs, or following people—staged in `Outbox_For_Approval/` for your quick sign-off.

> [!WARNING]
> **Prerequisites Not Yet Configured Locally:**
> - `gh` (GitHub CLI) is not installed on this machine.
> - `git config --global user.name` and `user.email` are currently unset.
> - `D:\OpenCode Projects\_myGithub repo` is not yet initialized as a Git repository.

---

## Open Questions

Before we begin execution, please confirm:
1. **Primary Niche Focus:** Should the daily automated radar & community scout focus primarily on **AI Video & Motion Graphics** (Remotion, HyperFrames, FFmpeg, Claude motion tools), or also include **Local LLMs (`colibri`)** and **MQL5/Trading Bots**?
2. **GitHub CLI Installation:** May we install GitHub CLI (`winget install --id GitHub.cli`) and walk you through `gh auth login` (browser OAuth) once so our automation scripts can interact with your account securely?
3. **First Original Repos to Pin:** In `90-day-plan/push-scripts.md`, `Video prompt builder` and `herk-edit-kit-main` were noted alongside `original-projects/ai-video-motion`. Which 2–3 original projects do you want published and pinned first?

---

## Proposed Architecture

```mermaid
flowchart LR
    A["Scheduled Trigger\n(GitHub Actions + /schedule)"] --> B["Niche Radar Script\n(GitHub Search & Releases API)"]
    A --> C["Community Scout\n(Issues & Discussions on Starred/Forked Repos)"]
    B --> D["Update ai-video-motion-radar\n(Daily Digest + Auto-Commit)"]
    C --> E["Draft Helpful Replies & PRs\n(Outbox_For_Approval/)"]
    E --> F{"Human Review\n(Max approves)"}
    F -->|Approve| G["Post via gh CLI\n(PR / Issue Comment)"]
    D --> H["Profile README\n(xam3zenig/xam3zenig)"]
```

---

## Proposed Changes

### 1. Environment & GitHub Identity Setup
- Install `gh` CLI (`winget install --id GitHub.cli`) and configure `git config --global user.name "Max Ginez 3"` and `user.email "xam3zenig@gmail.com"`.
- Initialize `D:\OpenCode Projects\_myGithub repo` as a Git repository and push to a dedicated repo (e.g., `xam3zenig/90-day-build-log`).

---

### 2. Profile & Original Portfolio (`xam3zenig/xam3zenig`)
#### [MODIFY] [README.md](file:///D:/OpenCode%20Projects/_myGithub%20repo/profile/README.md)
- Upgrade the existing draft in `profile/README.md` with:
  - Clear positioning: **Maxmedia Enterprise (Panabo City, Davao)** — AI Video & Motion Graphics, Agentic Workflows, and Open-Source Tooling.
  - Dynamic **Latest Radar Highlights** section (auto-updated by GitHub Actions).
  - Clean links to your original pinned repositories (replacing the 6 forked repos currently pinned).
- Push `profile/` to `https://github.com/xam3zenig/xam3zenig` so it renders live on your GitHub profile.

---

### 3. Automated Daily Value Engine (`ai-video-motion-radar`)
#### [NEW] `scripts/update_radar.py`
- A lightweight Python script (zero external paid APIs—uses GitHub's public REST API / `gh api`) that:
  1. Queries trending & newly released repos/tools in `ai-video`, `remotion`, `motion-graphics`, `ffmpeg`, and `local-llm`.
  2. Formats a clean, deduplicated daily/weekly Markdown digest (`RADAR.md` + `README.md` table) with stars, license, and a short summary.
  3. Commits and pushes **only when new items are found** (no empty/fake commits).
#### [NEW] `.github/workflows/daily-radar.yml`
- Runs daily at `09:00 UTC+8` (`01:00 UTC`) on GitHub Actions, keeping your repository genuinely useful to other builders who will star & follow for curated discoveries.

---

### 4. Community Contribution Scout & `Outbox_For_Approval/`
#### [NEW] `scripts/community_scout.py`
- Scans open issues (`good first issue`, `help wanted`, `question`, `documentation`) across your ~28 starred/forked repositories and top niche repos.
- Filters for recent, unanswered, respectful opportunities where you can genuinely help.
- Writes structured draft files to `Outbox_For_Approval/YYYY-MM-DD-<repo>-issue-<num>.md` containing:
  - Issue link & context
  - Suggested helpful, respectful comment or fix plan
  - Ready-to-run `gh issue comment` / `gh pr create` command
#### [NEW] `scripts/publish_approved.ps1`
- Interactive PowerShell helper that lets you review each draft in `Outbox_For_Approval/`, edit if needed, and type `y` to post via `gh`, then archives the posted item to `_Logs/posted/`.

---

### 5. Recurring Antigravity Schedule
- Once verified, configure an optional Antigravity `/schedule` (or Windows Task Scheduler job) to run `community_scout.py` daily at 08:30 UTC+8 so your `Outbox_For_Approval/` is ready every morning.

---

## Verification Plan

### Automated Tests
1. **Git & GitHub CLI Check:**
   ```powershell
   gh auth status
   git config --global --list
   ```
2. **Dry-Run Radar Script:**
   ```powershell
   python scripts/update_radar.py --dry-run
   ```
   Verify valid Markdown output, rate-limit handling, and zero empty commits.
3. **Dry-Run Community Scout:**
   ```powershell
   python scripts/community_scout.py --limit 5 --dry-run
   ```
   Verify it outputs clean, respectful drafts into `Outbox_For_Approval/` without making any write API calls.

### Manual Verification
1. Visit `https://github.com/xam3zenig` in the browser and confirm:
   - The new `xam3zenig/xam3zenig` Profile README is visible.
   - Original repositories are pinned instead of only forks.
2. Trigger the `daily-radar.yml` GitHub Action manually (`workflow_dispatch`) and confirm it commits a real digest update.
3. Review 1 draft in `Outbox_For_Approval/` and approve it with `publish_approved.ps1` to confirm end-to-end posting works cleanly.
