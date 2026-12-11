#!/usr/bin/env bash
set -euo pipefail

# Opt-in local Git hook installer for BigBrainDevBros and AMFI-Disable repositories.
# Usage: bash /path/to/.github/scripts/install-hooks.sh [target-repo-dir]

TARGET_DIR="${1:-.}"
REPO_ROOT="$(git -C "$TARGET_DIR" rev-parse --show-toplevel)"
HOOKS_DIR="$(git -C "$REPO_ROOT" rev-parse --git-path hooks)"
mkdir -p "$HOOKS_DIR"

cat > "$HOOKS_DIR/commit-msg" <<'HOOK'
#!/usr/bin/env bash
set -euo pipefail

MSG_FILE="$1"
SUBJECT="$(head -n 1 "$MSG_FILE" | tr -d '\r')"

if [[ "$SUBJECT" == Merge\ * || "$SUBJECT" == Revert\ * ]]; then
  exit 0
fi

if ! [[ "$SUBJECT" =~ ^(feat|fix|docs|ci|chore|refactor|test|perf|style):\ [a-z0-9]+\ [a-z0-9]+\ [a-z0-9]+$ ]]; then
  echo "[hook] Invalid commit subject: '$SUBJECT'" >&2
  echo "[hook] Expected format: 'type: word1 word2 word3' (lowercase, no scope or punctuation)" >&2
  exit 1
fi
HOOK
chmod +x "$HOOKS_DIR/commit-msg"

cat > "$HOOKS_DIR/pre-push" <<'HOOK'
#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel)"
CHECKER=""
for candidate in \
  "$REPO_ROOT/scripts/check-compliance.py" \
  "$REPO_ROOT/../.github/scripts/check-compliance.py"; do
  if [[ -f "$candidate" ]]; then
    CHECKER="$candidate"
    break
  fi
done

if [[ -n "$CHECKER" ]]; then
  python3 "$CHECKER" --skip-commits
else
  # Fallback fast check when canonical checker is not alongside the repo
  if git ls-files | grep -vE '^(CNAME|AGENTS\.md|Package\.swift|\.github/CODEOWNERS|\.github/ISSUE_TEMPLATE/|Sources/CatNest/|Sources/catnestmain/|dist/[^/]+/assets/)' | grep -q '[A-Z]'; then
    echo "[hook] Uppercase tracked path found; see template.md naming rules." >&2
    exit 1
  fi
fi
HOOK
chmod +x "$HOOKS_DIR/pre-push"

echo "Installed commit-msg and pre-push hooks in $HOOKS_DIR"
