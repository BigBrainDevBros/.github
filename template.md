# Workspace Standards And Templates

This handbook defines the practical conventions, repository templates, release formats, and collaboration workflows for **AMFI-Disable** and **BigBrainDevBros** repositories. It pairs with [check.md](check.md), which covers GitHub policy, safety gates, and the pre-flight checklist.

---

## Quick Reference

| Topic | Standard |
| :--- | :--- |
| **Canonical Source** | `BigBrainDevBros/.github` (`template.md`, `check.md`) |
| **File & Folder Names** | Lowercase with `-` or `_` (`CNAME`, `AGENTS.md`, `Package.swift`, `.github/CODEOWNERS`, `TornTools`, legacy `Sources/CatNest/` exempt) |
| **Headings & Tone** | Title Case headers; zero emojis or shortcodes; plain-text status (`Yes`/`No`, `Supported`/`Unsupported`) |
| **Commit Messages** | `type: word1 word2 word3` (`feat`, `fix`, `docs`, `ci`, `chore`, `refactor`, `test`, `perf`, `style`) |
| **Branches** | Trunk-based `main` (`master` only in `TornTools`); PR branches `<type>/<issue>-<short-slug>` |
| **README Hero** | Centered `<div align="center">`, optional 128px icon, 3–5 `flat-square` badges, 1-line `·` nav bar |
| **Binary Links** | Never link `.dmg`, `.zip`, `.pkg`, `.exe`, `.tar.gz`, or `.app` directly in Markdown; use GitHub Releases or `brew` |
| **Bilingual Docs** | `readme.md` + `readme.zh-cn.md`, `contributing.md` + `contributing.zh-cn.md`, checked by `bilingual-docs.yml` |
| **Releases** | SemVer `vX.Y.Z`, never publish unprompted, never delete tags referenced by casks/formulas/CI |

---

## 1. Naming And Repository Layout

Keep all Git-tracked files and directories lowercase using `-` or `_` separators so repositories behave identically on case-sensitive Linux/FreeBSD CI and macOS.

| Category | Pattern | Examples |
| :--- | :--- | :--- |
| **Swift Sources** | `[domain][entity].swift` or lowercase snake/kebab | `appupdatechecker.swift`, `discoveryview.swift` |
| **TypeScript / Web** | `[module-name].ts` / `.tsx` / `.js` | `sim-adapter.ts`, `telemetry-bus.ts`, `main.ts` |
| **Python Sources** | `[module_name].py` | `forensic_engine.py`, `brief_builder.py`, `__init__.py` |
| **Shell Scripts** | `[action]-[target].sh` or extensionless | `build-dmg.sh`, `verify-release.sh`, `brewstore` |
| **Primary Docs** | `[topic].md` | `readme.md`, `changelog.md`, `contributing.md`, `security.md`, `template.md`, `check.md` |
| **Localized READMEs** | `readme.[lang].md` | `readme.zh-cn.md`, `readme.zh-tw.md`, `readme.ja.md`, `readme.de.md`, `readme.es.md`, `readme.fr.md` |
| **CI Workflows** | `.github/workflows/[workflow].yml` | `ci.yml`, `pages.yml`, `release.yml`, `compliance.yml`, `bilingual-docs.yml` |
| **Xcode Assets** | `[name].[set]/contents.json` | `appicon.appiconset/contents.json` |
| **Homebrew Packaging** | `casks/[name].rb`, `formula/[name].rb` | `casks/brewstore.rb`, `casks/catnest.rb`, `formula/brew-ghost.rb` |
| **License** | `license` (no extension, root) | `license` |

### Formatting Rules

- **Zero Emojis**: Do not use Unicode emojis or GitHub shortcodes (`:white_check_mark:`, `:rocket:`, etc.) in any `readme.md`, `changelog.md`, `security.md`, release notes, wiki page, or `.github/` template.
- **Plain-Text Status Values**: Use `Yes` / `No`, `Supported` / `Unsupported`, `Pass` / `Fail`, or `Valid` / `Invalid` in tables and checklists.
- **Title Case Headings**: Format all Markdown headers (`#`, `##`, `###`) in natural Title Case.

