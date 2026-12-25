# Push Scripts — Helper Commands

Run these in PowerShell to push your existing projects to GitHub.

## 1. Video prompt builder (already has .git)

```powershell
cd "D:\OpenCode Projects\Video prompt builder"
git remote add origin https://github.com/xam3zenig/video-prompt-builder.git
git branch -M main
git push -u origin main
```

## 2. herk-edit-kit-main (needs git init)

```powershell
cd "D:\OpenCode Projects\herk-edit-kit-main"
git init
git add .
git commit -m "initial: herk edit kit remotion video editor"
git branch -M main
git remote add origin https://github.com/xam3zenig/herk-edit-kit.git
git push -u origin main
```

## 3. After pushing — add to your build log

```powershell
cd "D:\OpenCode Projects\_myGithub repo\90-day-plan\build-log"
copy day-template.md day-02.md
# edit day-02.md, then:
git add .
git commit -m "build log: day 02 — pushed video prompt builder"
git push
```

## 4. Create the profile repo (for README)

```powershell
cd "D:\OpenCode Projects\_myGithub repo\profile"
git init
git add .
git commit -m "initial: profile README"
git branch -M main
git remote add origin https://github.com/xam3zenig/xam3zenig.git
git push -u origin main
```
