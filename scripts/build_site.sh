#!/bin/bash
# build_site.sh <out dir>: assemble the Pages site from already-built inputs. Used by the Pages workflow and for
# local testing. Film Lab is its own Pages site (Penth4x/k10d-film-lab); the front page links to it.
#   XRAY_DIR      Penth4x/xray checkout
#   QEMU_DIR      optional: Penth4x/qemu checkout with build-wasm/qemu-system-frn.{js,wasm} built
#                 (contrib/k10d-web/build.sh); without it there is no /emulator/ and no emulator link
#   COI_JS        with QEMU_DIR: coi-serviceworker.js (COOP/COEP for hosts that cannot send headers)
#   SIZZLE_REEL_ID optional: YouTube video id embedded on the front page
#   BUILD_INFO    optional: text appended to the front page footer (e.g. source commits)
set -euo pipefail
OUT=${1:?usage: build_site.sh <out dir>}
HERE=$(cd "$(dirname "$0")/.." && pwd)
: "${XRAY_DIR:?}"
rm -rf "$OUT"; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)   # absolute: later steps cd elsewhere

# front page
python3 - "$HERE/site/index.html" "$OUT/index.html" <<'EOF'
import html, os, re, sys
s = open(sys.argv[1]).read()
vid = os.environ.get("SIZZLE_REEL_ID", "").strip()
if vid:
    if not re.fullmatch(r"[A-Za-z0-9_-]{6,20}", vid):
        sys.exit(f"SIZZLE_REEL_ID does not look like a YouTube id: {vid!r}")
    s = s.replace("<!-- SIZZLE_REEL -->",
        f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="PentH4x video" '
        'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>')
if not os.environ.get("QEMU_DIR"):
    s = re.sub(r'\s*<a class="card" href="emulator/">.*?</a>', "", s, flags=re.S)
info = os.environ.get("BUILD_INFO", "").strip()
if info:
    s = s.replace("<!-- BUILD_INFO -->", " · " + html.escape(info))
open(sys.argv[2], "w").write(s)
EOF
[ -f "$HERE/site/og.jpg" ] && cp "$HERE/site/og.jpg" "$OUT/og.jpg"

# emulator (optional): the page lives in qemu (contrib/k10d-web), next to the wasm it loads
if [ -n "${QEMU_DIR:-}" ]; then
  : "${COI_JS:?COI_JS is needed with QEMU_DIR}"
  mkdir -p "$OUT/emulator"
  for f in qemu-system-frn.js qemu-system-frn.wasm; do
    [ -s "$QEMU_DIR/build-wasm/$f" ] || { echo "missing $QEMU_DIR/build-wasm/$f"; exit 1; }
    cp "$QEMU_DIR/build-wasm/$f" "$OUT/emulator/"
  done
  cp "$QEMU_DIR/contrib/k10d-web/index.html" "$OUT/emulator/index.html"
  cp "$COI_JS" "$OUT/emulator/coi-serviceworker.js"
fi

# diagrams from X-ray
python3 "$HERE/scripts/build_diagrams.py" "$XRAY_DIR" "$OUT/diagrams"

# the guide (site/guide/guide.md and the figures beside it)
mkdir -p "$OUT/guide"
python3 "$HERE/scripts/md2html.py" "$HERE/site/guide/guide.md" "$OUT/guide/index.html" "Pentax K10D: the PentH4X firmware"
( cd "$HERE/site/guide" && find . -type f ! -name '*.md' -exec cp --parents {} "$OUT/guide/" \; )

# guard: never publish Pentax firmware (the emulator takes it from the visitor's own file)
if find "$OUT" -iname 'FWDC*' -o -iname 'fw.bin' | grep -q .; then echo "refusing: firmware image in site"; exit 1; fi
touch "$OUT/.nojekyll"
du -sh "$OUT" | cut -f1 | sed 's/^/site size: /'
