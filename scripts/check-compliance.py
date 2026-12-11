#!/usr/bin/env python3
"""Canonical BigBrainDevBros repository compliance checker.

Runs locally or in CI with zero third-party dependencies. Checks:
- Lowercase tracked file and directory names (with explicit canonical exceptions)
- Zero Unicode emojis or GitHub emoji shortcodes in Markdown prose
- Zero direct binary download links in Markdown
- Valid repository-relative Markdown links (no file:// or broken targets)
- Bilingual paired README/CONTRIBUTING reciprocal links when .zh-cn.md exists
- Commit message convention: `type: word1 word2 word3`
"""

from __future__ import annotations

import argparse
import os
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

SUBJECT_RE = re.compile(r"^(?:feat|fix|docs|ci|chore|refactor|test|perf|style): [a-z0-9]+ [a-z0-9]+ [a-z0-9]+$")
FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"(`+).*?\1")
EMOJI_RE = re.compile(
    r"[\U0001f1e6-\U0001f1ff\U0001f300-\U0001faff\u2600-\u27bf\ufe0f]|"
    r"(?<![\w:/]):(?:white_check_mark|rocket|x|warning|heavy_check_mark|sparkles|tada|bug|fire|star|check|bulb):(?![\w/])"
)
LINK_RE = re.compile(
    r"(\]\(\s*<?|^\s{0,3}\[[^\]]+\]:\s*<?|<(?=https?://)|(?<![\w/<])(?=https?://))([^\s<>()]+)"
)
BINARY_RE = re.compile(r"\.(?:dmg|pkg|zip|tar\.gz|app|exe|msi|apk|deb|rpm|bin|iso|7z|tgz)$", re.I)

EXACT_UPPERCASE_EXEMPTIONS = {
    "CNAME",
    "AGENTS.md",
    "Package.swift",
    ".github/CODEOWNERS",
}
PREFIX_UPPERCASE_EXEMPTIONS = (
    ".github/ISSUE_TEMPLATE/",
    "Sources/CatNest/",
    "Sources/catnestmain/",
)
VITE_ASSET_RE = re.compile(r"^dist/[^/]+/assets/")

BILINGUAL_PAIRS = (
    Path("readme.md"),
    Path("profile/readme.md"),
    Path("contributing.md"),
    Path(".github/contributing.md"),
    Path("docs/wiki/home.md"),
)


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args])


def is_uppercase_exempt(path: str) -> bool:
    if path in EXACT_UPPERCASE_EXEMPTIONS:
        return True
    if any(path.startswith(prefix) for prefix in PREFIX_UPPERCASE_EXEMPTIONS):
        return True
    if VITE_ASSET_RE.match(path):
        return True
    return False


def check_markdown(path: str, known_paths: set[str]) -> list[str]:
    problems: list[str] = []
    try:
        source = Path(path).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [f"{path}: unable to read UTF-8 Markdown ({exc})"]

    lines = source.splitlines(keepends=True)
    fence = ""
    in_frontmatter = (
        bool(lines)
        and lines[0].strip() == "---"
        and any(line.strip() in ("---", "...") for line in lines[1:])
    )

    for line_no, line in enumerate(lines, 1):
        if in_frontmatter:
            if line_no > 1 and line.strip() in ("---", "..."):
                in_frontmatter = False
            continue
        marker = FENCE_RE.match(line)
        if marker:
            delim = marker.group(1)
            if not fence:
                fence = delim
            elif delim.startswith(fence) and not line[marker.end() :].strip():
                fence = ""
            continue
        if fence or line.startswith(("    ", "\t")):
            continue

        prose = INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), line)
        if EMOJI_RE.search(prose):
            problems.append(f"{path}:{line_no}: prohibited emoji or shortcode in Markdown")

        for match in LINK_RE.finditer(prose):
            target = match.group(2)
            if not match.group(1) or match.group(1) == "<":
                target = target.rstrip(".,;")
            try:
                url = urlsplit(target)
            except ValueError:
                problems.append(f"{path}:{line_no}: invalid link {target}")
                continue
            pathname = unquote(url.path)
            if url.scheme == "file":
                problems.append(f"{path}:{line_no}: prohibited local file:// link {target}")
                continue
            if BINARY_RE.search(pathname):
                problems.append(f"{path}:{line_no}: prohibited direct binary link {target}")
            if url.scheme or url.netloc or not pathname or pathname.startswith("/"):
                continue
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), pathname))
            if resolved not in known_paths and not Path(resolved).exists():
                problems.append(f"{path}:{line_no}: broken relative link {target}")

    return problems