### Explicit Naming Exceptions

- **`TornTools`**: Exempt from `template.md` and `check.md`; follows upstream `Mephiles/torntools_extension` conventions (WXT + TypeScript, 4-space tabs, Oxfmt/Oxlint, uppercase `README.md` / `CONTRIBUTING.md`, atomic commits).
- **Tool-Mandated & Legacy Files**: `CNAME` (GitHub Pages), `AGENTS.md` (agent discovery), `Package.swift` (required by SwiftPM on case-sensitive Linux/Windows CI), `.github/CODEOWNERS` (GitHub code ownership), and legacy `Sources/CatNest/` Swift sources.

---

## 2. Writing Great READMEs And Visual Showcases

Every repository `readme.md` should lead with what the project does, show real visuals where helpful, and keep installation and usage scannable.

### Universal Structure

1. **Centered Hero (`<div align="center">`)**:
   - Optional `128x128` app/extension icon (`<img src="..." width="128" height="128" alt="..." />`)
   - `# Project Name` (plain text, no emoji)
   - One-line bold subtitle
   - 3–5 `flat-square` Shields.io badges (Title Case labels, no emojis, no binary links)
   - Single-line `·`-separated navigation bar linking only files that actually exist:
     `[简体中文](readme.zh-cn.md) · [Changelog](changelog.md) · [Security Policy](security.md) · [MIT License](license)`
2. **Optional Notice Callout**: `> [!CAUTION]` for dual-use, automation, game, or simulator tools.
3. **Visual Showcase**: Screenshots, compact animated GIFs, or terminal output right below the hero/callout.
4. **Key Features & Usage**: Concise bullets, tables, or hotkeys.
5. **Installation & Building From Source**: Reproducible commands using GitHub Releases or package managers (never direct binary links).

> [!NOTE]
> Omit redundant Table of Contents sections and language bars unless a repository ships localized `readme.<lang>.md` files or exceeds ~150 lines. Place Star History charts at the bottom of the README or inside `<details>` so they never push product value below the fold.

### Visual Asset Guidelines

- **Screenshots & GIFs**: Store under `docs/` or `assets/` with lowercase filenames; keep animated GIFs compact (<= ~1.5 MB, 600–800px wide) so GitHub renders them inline.
- **Dark / Light Support**: Use `<picture>` with `prefers-color-scheme: dark` and `light` sources for diagrams or SVGs when helpful.
- **CLI / TUI Previews**: Use realistic ANSI/code-block terminal captures or Textual SVG exports (`app.save_screenshot()`).
- **Architecture Flows**: Use Mermaid `flowchart` or `sequenceDiagram` blocks for multi-component bridges (e.g., userscript <-> local daemon <-> engine).
- **Installer Scripts**: When documenting `curl | bash` installers (such as `install.sh`), link to the script file so users can inspect it before running.

---

## 3. Repository Archetypes

### Archetype A: Native macOS Desktop Applications

Applies to `BrewStore`, `Juicer`, `PathDeck`, and `CatNest`.

- Include `128x128` app icon in the centered hero, 3–5 `flat-square` badges (`Platform`, `Swift`, `Release`, `License`, optional `CI`), and 2–3 screenshots or a side-by-side UI comparison.
- **Installation**:
  1. **Via Homebrew Tap (Recommended)**: `brew tap AMFI-Disable/tap` and `brew install --cask <appname>`.
  2. **Via GitHub Releases**: Link to `https://github.com/<Owner>/<Repo>/releases`, instruct SHA-256 verification (`shasum -a 256 <archive>.zip`), explain that the build is unnotarized open-source, provide non-sudo `xattr -dr com.apple.quarantine /Applications/<App>.app` (or `xattr -cr /Applications/<App>.app`), and list the GUI fallback (**System Settings > Privacy & Security > Open Anyway**).
- **Build From Source**: `swift run` / `xcodegen generate` + `xcodebuild` or `./scripts/build-app.sh`.

