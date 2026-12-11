# Agent Guidelines (BigBrainDevBros)

All AI coding agents (Copilot, Claude, Codex, Antigravity) working in **BigBrainDevBros** repositories must read and follow the canonical standards in this repository:

- **Templates & Conventions**: [template.md](template.md) (`https://github.com/BigBrainDevBros/.github/blob/main/template.md`)
- **Policy & Pre-Flight Gate**: [check.md](check.md) (`https://github.com/BigBrainDevBros/.github/blob/main/check.md`)
- **Copilot Instructions**: [.github/copilot-instructions.md](.github/copilot-instructions.md)

## Quick Pre-Flight Summary

- **Automated Checker**: Run `python3 scripts/check-compliance.py` locally (or `bash scripts/install-hooks.sh` to install local `commit-msg` and `pre-push` hooks); repositories can also call `BigBrainDevBros/.github/.github/workflows/compliance.yml@main` in CI.
- **No Direct Binary Links**: Route downloads through GitHub Releases or `brew install`.
- **Commit Format**: `type: word1 word2 word3` (`^[a-z]+: [a-z0-9]+ [a-z0-9]+ [a-z0-9]+$`).
- **Lowercase Paths**: Lowercase file/folder names (`CNAME`, `AGENTS.md`, `Package.swift`, `.github/CODEOWNERS`, `TornTools`, legacy `Sources/CatNest/` exempt).
- **Zero Emojis & Title Case**: Plain-text status values and Title Case Markdown headers.
- **Attribution & Releases**: Preserve teammate authorship; never force-push `main` or publish releases unprompted.
