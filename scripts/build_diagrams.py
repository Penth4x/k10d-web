#!/usr/bin/env python3
"""build_diagrams.py <xray checkout> <out dir>: copy the X-ray memory-map diagrams and write a gallery page.

Each top-level directory of the X-ray repo that holds images becomes a section (sorted by name, so the
"1st/2nd/3nd Generation" directories come out in order); each image is one body, titled by its file name.
"""
import html, os, shutil, sys
from urllib.parse import quote

IMG = (".jpg", ".jpeg", ".png", ".svg", ".webp")
# bodies with an emulator on the site (build_site.sh builds /emulator/ only when QEMU_DIR is set): stem -> page
EMULATED = {"k10d": "../emulator/"} if os.environ.get("QEMU_DIR") else {}

def main(src, out):
    os.makedirs(out, exist_ok=True)
    sections = []
    for d in sorted(os.listdir(src)):
        p = os.path.join(src, d)
        if d.startswith(".") or not os.path.isdir(p):
            continue
        imgs = sorted(f for f in os.listdir(p) if f.lower().endswith(IMG))
        if not imgs:
            continue
        os.makedirs(os.path.join(out, d), exist_ok=True)
        for f in imgs:
            shutil.copy2(os.path.join(p, f), os.path.join(out, d, f))
        sections.append((d, imgs))
    if not sections:
        sys.exit(f"no diagrams found under {src}")
    parts = []
    for d, imgs in sections:
        parts.append(f"<h2>{html.escape(d)}</h2>\n<div class=grid>")
        for f in imgs:
            name = os.path.splitext(f)[0]
            url = quote(d) + "/" + quote(f)
            emu = EMULATED.get(name.lower())
            extra = f' · <a href="{emu}">emulator</a>' if emu else ""
            parts.append(f'<figure><a href="{url}"><img src="{url}" alt="{html.escape(name)}" loading="lazy"></a>'
                         f"<figcaption>{html.escape(name)}{extra}</figcaption></figure>")
        parts.append("</div>")
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pentax memory-map diagrams — X-ray</title>
<style>
 body{{background:#111;color:#ddd;font:15px/1.5 system-ui,sans-serif;margin:0 auto;max-width:1100px;padding:24px}}
 a{{color:#8cf}} .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px}}
 figure{{margin:0;background:#1c1c1c;border:1px solid #333;border-radius:8px;padding:8px}}
 img{{width:100%;height:auto;display:block;border-radius:4px}} figcaption{{margin-top:6px}}
 .note{{color:#aaa}}
</style></head><body>
<p><a href="../">← back</a></p>
<h1>Memory-map block diagrams</h1>
<p class=note>From <a href="https://github.com/Penth4x/xray">Penth4x/xray</a>. These are reference diagrams, not verified
memory maps: the emulator work has found details that differ from the hardware. Click a diagram for the full image.</p>
{chr(10).join(parts)}
</body></html>
"""
    with open(os.path.join(out, "index.html"), "w") as fh:
        fh.write(page)
    print(f"diagrams: {sum(len(i) for _, i in sections)} images in {len(sections)} sections -> {out}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