### Archetype B: Python CLI And Terminal Workstations

Applies to `OmniSuite` and `Brew-Ghost`.

- Include a terminal output preview or Textual SVG capture, a CLI flags/commands table, `uv sync` / `pip` / `brew` install steps, and `pytest` / `ruff` test commands.

### Archetype C: Homebrew Tap Repositories

Applies to `Homebrew-Tap` (and archived `Homebrew-BrewStore`, `Homebrew-Juicer` with archival `> [!WARNING]` banners).

- Bold subtitle, 3 `flat-square` badges, a **Package Catalog Table** (`Name | Type | Version | Install`), `brew tap` / `install` / `upgrade` commands, and a brief Gatekeeper/SHA-256 note for unsigned casks.

### Archetype D: Manifest V3 Browser Extensions

Applies to `GeoFS_Extension`.

- Centered hero with `128x128` extension icon, `> [!CAUTION]` educational/simulator notice, feature/shortcut tables, screenshots, and reproducible build + load-unpacked instructions (`npm run build` / `yarn build`).

### Archetype E: Userscripts And Automation

Applies to `Lichess-AutoPlayer` and `GimSell_Gimkit-Seller`.

- Centered hero, `> [!CAUTION]` fair-play/site-policy disclaimer, visual or Mermaid architecture preview, scannable setup steps, and hotkey table.
- Preserve the full `// ==UserScript==` metadata header (`@name`, `@namespace`, `@version`, `@description`, `@author`, `@match`, `@grant`, `@downloadURL`, `@updateURL`, `@license`) in `.user.js` files.

### Archetype F: Browser Games And Interactive Static Apps

Applies to `RenYing` (Python build `python3 tools/build.py`), `FaceOff` (static `python3 -m http.server`), and `VANTAGE` (zero-build single HTML).

- Centered hero with logo/icon, live GitHub Pages link, 3–4 gameplay screenshots, modes/maps/controls tables, privacy/storage note, and exact local run/build commands matching the repo's actual toolchain.

---

## 4. Commits, Branches, Identity, And Attribution

- **Commit Format**: Strictly `type: word1 word2 word3` matching `^[a-z]+: [a-z0-9]+ [a-z0-9]+ [a-z0-9]+$`.
  - Allowed types: `feat`, `fix`, `docs`, `ci`, `chore`, `refactor`, `test`, `perf`, `style`.
  - Exactly one space after `:`, **three lowercase alphanumeric words**, no scopes, no trailing punctuation.
  - Optional issue footer on a new line: `Refs #12` or `Closes #12`.
  - Valid examples: `feat: add search filter`, `fix: sync mode state`, `docs: polish profile readme`, `ci: target macos runner`.
- **Branches**: Trunk-based `main` (`master` only in `TornTools`). Feature/PR branches use `<type>/<issue>-<short-slug>`.
- **History & Attribution**: Never force-push, rewrite history on, or delete `main`. Always preserve teammate authorship and `Co-authored-by` trailers.
- **Git Identity & Remotes**:
  - Personal commits use `user.name = AMFI-Disable` and `user.email = evengao6688@gmail.com`.
  - Exact-case remotes: `https://github.com/AMFI-Disable/<Repo>.git` or `https://github.com/BigBrainDevBros/<Repo>.git`.

---

## 5. Versioning, Releases, And Changelogs

### Semantic Versioning (`MAJOR.MINOR.PATCH`)

- `MAJOR`: Breaking changes or major architectural overhauls.
- `MINOR`: Backward-compatible features or gameplay expansions.
- `PATCH`: Bug fixes, security patches, and documentation/build fixes.
- Pre-releases: `-alpha.N`, `-beta.N`, `-rc.N`. Tags must use lowercase `v` (`v1.0.0`, `v0.6.2`).

### Release Strategy By Repository Type

