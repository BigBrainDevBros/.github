# Post-Restoration GitHub Action Checklist

## 1. Synchronise Verified Commits

- [ ] Reconcile the desktop and OneDrive workspaces. Check the active-device marker and compare branch tips and working trees before importing or exporting.
- [ ] Fetch each remote and compare the upstream branch with the local branch before pushing. Review each outgoing commit and resolve any divergence with the repository maintainer.
- [ ] Push BigBrainDevBros/.github first and verify its shared workflows. Then synchronise the reviewed project commits for CatNest, FaceOff, RenYing, and VANTAGE.
- [ ] Review the AMFI-Disable projects with local commits, including Brew-Ghost, BrewStore, GeoFS_Extension, GimSell_Gimkit-Seller, HiMCM-2026_HEGA, Juicer, Lichess-AutoPlayer, OmniSuite, and PathDeck. Verify Pages and existing release endpoints after pushing.
- [ ] Review personal fork changes against upstream conventions. TornTools tracks `master`.
- [ ] Verify current release targets before synchronising Homebrew-Tap. Handle release publication through the separate approval gate.
- [ ] Verify the FaceOff successor URL before synchronising the DustIII and archived tap notices. Confirm archived repository write access if those notices need to be published remotely.
- [ ] Publish the AMFI-Disable profile and AMFI World hub after their project links resolve. Check the four district URLs, project metadata, social preview, keyboard navigation, and return links.
- [ ] Refresh the dated Star History totals after the GitHub API is available. Verify both profile languages, live Pages, and distribution links.

Before synchronising, complete a browser layout pass at mobile, desktop, and Studio Display widths, and run the full Lichess-AutoPlayer website build with `chess.js` available. The AMFI World rollout passed the simulated navigation checks and landing-page build. RenYing’s anti-cheat suite has an existing duplicate-report failure reproduced on its pre-rollout revision. Track that failure independently of the navigation changes.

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
