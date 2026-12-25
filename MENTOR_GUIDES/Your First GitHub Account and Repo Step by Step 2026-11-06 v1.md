# Your First GitHub Account and Repo — Step by Step

**Topic:** Creating a GitHub account and pushing your first original repo  
**Audience:** Total beginners who have never used GitHub  
**Date:** 2026-11-06  
**Version:** v1  
**Location:** `MENTOR_GUIDES/Your First GitHub Account and Repo Step by Step 2026-11-06 v1.md`

---

## 1. What you need before starting

- A computer with Windows (you have PowerShell)
- An internet connection
- An email address
- One project folder on your computer (we recommend `D:\OpenCode Projects\Video prompt builder`)

You do **not** need to know how to program. You do **not** need to write code. You just need to follow these steps in order.

## 2. Step 0 — Create your GitHub account

1. Open your web browser and go to `https://github.com`
2. Click **Sign up**
3. Enter your email, create a password, and choose a username
   - Your username is already `xam3zenig` (from your existing profile)
4. Complete the puzzle verification
5. Verify your email address
6. You now have a GitHub account at `https://github.com/xam3zenig`

## 3. Step 1 — Confirm your existing profile

You already have a GitHub profile: `https://github.com/xam3zenig` [Verified from Github Repo Audit.md]

1. Go to `https://github.com/xam3zenig`
2. Click **Repositories**
3. You will see 15 repos, all forks [Verified]
4. Your goal for this guide: add your **first original repo** to this list

## 4. Step 2 — Choose which project to push first

We recommend starting with `Video prompt builder` because it already has a `.git` folder inside it, which means it is ready to upload [Verified from directory listing].

Local path: `D:\OpenCode Projects\Video prompt builder`

## 5. Step 3 — Create an empty repo on GitHub

1. Go to `https://github.com/xam3zenig`
2. Click the **+** icon in the top-right, then **New repository**
3. **Repository name:** `video-prompt-builder`
4. **Description:** (optional) `Video prompt builder — AI video prompting tool`
5. **Public** (so others can see it)
6. **Do NOT** check "Add a README file" (we already have files locally)
7. **Do NOT** check "Add .gitignore"
8. Click **Create repository**
9. You will see a page with commands. Keep this tab open.

## 6. Step 4 — Connect your local folder to GitHub

Open **PowerShell** and run these commands one at a time:

```powershell
# Go to your project folder
cd "D:\OpenCode Projects\Video prompt builder"

# Tell git where your GitHub repo lives
git remote add origin https://github.com/xam3zenig/video-prompt-builder.git

# Rename your main branch to "main"
git branch -M main

# Upload your files to GitHub
git push -u origin main
```

### What each command does (plain language)

| Command | Plain meaning |
|---------|---------------|
| `cd "..."` | Open this folder in the terminal |
| `git remote add origin ...` | "Remember that `origin` means my GitHub repo" |
| `git branch -M main` | "Call the main timeline `main`" |
| `git push -u origin main` | "Upload everything to GitHub" |

If you see a username/password prompt, use your GitHub username and a **personal access token** (not your regular password). GitHub will walk you through creating one if needed.

## 7. Step 5 — Verify it worked

1. Refresh `https://github.com/xam3zenig/video-prompt-builder`
2. You should see your project files listed
3. Go back to `https://github.com/xam3zenig`
4. Click **Repositories**
5. `video-prompt-builder` should now appear as your **first original repo**

## 8. Step 6 — Push your second project

Repeat Steps 3–5 for `herk-edit-kit-main`, but first you must initialize git because it does not have a `.git` folder yet [Verified from directory listing]:

```powershell
cd "D:\OpenCode Projects\herk-edit-kit-main"
git init
git add .
git commit -m "initial: herk edit kit remotion video editor"
git branch -M main
git remote add origin https://github.com/xam3zenig/herk-edit-kit.git
git push -u origin main
```

## 9. Common problems and fixes

| Problem | What it means | Fix |
|---------|---------------|-----|
| `remote origin already exists` | You already linked this folder to a GitHub repo | Use `git remote set-url origin https://github.com/xam3zenig/video-prompt-builder.git` instead |
| `Authentication failed` | Wrong password or token | Use a personal access token instead of your GitHub password |
| `nothing to commit` | No changes to save | Make sure you are in the right folder and files exist |
| `Permission denied` | You do not have access to that repo | Make sure you created the repo under your own account |

## 10. What to do after pushing

1. Add a README.md if your project does not have one (we already created one for your profile)
2. Pin the repo to your profile page
3. Commit something small every day (even just a note in your build log)

## 11. Files referenced

- `D:\OpenCode Projects\_myGithub repo\90-day-plan\push-scripts.md` — full push commands for both projects
- `D:\OpenCode Projects\_myGithub repo\existing-projects-inventory.md` — which local projects to push and in what order
- `D:\OpenCode Projects\_myGithub repo\profile/README.md` — your GitHub profile introduction
