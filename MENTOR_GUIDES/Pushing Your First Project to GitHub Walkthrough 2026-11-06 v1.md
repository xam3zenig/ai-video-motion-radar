# Pushing Your First Project to GitHub — Walkthrough

**Topic:** Detailed walkthrough of pushing `Video prompt builder` to GitHub  
**Audience:** Total beginners doing vibe coding  
**Date:** 2026-11-06  
**Version:** v1  
**Location:** `MENTOR_GUIDES/Pushing Your First Project to GitHub Walkthrough 2026-11-06 v1.md`

---

## 1. What this guide covers

This is a **learn-by-doing** walkthrough. You will push one real project (`Video prompt builder`) from your computer to GitHub. Every command is explained in plain language.

## 2. Prerequisites [Verified]

| Item | Status | Where |
|------|--------|-------|
| GitHub account | You already have one | `github.com/xam3zenig` |
| Project folder | `Video prompt builder` exists locally | `D:\OpenCode Projects\Video prompt builder` |
| Git installed | Check by running `git --version` | PowerShell |
| `.git` folder | Already exists inside project folder | Verified in directory listing |

## 3. Open PowerShell in the right folder

There are two ways:

**Option A — From the folder:**
1. Open File Explorer
2. Go to `D:\OpenCode Projects\Video prompt builder`
3. Click in the address bar, type `powershell`, press Enter

**Option B — From any PowerShell window:**
```powershell
cd "D:\OpenCode Projects\Video prompt builder"
```

You should now see a prompt that includes `Video prompt builder`.

## 4. Check what git already knows

Run:
```powershell
git status
```

You will see a list of files and whether they are tracked or not. This is normal. Do not worry if it looks confusing.

## 5. Create the empty repo on GitHub (website)

1. Open `https://github.com/xam3zenig`
2. Click **+** → **New repository**
3. Name: `video-prompt-builder`
4. Description: `Video prompt builder — AI video prompting tool`
5. Select **Public**
6. **Do not** initialize with README, .gitignore, or license
7. Click **Create repository**
8. Leave this page open — you need the URL

## 6. Link your folder to GitHub

Run these commands one by one in PowerShell:

```powershell
git remote add origin https://github.com/xam3zenig/video-prompt-builder.git
git branch -M main
git push -u origin main
```

### Plain-language breakdown

| Command | What it does | Why |
|---------|--------------|-----|
| `git remote add origin ...` | Saves the GitHub URL under the nickname `origin` | So you do not have to type the full URL every time |
| `git branch -M main` | Names your main work line `main` | GitHub expects the default branch to be `main` |
| `git push -u origin main` | Uploads your files to GitHub | This is the moment your project goes public |

## 7. If git asks for a password

GitHub no longer accepts your normal password for command-line pushes. You need a **personal access token**:

1. Go to `https://github.com/settings/tokens`
2. Click **Generate new token (classic)**
3. Give it a name like `video-prompt-builder-push`
4. Select `repo` (full control of repositories)
5. Click **Generate token**
6. **Copy the token immediately** (you will not see it again)
7. When PowerShell asks for a password, paste the token

## 8. Confirm everything uploaded

1. Refresh `https://github.com/xam3zenig/video-prompt-builder`
2. You should see your files (`app.js`, `index.html`, `README.md`, etc.)
3. Go to `https://github.com/xam3zenig`
4. Click **Repositories**
5. `video-prompt-builder` is now your first **original** repo

## 9. Commit and push a small change (practice)

Now let us practice the full commit → push cycle:

1. Open `README.md` in your project folder
2. Add one line at the bottom, for example:
   ```
   Updated on 2026-11-06 by Max
   ```
3. Save the file
4. Run:
   ```powershell
   git add README.md
   git commit -m "docs: add update note"
   git push
   ```
5. Refresh GitHub in your browser — you should see the new line

You just completed your first real GitHub workflow.

## 10. What to do tomorrow (Day 2)

1. Push `herk-edit-kit-main` as `xam3zenig/herk-edit-kit` (see push-scripts.md)
2. Commit to your build log (`day-02.md`)
3. Star one AI-video repo on GitHub
4. Open or comment on one issue upstream

## 11. Files referenced

- `D:\OpenCode Projects\_myGithub repo\90-day-plan\push-scripts.md` — all push commands
- `D:\OpenCode Projects\_myGithub repo\90-day-plan\build-log/day-template.md` — template for daily build-log entries
- `D:\OpenCode Projects\_myGithub repo\existing-projects-inventory.md` — project push order
