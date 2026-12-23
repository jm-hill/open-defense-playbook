#!/usr/bin/env bash
# Regenerate every figure in this directory into docs/assets/images/<name>.png:
#   <name>.diagram.yml -> ddlayout.py (ELK layout through Node.js + elkjs) -> <name>.html
#   <name>.html        -> render_html.py (Playwright with Chromium)        -> <name>.png
#   <name>.py          -> matplotlib charts                                 -> <name>.png
#   <name>.dot         -> Graphviz, if any remain                           -> <name>.png
set -euo pipefail
cd "$(dirname "$0")"
out=../../docs/assets/images
shopt -s nullglob
for f in *.dot; do
  dot -Tpng -Gdpi=150 "$f" -o "$out/${f%.dot}.png"
  echo "rendered $out/${f%.dot}.png"
done
for f in *.py; do
  case "$f" in render_html.py|ddlayout.py) continue ;; esac
  python3 "$f"
done
# Diagram specs: the generated .html files are committed, so a machine without Node.js
# still renders the last layout; it only cannot change one.
specs=(*.diagram.yml)
if [ ${#specs[@]} -gt 0 ]; then
  if command -v node >/dev/null && [ -d node_modules/elkjs ]; then
    python3 ddlayout.py
  else
    echo "skipped *.diagram.yml: install Node.js, then run 'npm ci --ignore-scripts' in tools/diagrams"
  fi
fi
# HTML/SVG sources (diagram-design style) need Playwright with Chromium; skip them if it is missing.
html=(*.html)
if [ ${#html[@]} -gt 0 ]; then
  if python3 -c 'import playwright' 2>/dev/null; then
    python3 render_html.py
  else
    echo "skipped *.html: install playwright (pip install playwright && python -m playwright install chromium)"
  fi
fi
