#!/usr/bin/env bash
# Build a reading PDF of the assembled study.
#
#   bash tools/build_pdf.sh                 # newest final/perth-civic-study-*.md
#   bash tools/build_pdf.sh final/FILE.md   # a specific file
#
# Needs pandoc and Chrome or Chromium. Output goes to build/.
set -euo pipefail
cd "$(dirname "$0")/.."

SRC="${1:-$(ls final/perth-civic-study-*.md | sort | tail -n 1)}"
NAME="$(basename "$SRC" .md)"
mkdir -p build

pandoc "$SRC" \
  --from gfm-tex_math_dollars --to html5 --standalone \
  --metadata pagetitle="Greater Perth Civic Area Study" \
  --css tools/print.css --embed-resources \
  --resource-path="$(dirname "$SRC")" \
  -o "build/$NAME.html"

CHROME="${CHROME:-$(command -v google-chrome || command -v chromium || command -v chromium-browser || true)}"
if [ -z "$CHROME" ]; then
  echo "Chrome or Chromium not found; set CHROME=/path/to/chrome" >&2
  exit 1
fi

"$CHROME" --headless --no-sandbox --disable-gpu \
  --no-pdf-header-footer --print-to-pdf-no-header \
  --print-to-pdf="build/$NAME.pdf" "file://$PWD/build/$NAME.html"

echo "Built build/$NAME.pdf"
