# Changelog

All notable changes to BigBrainDevBros organization policies, templates, and shared workflows are documented in this file.

---

## [Unreleased]

### Added

- Added canonical zero-dependency compliance checker (`scripts/check-compliance.py`), reusable organization compliance workflow (`.github/workflows/compliance.yml`), and opt-in local Git hook installer (`scripts/install-hooks.sh`).
- Added lightweight Architecture Decision Record template (`docs/adr/0000-template.md`), human-approved draft-release workflow (`.github/workflows/draft-release.yml`), `.github/CODEOWNERS`, and `docs/post-restoration-checklist.md`.
- Featured **CatNest** in the organization profile (`profile/readme.md`, `profile/readme.zh-cn.md`) and included `BigBrainDevBros/CatNest` in the combined Star History chart.
- Added `AGENTS.md` and expanded `.github/copilot-instructions.md` for canonical AI agent discovery.

### Changed

- Streamlined `template.md` and aligned `check.md` with updated README visual showcase guidelines and Archetype A–F blueprints.
- Standardized canonical English-only GitHub issue label taxonomy (`priority: p0`–`priority: p3`, `difficulty: low|medium|high`, `area:*`, `status:*`) across `check.md` and `template.md`, disallowing duplicate or localized label variants.
- Scoped formal SemVer tagging and GitHub Release requirements by repository type in `check.md` and `template.md`, keeping continuous `main` updates for profile, hub, tap, educational, and archived repositories.