| Repository Type | Examples | Tags & Releases | Notes |
| :--- | :--- | :--- | :--- |
| **Native macOS Apps** | `BrewStore`, `Juicer`, `PathDeck`, `CatNest` | Required (`v*`) | Attach `.zip`/`.dmg` + `.sha256`; clean up superseded pre-releases |
| **Python CLI / Packages** | `OmniSuite` | Required (`v*`) | Attach `.whl`/`.tar.gz` + `.sha256` |
| **Homebrew Source Formula** | `Brew-Ghost` | Tag required | Release optional (tag tarball suffices) |
| **Homebrew Tap** | `Homebrew-Tap` | None | Continuous `main` updates |
| **Browser Extensions** | `GeoFS_Extension` | Required (`v*`) | `manifest.json`, `package.json`, and tag must match |
| **Userscripts** | `Lichess-AutoPlayer`, `GimSell_Gimkit-Seller` | Recommended | `@version`, `package.json`, `changelog.md` must match |
| **Browser Games** | `RenYing`, `FaceOff`, `VANTAGE` | Optional milestones | Continuous GitHub Pages from `main`; optional offline HTML bundle |
| **Hubs, Profiles, Org Config** | `AMFI-Disable.github.io`, `AMFI-Disable`, `BigBrainDevBros/.github` | None | Continuous `main` updates |
| **Research, Forks, Archived** | `HiMCM-2026_HEGA`, `TornTools`, `GeoFS_LiverySelector`, `Homebrew-Juicer`, `Homebrew-BrewStore` | None | Never tag or release unprompted |

> [!IMPORTANT]
> Never publish tags or releases without explicit user/maintainer approval, and never delete tags or releases referenced by Homebrew casks/formulas, `@updateURL`, CI, or docs.

### Milestones, Release Notes, And `changelog.md`

- **Milestones**: `v<MAJOR>.<MINOR>.<PATCH> — <English Focus> / <中文主题>`. Close or defer all milestone issues and pass CI before tagging.
- **Release Titles**: `<App Name> v<Version> - <Focus>` (or `Inaugural Release` / `<Fix Focus>`).
- **Release Body**: Executive summary, optional `### 中文摘要`, optional `> [!CAUTION]`, non-empty `## Added` / `## Changed` / `## Fixed` sections only (zero placeholders), `## Install Or Update`, and `[Full Changelog](https://github.com/<Owner>/<Repo>/compare/v<Prev>...v<Curr>)`.
- **`changelog.md`**: Keep a Changelog format (`## [Unreleased]`, `## [X.Y.Z] - YYYY-MM-DD`, `### Added` / `### Changed` / `### Fixed`), Title Case headers, zero emojis.

---

## 6. Collaboration, Bilingual Docs, And Governance

### Issues, Labels, Master Epics, And Pull Requests

- **Issue Title Prefixes**: Start every issue title with one tag: `[EPIC]`, `[FEATURE]`, `[BUG]`, `[REFACTOR]`, `[PERF]`, `[UI]`, `[TEST]`, `[DOCS]`, or `[SECURITY]`.
- **Canonical English Labels**: Type (`bug`, `enhancement`, `documentation`, `refactor`, `epic`), Priority (`priority: p0`–`priority: p3`), Difficulty (`difficulty: low`, `difficulty: medium`, `difficulty: high`), optional Status (`status: in-progress`, `status: blocked`), and lowercase `area:*` (`area: gameplay`, `area: ui`, `area: perf`, `area: tests`, `area: infra`).
- **Scope & Ownership**: Assign 1 primary assignee (1–2 concurrent active issues per teammate, no rigid deadlines), a target milestone, and measurable acceptance criteria.
- **Master Epics**: Declare `Current Version`, `Target Release Version`, `Phased Execution Plan`, child issue links/dependencies, SHA-cited progress updates, and release acceptance criteria.
- **Pull Requests**: Use `.github/pull_request_template.md` with bilingual sections (`## Summary / 变更摘要`, `## Linked Issues / 关联议题`, `## Type Of Change / 变更类型`, `## Verification Evidence / 验证结果`, `## Pre-Flight Verification Checklist / 提交前检查`), passing CI, and peer review on core/netplay/server changes.
- **Discussions**: Use `BigBrainDevBros/.github` Discussions with `[Topic] <Summary>` or `[Cross-Repo] <Source> -> <Target>: <Summary>`.

