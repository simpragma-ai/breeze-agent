#!/usr/bin/env bash
# Check both plugins and build what each store needs, from the last commit.
#
#   ChatGPT  dist/breeze-ai-voice-agent-<version>.zip
#            Upload at platform.openai.com/plugins -> Breeze AI Voice Agent -> Upload new version.
#            Reviewer credentials go in that dashboard, never in this repository.
#   Claude   no ZIP: its directory and `claude plugin install` read claude/ from GitHub.
#
# GitHub runs this on every push; a tag openai-v<version> also puts the ZIP on a release.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

# Only committed files are packed, so a stray local file can't reach a store.
if [ -n "$(git status --porcelain -- openai claude .claude-plugin)" ]; then
  echo "Commit or remove these first:" >&2
  git status --short -- openai claude .claude-plugin >&2
  exit 1
fi

python3 scripts/check-plugins.py
if command -v claude >/dev/null; then
  claude plugin validate claude --strict
else
  echo "Skipped 'claude plugin validate': Claude Code isn't installed here"
fi

VERSION=$(python3 -c "import json; print(json.load(open('openai/plugin.json'))['version'])")
OUT="dist/breeze-ai-voice-agent-$VERSION.zip"
mkdir -p dist
git archive --format=zip -o "$OUT" HEAD:openai
echo "ChatGPT: built $PWD/$OUT"
echo "Claude:  nothing to upload, it reads claude/ from GitHub"
