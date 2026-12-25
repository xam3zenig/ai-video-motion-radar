# Walkthrough: GitHub Activity & Community Automation (`xam3zenig`)

## Changes Made
1. **Git & GitHub CLI Setup:**
   - Configured global Git identity (`Max Ginez 3` / `xam3zenig@gmail.com`).
   - Installed GitHub CLI (`gh` v2.108.0).
   - Initialized `D:\OpenCode Projects\_myGithub repo` as a Git repository with [`.gitignore`](file:///D:/OpenCode%20Projects/_myGithub%20repo/.gitignore) excluding `node_modules/`, `Outbox_For_Approval/`, and `_Logs/posted/`.
2. **Profile README Upgrade:**
   - Updated [`profile/README.md`](file:///D:/OpenCode%20Projects/_myGithub%20repo/profile/README.md) with Maxmedia Enterprise (Panabo City, Davao) branding, live follower/focus badges, GitHub stats card, and a Daily Open-Source Radar section.
3. **Automated Daily Niche Radar:**
   - Created [`scripts/update_radar.py`](file:///D:/OpenCode%20Projects/_myGithub%20repo/scripts/update_radar.py) to query GitHub's Search API across **AI Video & Motion Graphics**, **Local LLMs & Coding Agents**, and **Algorithmic Trading (MQL5 / MT5)**, writing `RADAR.md` + `data/radar_history.json` only when new repositories are discovered.
   - Created [`.github/workflows/daily-radar.yml`](file:///D:/OpenCode%20Projects/_myGithub%20repo/.github/workflows/daily-radar.yml) to run daily at `09:00 UTC+8` (`01:00 UTC`) and commit only when there are real updates.
4. **Human-in-the-Loop (HITL) Community Scout & Outbox:**
   - Created [`scripts/community_scout.py`](file:///D:/OpenCode%20Projects/_myGithub%20repo/scripts/community_scout.py) to scan `xam3zenig`'s starred and upstream forked repositories for open, low-comment or beginner-friendly issues and stage respectful draft replies in `Outbox_For_Approval/`.
   - Created [`scripts/publish_approved.ps1`](file:///D:/OpenCode%20Projects/_myGithub%20repo/scripts/publish_approved.ps1) to review each staged draft interactively, post via `gh issue comment` only after explicit `y` confirmation, and archive posted items to `_Logs/posted/`.

---

## Verification Results
- `gh --version` → `gh version 2.108.0 (2026-12-16)`
- `python scripts/update_radar.py --dry-run --limit 3` → **Passed** (`[DRY-RUN] Found 9 new repos across 3 categories`, including `FrameCoreWorks/framecore-works-creative-studio`, `nexu-io/open-design`, `b-editor/beutl`, `MouseWurX/Bob`).
- `python scripts/community_scout.py --limit 3 --dry-run` → **Passed** (`[INFO] Scanning 15 starred/upstream repos for xam3zenig...`, `[DRY-RUN] Found 3 candidate issues` across `m-bain/whisperX#1537`, `NiazMorshed2007/reanimate#14`, `karpathy/autoresearch#669`).

---

## Next Steps for Max (One-Time Auth & Push)
Open a fresh PowerShell terminal and run:

1. **Authenticate GitHub CLI:**
   ```powershell
   gh auth login
   ```
   *(Choose `GitHub.com` → `HTTPS` → `Login with a web browser`.)*

2. **Publish your Profile README (`xam3zenig/xam3zenig`):**
   ```powershell
   cd "D:\OpenCode Projects\_myGithub repo\profile"
   git init
   git add .
   git commit -m "initial: xam3zenig profile README"
   git branch -M main
   gh repo create xam3zenig/xam3zenig --public --source=. --remote=origin --push
   ```

3. **Publish this Automation & Radar Repo:**
   ```powershell
   cd "D:\OpenCode Projects\_myGithub repo"
   python scripts/update_radar.py --limit 5 --days 14
   git add .
   git commit -m "initial: ethical GitHub radar and community scout"
   gh repo create xam3zenig/ai-video-motion-radar --public --source=. --remote=origin --push
   ```

4. **Run the Community Scout Anytime (or automate it with `/schedule`):**
   ```powershell
   python scripts/community_scout.py --limit 5
   .\scripts\publish_approved.ps1
   ```
