# Daily GitHub Habit for Vibe Coders

**Topic:** A simple, daily routine to stay active on GitHub  
**Audience:** Total beginners, non-programmers, vibe coders  
**Date:** 2026-11-06  
**Version:** v1  
**Location:** `MENTOR_GUIDES/Daily GitHub Habit for Vibe Coders 2026-11-06 v1.md`

---

## 1. Why a daily habit matters

GitHub shows a **contribution graph** on your profile — a calendar with green squares. Each green square means you did something on GitHub that day.

When your graph has green squares every day, it tells people:
- You show up consistently.
- You are actively building.
- You are someone worth following and collaborating with.

You do not need to build a huge project every day. You just need to touch GitHub once.

## 2. The 30-minute daily routine

Do these three steps every day. Total time: about 30 minutes.

### Step 1 — Star one repo (5 minutes)

1. Go to `https://github.com/search`
2. Search for something you like, for example: `ai video motion graphics`
3. Find a repo that looks interesting
4. Click the **Star** (⭐) button

**Why:** Starring is public. It tells visitors what you care about and adds to your activity feed.

### Step 2 — Commit to your build log (15 minutes)

1. Open PowerShell and go to your build log folder:
   ```powershell
   cd "D:\OpenCode Projects\_myGithub repo\90-day-plan\build-log"
   ```
2. Copy the template:
   ```powershell
   copy day-template.md day-XX.md
   ```
   (Replace `XX` with today's day number, padded with a zero: `day-02`, `day-03`, etc.)
3. Open `day-XX.md` in Notepad or your editor
4. Fill in:
   - What you did today
   - What you learned
   - Any GitHub actions (starred repo, pushed code, commented on issue)
5. Save the file
6. Run:
   ```powershell
   git add day-XX.md
   git commit -m "build log: day XX"
   git push
   ```

**Why:** A daily commit is the strongest signal that you are active. It keeps your contribution graph green.

### Step 3 — Engage upstream (10 minutes)

Pick one of your forked repos (for example, `claude-motion`, `free247editor`, or `hyperframes`):

1. Go to the upstream repo on GitHub
2. Look at the **Issues** tab
3. Either open a new issue (bug report, idea, question) or comment on an existing one

**Why:** Contributions show you collaborate, not just collect. Issues and PRs appear in your activity feed.

## 3. Minimum viable day

If you only have 10 minutes, do **only Step 2** — commit one file to your build log. Even a one-sentence entry keeps your streak alive.

## 4. Weekly rhythm (Sunday review)

| Day | Action |
|-----|--------|
| Monday | Plan the week's build-log topics |
| Wednesday | Open or comment on one upstream issue/PR |
| Friday | Star repos, check your contribution graph |
| Sunday | Update `progress-tracker.md`, pin/unpin repos if needed |

## 5. What counts as a "GitHub action"

Any of these keeps your streak alive:
- Commit to any repo (yours or a fork)
- Push code to GitHub
- Open, close, or comment on an issue
- Open, review, or comment on a pull request
- Star or unstar a repository
- Create or edit a GitHub Discussion
- Edit a wiki page

## 6. If you miss a day

Do not quit. The next day, commit twice (note the missed day, then today's day) and write about the gap in your tracker. The goal is consistency, not perfection — but aim for zero gaps.

## 7. Your 90-day targets

By Day 90, you want:
- [ ] 90 consecutive days with at least one GitHub action
- [ ] 3+ original repositories
- [ ] 10+ followers
- [ ] 10+ stars received on your repos
- [ ] 6 pinned repos showing original work
- [ ] Zero gaps in your contribution graph

## 8. Files referenced

- `D:\OpenCode Projects\_myGithub repo\90-day-plan\daily-routine.md` — the full 30-minute script
- `D:\OpenCode Projects\_myGithub repo\90-day-plan\build-log/day-template.md` — copy this for each new day
- `D:\OpenCode Projects\_myGithub repo\90-day-plan\tracking/progress-tracker.md` — weekly metrics log
- `D:\OpenCode Projects\_myGithub repo\90-day-plan\overview.md` — the complete 90-day plan
