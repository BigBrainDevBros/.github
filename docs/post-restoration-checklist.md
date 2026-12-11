# Post-Restoration GitHub Action Checklist

This checklist tracks remote-only GitHub operations deferred while the account suspension is active. All local code, workflows, `AGENTS.md`, `CODEOWNERS`, ADR templates, and compliance guardrails are already committed locally and verified.

## 1. Push Verified Local Commits

Once GitHub access is restored, review `git status` and `git log --oneline -n 5` in each repository and push `main`:

- [ ] `BigBrainDevBros/.github` (`compliance.yml`, `check-compliance.py`, `install-hooks.sh`, `draft-release.yml`, `docs/adr/0000-template.md`, `.github/CODEOWNERS`)
- [ ] `BigBrainDevBros/VANTAGE` (`scripts/smoke-test.mjs`, `.github/workflows/ci.yml`, `AGENTS.md`, `.github/CODEOWNERS`)
- [ ] `BigBrainDevBros/FaceOff` (`AGENTS.md`, `.github/workflows/ci.yml` naming exemption, `readme.zh-cn.md` V10.1 badge fix, `.github/CODEOWNERS`)
- [ ] `BigBrainDevBros/RenYing` (`.github/workflows/ci.yml` naming exemption, `.github/CODEOWNERS`, plus any pending gameplay commits)
- [ ] `BigBrainDevBros/CatNest` (`AGENTS.md`, `.github/CODEOWNERS`)

## 2. Organization-Level GitHub Project

- [ ] Create one org-level GitHub Project (**BigBrainDevBros Roadmap**) under `BigBrainDevBros`.
- [ ] Configure 4 status columns (`Backlog`, `Ready`, `In Progress`, `Done`) and fields (`Phase`, `Priority`, `Difficulty`, `Dependencies`).
- [ ] Group the primary view by **Milestone** (`vX.Y.Z`) and enable built-in auto-status workflows (`Item added -> Ready`, `Item closed -> Done`, `PR merged -> Done`).
- [ ] Link active issues from `CatNest`, `FaceOff`, `RenYing`, and `VANTAGE` (keeping a soft WIP limit of 1–2 active issues per teammate).

## 3. Collaboration And Branch Settings

- [ ] Enable GitHub Discussions on `BigBrainDevBros/.github` and post the first monthly async **Ship Log**.
- [ ] Verify branch protection on `main` across `CatNest`, `FaceOff`, `RenYing`, and `VANTAGE` (require status checks to pass, block force-push and branch deletion).
- [ ] Confirm `.github/CODEOWNERS` auto-assigns reviewers on test pull requests (without blocking solo docs/chore updates unnecessarily).

## 4. Remote CI Verification

- [ ] Confirm `BigBrainDevBros/.github` `Repository Compliance` workflow passes on GitHub Actions.
- [ ] Confirm `VANTAGE` `CI` (`Preflight And Smoke Test`) and `CatNest` `CI` (`swift test` on `macos-15`) pass on GitHub Actions.
- [ ] Run `bash /Users/even/Desktop/GitHub/.github/scripts/install-hooks.sh <repo>` locally in any repository where you want automatic `commit-msg` and `pre-push` checks.
