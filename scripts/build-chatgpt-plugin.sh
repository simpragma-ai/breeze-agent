#!/usr/bin/env bash
# Builds the ChatGPT/Codex plugin ZIP from the tracked source in openai/.
# Run this after any change to openai/ (copy, icon, MCP config), then upload
# the resulting ZIP at platform.openai.com/plugins (org: simpragma, project:
# Breeze Prod) -> Upload new or existing plugin.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$ROOT/openai"
DIST="$ROOT/dist"
OUT="$DIST/breeze-ai-voice-agent.zip"

VERSION=$(python3 -c "import json; print(json.load(open('$SRC/plugin.json'))['version'])")

mkdir -p "$DIST"
rm -f "$OUT"

cd "$SRC"
zip -r -X "$OUT" . -x ".DS_Store" -x "__MACOSX/*" >/dev/null

echo "Built $OUT (plugin.json version $VERSION)"
