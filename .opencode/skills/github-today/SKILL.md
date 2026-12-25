---
name: github-today
description: Surfaces your daily GitHub routine and 90-day plan tasks when you type "today". Installed locally in your repo at D:\OpenCode Projects\_myGithub repo\.opencode\skills\github-today.
license: MIT
compatibility: opencode
---

## Trigger

This skill activates when you type exactly `today` (case-insensitive) as a standalone message.

## Your Project Context

You are working in `D:\OpenCode Projects\_myGithub repo\` which contains:

| Folder | Purpose |
|--------|---------|
| `90-day-plan` | Your 90-day GitHub plan (daily routine, build log, tracking, phases) |
| `curated-forks` | Curated fork collections |
| `MENTOR_GUIDES` | Beginner guides for GitHub / vibe coding |
| `original-projects` | Your original projects (e.g., ai-video-motion) |
| `profile` | Your GitHub profile repo (README, CLAUDE.md, AGENTS.md) |
| `_Docs` | Documentation (e.g., Github Repo Audit.md) |

---

## Daily Routine (from 90-day-plan/daily-routine.md)

**Goal:** Never break the chain. Do at least one GitHub action daily (~30 min).

| Step | Action | Time | GitHub activity |
|------|--------|------|-----------------|
| 1 | Star 1 repo in AI video / motion graphics | 5 min | Star (public signal) |
| 2 | Commit 1 file to your `90-day-build-log` | 15 min | Commit (keeps graph green) |
| 3 | Open / comment on 1 issue or PR upstream | 10 min | Issue / PR (collaboration) |

**Minimum viable day:** If you only have 10 minutes, do **Step 2 only** — commit to your build log. A single commit keeps your streak alive.

### Step 1 — Star (5 min)
1. Go to https://github.com/search?q=ai+video+motion+graphics&type=repositories
2. Find a repo you genuinely find interesting
3. Click **Star**

### Step 2 — Commit to Build Log (15 min)
1. Open your local `D:\OpenCode Projects\_myGithub repo\90-day-plan\build-log\` folder
2. Copy `day-template.md` to `day-XX.md` (XX = today's day number)
3. Fill in: what you did, what you learned, one link
4. Commit and push:
   ```powershell
   cd "D:\OpenCode Projects\_myGithub repo\90-day-plan\build-log"
   git add .
   git commit -m "build log: day XX"
   git push
   ```

### Step 3 — Engage Upstream (10 min)
Pick one of your forked repos (e.g., `claude-motion`, `free247editor`, `hyperframes`):
1. Open the upstream repo on GitHub
2. Browse open Issues
3. Either open a new issue or comment on an existing one

---

## Week Targets (from 90-day-plan/tracking/progress-tracker.md)

**Day 90 targets:**
- [ ] 90 consecutive days with a GitHub action
- [ ] 3+ original repositories
- [ ] 10+ followers
- [ ] 10+ stars received
- [ ] 6 pinned repos showing builder activity
- [ ] Zero gaps in contribution graph

---

## Local File Paths

| File | Path |
|------|------|
| Daily routine | `D:\OpenCode Projects\_myGithub repo\90-day-plan\daily-routine.md` |
| Build log folder | `D:\OpenCode Projects\_myGithub repo\90-day-plan\build-log\` |
| Day template | `D:\OpenCode Projects\_myGithub repo\90-day-plan\build-log\day-template.md` |
| Progress tracker | `D:\OpenCode Projects\_myGithub repo\90-day-plan\tracking\progress-tracker.md` |
| Push scripts | `D:\OpenCode Projects\_myGithub repo\90-day-plan\push-scripts.md` |
| Overview | `D:\OpenCode Projects\_myGithub repo\90-day-plan\overview.md` |
| Github Repo Audit | `D:\OpenCode Projects\_myGithub repo\_Docs\Github Repo Audit.md` |

## Workflow

When triggered, return the Daily Routine checklist and Day 90 targets above, then ask which step you'd like help with next (e.g., drafting a commit message, copying the day template, or finding a repo to star).
