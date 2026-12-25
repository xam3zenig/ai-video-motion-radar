# GitHub Terms for Total Beginners

**Topic:** Plain-language explanations of common GitHub and git terms  
**Audience:** Total beginners, vibe coders, non-programmers  
**Date:** 2026-11-06  
**Version:** v1  
**Location:** `MENTOR_GUIDES/GitHub Terms for Total Beginners 2026-11-06 v1.md`

---

## 1. How to use this guide

You do not need to memorize all of these at once. Read the **Must-know** section first. When you see a strange word while using GitHub, come back and look it up here.

Each term has:
- **What it means** (plain language)
- **Real-world analogy** (to make it stick)
- **Where you will see it** (on GitHub or in commands)
- **Example from your project** (using your actual files)

## 2. Must-know terms (learn these first)

### Git
- **What it means:** A tool that saves snapshots of your files over time, so you can go back to any earlier version.
- **Analogy:** A save-point system in a video game. Every time you reach a checkpoint, the game remembers exactly where you were.
- **Where you see it:** Behind the scenes. You rarely type "git" unless you use the command line.
- **Your project:** The folder `D:\OpenCode Projects\Video prompt builder` already has a hidden `.git` folder inside it [Verified]. That means git is already tracking that project.

### GitHub
- **What it means:** A website where you host git projects online so other people (and you, from another computer) can see them.
- **Analogy:** Git is the save-point system on your console. GitHub is the cloud where you upload your save files so friends can see them.
- **Where you see it:** `github.com/xam3zenig` is your profile.
- **Your project:** You will upload `Video prompt builder` to `github.com/xam3zenig/video-prompt-builder`.

### Repository (repo)
- **What it means:** One project's folder, including all its files and its history of changes.
- **Analogy:** A project binder. Everything for one idea lives inside it.
- **Where you see it:** `github.com/username/repo-name`
- **Your project:** `herk-edit-kit-main` on your computer will become the `herk-edit-kit` repo on GitHub [Verified from existing-projects-inventory.md].

### Commit
- **What it means:** Saving a snapshot of your project with a short message describing what changed.
- **Analogy:** Taking a photo of your workbench so you remember how it looked at that moment.
- **Where you see it:** In commit history, commit messages, and your contribution graph.
- **Your project:** When you save `day-02.md` in your build log, you will write a commit message like `"build log: day 02 — pushed video prompt builder"` [Verified from push-scripts.md].

### Push
- **What it means:** Uploading your saved commits from your computer to GitHub (the internet).
- **Analogy:** Sending your save-file to the cloud so it is backed up and public.
- **Where you see it:** The command `git push` [Verified from push-scripts.md].
- **Your project:** `git push -u origin main` uploads `Video prompt builder` to GitHub.

### Pull
- **What it means:** Downloading changes from GitHub to your computer.
- **Analogy:** Getting the latest save-file from the cloud onto your console.

### Clone
- **What it means:** Downloading an entire GitHub repo to your computer for the first time.
- **Analogy:** Photocopying a whole project binder so you have your own copy to work on.

### Branch
- **What it means:** A separate timeline of your project where you can experiment without affecting the main version.
- **Analogy:** A "what-if" sketchbook. You draw ideas there; if you like them, you copy them into the main binder.
- **Where you see it:** `main` is the default branch. You might create a `feature` branch to try something new.

### Merge
- **What it means:** Combining changes from one branch into another (usually into `main`).
- **Analogy:** Copying your favorite sketches from the sketchbook into the main binder.

### Fork
- **What it means:** Making your own copy of someone else's repo on GitHub.
- **Analogy:** Photocopying someone's published book so you can write notes in the margins without changing their book.
- **Your situation:** All 15 repos on your profile are forks [Verified from Github Repo Audit.md].

### Star
- **What it means:** Clicking a star button on a repo to bookmark it and show you like it.
- **Analogy:** Liking a post on social media, but for code projects.
- **Where you see it:** The ⭐ button on every GitHub repo page.
- **Your daily routine:** "Star 1 repo in AI video / motion graphics" [Verified from daily-routine.md].

### Issue
- **What it means:** A discussion thread on a repo where people report bugs, suggest features, or ask questions.
- **Analogy:** A public suggestion box or bug report form.
- **Your daily routine:** "Open/comment on 1 upstream issue" [Verified from daily-routine.md].

### Pull Request (PR)
- **What it means:** Asking the owner of a repo to accept your changes into their project.
- **Analogy:** Suggesting an edit to a document and asking the author to approve it.

### Profile / Contribution graph
- **What it means:** Your GitHub homepage. The graph shows green squares for each day you did something on GitHub.
- **Analogy:** A fitness tracker ring, but for coding activity.
- **Your goal:** Keep the chain of green squares going for 90 days [Verified from overview.md].

### README
- **What it means:** The front-page document of a repo. It explains what the project is and how to use it.
- **Analogy:** The cover and introduction of a book.
- **Your project:** `profile/README.md` is your GitHub profile introduction [Verified].

### Scaffold
- **What it means:** Creating the basic folder structure and starter files for a project.
- **Analogy:** Building the frame of a house before adding walls and furniture.
- **Your project:** We scaffolded `90-day-plan/` with folders for build-log, tracking, phases, etc. [Verified from directory listing].

### Fallback
- **What it means:** A backup plan you use if the main plan does not work.
- **Analogy:** Carrying an umbrella in case it rains.
- **Your project:** `original-projects/ai-video-motion/` is a fallback single-file demo you can ship if other projects take longer [Verified].

### Push / Pull / Commit (the daily trio)
These three actions keep your GitHub "green squares" alive:
1. **Commit** = save on your computer
2. **Push** = upload to GitHub
3. **Pull** = download from GitHub (when collaborating)

## 3. Nice-to-know terms (learn later)

| Term | Plain meaning |
|------|---------------|
| **Clone** | Download a repo to your computer |
| **Branch** | Separate work timeline |
| **Merge** | Combine branches |
| **Release** | A tagged, stable version of your project |
| **GitHub Pages** | Free website hosting from a repo |
| **Actions** | Automated tasks that run on GitHub |
| **Wiki** | Extra documentation pages for a repo |
| **Discussions** | Community Q&A for a repo |
| **Fork** | Your copy of someone else's repo |
| **Upstream** | The original repo you forked from |

## 4. Quick reference: what to type

You will mostly use these commands in PowerShell/terminal:

| Goal | Command | Example from your project |
|------|---------|---------------------------|
| Save changes | `git commit -m "message"` | `git commit -m "build log: day 02"` |
| Upload to GitHub | `git push` | `git push -u origin main` |
| Check status | `git status` | See which files changed |
| Download updates | `git pull` | Get latest from GitHub |

## 5. Files referenced

- `D:\OpenCode Projects\_myGithub repo\90-day-plan\push-scripts.md` — actual commands you will run
- `D:\OpenCode Projects\_myGithub repo\90-day-plan\daily-routine.md` — daily star/commit/engage routine
- `D:\OpenCode Projects\_myGithub repo\90-day-plan/build-log/day-template.md` — template for daily commits
- `D:\OpenCode Projects\_myGithub repo\Github Repo Audit.md` — your fork vs original repo findings