def check_bilingual_links() -> list[str]:
    problems: list[str] = []
    for english in BILINGUAL_PAIRS:
        chinese = english.with_suffix(".zh-cn.md")
        if not (english.exists() or chinese.exists()):
            continue
        if english.exists() and chinese.exists():
            for page, counterpart in ((english, chinese), (chinese, english)):
                text = page.read_text(encoding="utf-8")
                pattern = rf"\[[^\]]+\]\((?:\./)?{re.escape(counterpart.name)}\)"
                if not re.search(pattern, text):
                    problems.append(f"{page}: missing reciprocal link to {counterpart.name}")
    return problems


def check_commits(base_ref: str) -> list[str]:
    problems: list[str] = []
    if base_ref and not re.fullmatch(r"0+", base_ref):
        rev_range = f"{base_ref}..HEAD"
    else:
        rev_range = "HEAD~1..HEAD"
    try:
        raw = git("log", "--format=%h%x00%s", rev_range).decode("utf-8", errors="replace")
    except subprocess.CalledProcessError:
        raw = git("log", "-1", "--format=%h%x00%s").decode("utf-8", errors="replace")

    for line in raw.splitlines():
        if "\0" not in line:
            continue
        sha, subject = line.split("\0", 1)
        if subject.startswith("Merge "):
            continue
        if not SUBJECT_RE.fullmatch(subject):
            problems.append(f"{sha}: invalid commit subject '{subject}' (expected 'type: word1 word2 word3')")
    return problems


def load_ignore_prefixes() -> tuple[str, ...]:
    ignore_file = Path(".complianceignore")
    if not ignore_file.is_file():
        return ()
    prefixes: list[str] = []
    for raw_line in ignore_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line and not line.startswith("#"):
            prefixes.append(line.lstrip("./"))
    return tuple(prefixes)


def is_ignored(path: str, ignore_prefixes: tuple[str, ...]) -> bool:
    return any(path == p.rstrip("/") or path.startswith(p) for p in ignore_prefixes)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check BigBrainDevBros repository compliance.")
    parser.add_argument("--base", default="", help="Base commit SHA/ref for commit message checks.")
    parser.add_argument("--skip-commits", action="store_true", help="Skip commit subject verification.")
    parser.add_argument("--skip-markdown", action="store_true", help="Skip Markdown prose and link checks.")
    args = parser.parse_args()

    repo_root = os.fsdecode(git("rev-parse", "--show-toplevel").rstrip(b"\n"))
    os.chdir(repo_root)

    ignore_prefixes = load_ignore_prefixes()
    entries = git("ls-files", "-z").split(b"\0")
    tracked = [os.fsdecode(e) for e in entries if e]
    known_paths = set(tracked)
    for item in tracked:
        known_paths.update(str(parent) for parent in Path(item).parents)

    problems: list[str] = []
    folded: dict[str, list[str]] = {}
    for path in tracked:
        folded.setdefault(path.casefold(), []).append(path)
        if is_ignored(path, ignore_prefixes):
            continue
        if not is_uppercase_exempt(path) and re.search(r"[A-Z]", path):
            problems.append(f"{path}: tracked path must be lowercase")

    for colliding in folded.values():
        if len(colliding) > 1:
            problems.append(f"case-insensitive path collision: {', '.join(sorted(colliding))}")

    if not args.skip_markdown:
        for path in sorted(tracked):
            if is_ignored(path, ignore_prefixes):
                continue
            if path.lower().endswith(".md") and Path(path).is_file() and not Path(path).is_symlink():
                problems.extend(check_markdown(path, known_paths))
        problems.extend(check_bilingual_links())

    if not args.skip_commits:
        problems.extend(check_commits(args.base))

    if problems:
        for problem in problems:
            print(f"[compliance] {problem}", file=sys.stderr)
        return 1

    print(f"[compliance] Passed all checks ({len(tracked)} tracked files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
