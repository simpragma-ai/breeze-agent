#!/usr/bin/env bash
# Checks both plugins, then builds the ChatGPT plugin ZIP from openai/.
# Upload it at platform.openai.com/plugins -> Breeze AI Voice Agent -> Upload new version.
# Reviewer credentials go in that dashboard, never in this repository.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$ROOT/openai"
VERSION=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['version'])" "$SRC/plugin.json")
OUT="$ROOT/dist/breeze-ai-voice-agent-$VERSION.zip"

python3 "$ROOT/scripts/check-plugins.py"
mkdir -p "$ROOT/dist"
rm -f "$OUT"
cd "$SRC"
zip -r -X "$OUT" . -x "*.DS_Store" -x "__MACOSX/*" >/dev/null
echo "Built $OUT"