### GitHub Projects And Wikis

- **GitHub Projects**: Configure fields (`Phase`, `Priority`, `Difficulty`, `Dependencies`), 5 views (`By Phase`, `Upcoming Releases (Milestones)`, `By Assignee`, `Blocked`, `Completed`), and 3 built-in auto-status workflows (`Item added -> Ready`, `Item closed -> Done`, `PR merged -> Done`).
- **Wikis**: Enable `has_wiki: true` on collaborative repos and maintain a synchronized `docs/wiki/` mirror (`home.md`, `home.zh-cn.md`, `_sidebar.md`, `_footer.md`) with zero emojis and zero binary links.

### Three-Tier Bilingual Standard (`en` & `zh-CN`)

- **Tier A (English-Only)**: Commit messages, branches, SemVer tags, GitHub labels, `[PREFIX]` tags, file/folder paths, code identifiers, CI workflow/job names.
- **Tier B (Paired Files)**: `readme.md` + `readme.zh-cn.md`, `contributing.md` + `contributing.zh-cn.md`, and Wiki home pairs with reciprocal links and matching version badges. `license`, `template.md`, `check.md`, and `changelog.md` remain single English files. Call `BigBrainDevBros/.github/.github/workflows/bilingual-docs.yml` to verify reciprocal links automatically.
- **Tier C (Bilingual Headers, Flexible Body)**: Issue forms, PR templates, Master Epics, Milestones, Release Notes, and Discussions.

---

## 7. Legal, Security, `.gitignore`, And CI

- **License & Bundle IDs**: Root lowercase `license` (`Copyright (c) 2026 AMFI-Disable` or `BigBrainDevBros`); reverse-DNS bundle ID (`com.amfi-disable.<appname>` or org equivalent) and matching `Info.plist` copyright string.
- **Security Policy (`security.md`)**: Include a `Supported Versions` table (`Latest Release: Yes`, `Older Releases: No`), zero emojis, and private reporting via `https://github.com/<Owner>/<Repo>/security/advisories/new` + `evengao6688@gmail.com`.
- **Link Integrity & Metadata**: Use lowercase repo-relative internal links (never `file:///Users/...`). Set a 1-line description (no emojis), 4–10 lowercase topics, and the live GitHub Pages URL when Pages is enabled.
- **`.gitignore` Presets**: Ignore system metadata (`.DS_Store`, `._*`, `Thumbs.db`), IDEs (`.vscode/`, `.idea/`, `xcuserdata/`), build/cache artifacts (`build/`, `dist/`, `DerivedData/`, `.build/`, `.venv/`, `__pycache__/`, `node_modules/`, `*.db`), and secrets/logs/scratch (`.env`, `.env.*`, `*.pem`, `*.key`, `*.p12`, `*.log`, `scratch/`, `tmp/`, `.local/`).
- **CI/CD Workflows**: Use lowercase filenames (`ci.yml`, `pages.yml`, `release.yml`, `compliance.yml`), English workflow/job names (`CI`, `Deploy To GitHub Pages`, `Release`, `Repository Compliance`; jobs `Preflight & Compliance`, `Build & Unit Tests`, `Deploy Pages`, `Publish Release`), and least-privilege `permissions: contents: read` by default.

---

## 8. Agent Discovery And Canonical Sync

- `BigBrainDevBros/.github` (`template.md` and `check.md`) is the canonical source of truth, mirrored to workspace root.
- `.github/copilot-instructions.md` and `AGENTS.md` point AI agents (Copilot, Claude, Codex, Antigravity) to these canonical files.
- Repository-local `AGENTS.md` files may add stack-specific build/test commands, but never weaken `check.md` safety or compliance rules.


## 9. Source Organisation And Unified Commenting Standards

Put entry points, data access, and domain logic in modules with clear responsibilities. Keep names and directory structure appropriate to the language and toolchain. Move or extract code when it has a clear owner or more than one genuine caller. Keep mechanical moves separate from changes to behaviour.

