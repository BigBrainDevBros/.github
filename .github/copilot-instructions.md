# BigBrainDevBros And AMFI-Disable Agent Instructions

## Canonical Standards

1. Follow [`template.md`](https://github.com/BigBrainDevBros/.github/blob/main/template.md) and [`check.md`](https://github.com/BigBrainDevBros/.github/blob/main/check.md) in `BigBrainDevBros/.github` as the canonical source of truth.
2. Repository-local `AGENTS.md` files may add stack-specific build/test commands, but must never weaken `check.md` safety or compliance rules.

## Non-Negotiable Rules

1. **No Direct Binary Links**: Never place `.dmg`, `.zip`, `.pkg`, `.exe`, `.tar.gz`, or `.app` download URLs in Markdown; route exclusively through GitHub Releases or `brew install`.
2. **Gatekeeper & Disclaimers**: macOS unnotarized builds must state they are unnotarized, instruct SHA-256 verification first, include `xattr -dr com.apple.quarantine` (or `xattr -cr`), and offer the System Settings GUI fallback. Dual-use, automation, and game tools require a `> [!CAUTION]` notice.
3. **Commit Format**: `type: word1 word2 word3` matching `^[a-z]+: [a-z0-9]+ [a-z0-9]+ [a-z0-9]+$` (`feat`, `fix`, `docs`, `ci`, `chore`, `refactor`, `test`, `perf`, `style`; optional `Refs #N` / `Closes #N` footer).
4. **Lowercase Paths**: Keep all tracked files and folders lowercase (`CNAME`, `AGENTS.md`, SwiftPM `Package.swift`, `TornTools`, and legacy `Sources/CatNest/` exempt).
5. **Zero Emojis & Title Case**: Never use emojis or shortcodes in docs, changelogs, release notes, or `.github/` templates; format Markdown headings in Title Case.
6. **Bilingual Parity**: Keep `readme.md` and `readme.zh-cn.md` (and `contributing.md` / `contributing.zh-cn.md`) reciprocally linked and version-synced.
7. **Attribution & Releases**: Use `AMFI-Disable` (`evengao6688@gmail.com`) for personal commits, preserve teammate authorship and `Co-authored-by` on `BigBrainDevBros`, never force-push `main`, and never tag or publish releases unprompted.