### Core Principles

- **Explain Purpose, Not Syntax**: Comments explain *why* a section exists, its responsibilities, invariants, side effects, or non-obvious trade-offs — never restate what the code literally does.
- **Zero Noise**: Remove dead, commented-out code, stale TODOs, AI-generated filler narration, and redundant line-by-line comments.
- **File-Level Header**: Every non-trivial source file begins with a concise module header stating its purpose and boundary.
- **Section Dividers**: Group related imports, types/constants, public entry points, and internal helpers with consistent section headers in files longer than ~80 lines.
- **Preserved Directives (Never Strip)**: Always keep shebangs (`#!/usr/bin/env ...`), userscript metadata blocks (`// ==UserScript==` ... `// ==/UserScript==`), SwiftPM manifests (`// swift-tools-version:`), compiler/linter pragmas (`@ts-expect-error`, `@ts-ignore`, `eslint-disable`, `noqa`, `type: ignore`, `swiftlint:disable`, `rubocop:disable`), license/copyright notices, and third-party/vendored source headers.

### Language-Specific Commenting Formats

| Language | File Header | Section Divider | Public API / Symbol Doc | Inline Note |
| :--- | :--- | :--- | :--- | :--- |
| **TypeScript / JavaScript** (`.ts`, `.tsx`, `.js`, `.jsx`, `.mjs`) | `/** @module <name> — <one-line purpose> */` | `// --- <Section Title> ---` | TSDoc / JSDoc `/** ... */` with `@param` / `@returns` when non-obvious | `// <concise why>` |
| **Swift** (`.swift`) | `// <FileName> — <one-line purpose>` | `// MARK: - <Section Title>` | DocC `/// <summary>` on public types, methods, and protocols | `// <concise why>` |
| **Python** (`.py`) | Module docstring `"""<One-line purpose>."""` | `# --- <Section Title> ---` | Google-style docstring (`Args:`, `Returns:`, `Raises:`) on public APIs | `# <concise why>` |
| **C / C++** (`.c`, `.cpp`, `.h`, `.hpp`) | `/** @file <name> — <one-line purpose> */` | `// --- <Section Title> ---` | Doxygen `/** ... */` on exported functions and structs | `// <concise why>` |
| **Shell** (`.sh`, extensionless) | `# <script> — <purpose, prerequisites, side effects>` (below `#!`) | `# --- <Section Title> ---` | `# <func>: <purpose and inputs>` directly above function | `# <concise why>` |
| **Ruby / Homebrew** (`.rb`) | `# <formula/cask> — <one-line purpose>` | `# --- <Section Title> ---` | YARD-style `# <summary>` above custom helpers | `# <concise why>` |
| **SQL** (`.sql`) | `-- <migration/query> — <intent and invariants>` | `-- --- <Section Title> ---` | `-- <summary>` above views, functions, and DDL blocks | `-- <concise why>` |
| **HTML** (`.html`) | `<!-- <page/component> — <one-line purpose> -->` | `<!-- <Section Title> -->` | Landmark comments on major regions only | `<!-- <concise why> -->` |
| **CSS** (`.css`) | `/* <stylesheet> — <one-line purpose> */` | `/* --- <Section Title> --- */` | Group comments on token sets and layout systems | `/* <concise why> */` |

### Exemptions

- **Upstream Forks & Archived Repos**: `TornTools`, `GeoFS_LiverySelector`, `Homebrew-BrewStore`, and `Homebrew-Juicer` are exempt from workspace-wide comment rewrites.
- **Vendored / Third-Party Code**: Never strip or rewrite comments inside vendored engines or libraries (for example, Stockfish C/C++ sources in `Lichess-AutoPlayer`) or generated output directories (`dist/`, `build/`, `userscripts/`).

For each change, record the commands run, known failures, and any rollback or recovery step the next maintainer will need. Keep validation close to the code that owns the behaviour. See [Policy And Pre-Flight](check.md) for the pilot checks.
