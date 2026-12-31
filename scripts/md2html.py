#!/usr/bin/env python3
"""md2html.py <in.md> <out.html> <title>: render the guide's Markdown to a standalone page in the site's style.

Covers the subset the guide uses: headings (# .. ####, with ids), paragraphs, block quotes, bullet and numbered
lists, tables, horizontal rules, images (an image alone in a paragraph becomes a figure; an italic paragraph right
after it is its caption) and inline code, bold, italic, links and images. Standard library only, so the Pages
workflow needs nothing installed.
"""
import html, re, sys

def inline(t):
    codes = []
    t = re.sub(r"`([^`]+)`", lambda m: codes.append(m.group(1)) or f"\x00{len(codes) - 1}\x00", t)
    t = html.escape(t, quote=False)
    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: f'<img src="{html.escape(m.group(2))}" alt="{m.group(1)}" loading="lazy">', t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{html.escape(codes[int(m.group(1))], quote=False)}</code>", t)

def slug(t, seen):
    s = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>|`", "", t).lower()).strip("-") or "section"
    base, n = s, 2
    while s in seen:
        s, n = f"{base}-{n}", n + 1
    seen.add(s)
    return s

def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]

def render(md):
    lines, out, i, seen, toc = md.split("\n"), [], 0, set(), []
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            lvl, text = len(m.group(1)), m.group(2).strip()
            sid = slug(text, seen)
            if lvl == 2: toc.append((sid, inline(text)))
            out.append(f'<h{lvl} id="{sid}">{inline(text)}</h{lvl}>'); i += 1; continue
        if re.match(r"^\s*(-{3,}|\*{3,})\s*$", ln):
            out.append("<hr>"); i += 1; continue
        if ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            head = cells(ln); i += 2; rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(cells(lines[i])); i += 1
            t = ["<div class=tw><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"]
            t += ["<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows]
            out.append("".join(t) + "</tbody></table></div>"); continue
        if ln.startswith(">"):
            q = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(lines[i][1:].strip()); i += 1
            out.append(f"<blockquote><p>{inline(' '.join(q))}</p></blockquote>"); continue
        m = re.match(r"^\s*([-*]|\d+\.)\s+", ln)
        if m:
            tag = "ol" if m.group(1)[0].isdigit() else "ul"; items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                item = re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i]); i += 1
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
                    item += " " + lines[i].strip(); i += 1
                items.append(f"<li>{inline(item)}</li>")
            out.append(f"<{tag}>{''.join(items)}</{tag}>"); continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|>|\s*\||\s*([-*]|\d+\.)\s|\s*-{3,}\s*$)", lines[i]):
            para.append(lines[i].strip()); i += 1
        if len(para) == 2 and re.fullmatch(r"!\[[^\]]*\]\([^)\s]+\)", para[0]) and re.fullmatch(r"\*[^*].*\*", para[1]):
            out.append(f"<figure>{inline(para[0])}<figcaption>{inline(para[1][1:-1])}</figcaption></figure>"); continue
        text = " ".join(para)
        if re.fullmatch(r"!\[[^\]]*\]\([^)\s]+\)", text):
            cap = ""
            j = i
            while j < len(lines) and not lines[j].strip(): j += 1
            if j < len(lines) and re.fullmatch(r"\*[^*].*\*", lines[j].strip()):
                cap = f"<figcaption>{inline(lines[j].strip()[1:-1])}</figcaption>"; i = j + 1
            out.append(f"<figure>{inline(text)}{cap}</figure>")
        else:
            out.append(f"<p>{inline(text)}</p>")
    return "\n".join(out), toc

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
 body{{background:#111;color:#ddd;font:16px/1.6 system-ui,sans-serif;margin:0 auto;max-width:880px;padding:24px}}
 a{{color:#8cf}} h1{{font-size:1.7em;line-height:1.25}} h2{{margin-top:2em;border-bottom:1px solid #333;padding-bottom:4px}}
 code{{background:#222;border-radius:3px;padding:0 4px;font-size:.92em}}
 .tw{{overflow-x:auto}} table{{border-collapse:collapse;margin:1em 0;font-size:.93em}}
 th,td{{border:1px solid #333;padding:6px 9px;vertical-align:top;text-align:left}} th{{background:#1c1c1c}}
 figure{{margin:1.5em 0}} figure img,p img{{max-width:100%;height:auto;border-radius:6px;display:block}}
 figcaption{{color:#999;font-size:.9em;margin-top:6px}}
 blockquote{{border-left:3px solid #8cf;margin:1em 0;padding:2px 14px;background:#181818}}
 nav.toc{{background:#181818;border:1px solid #333;border-radius:8px;padding:10px 16px;margin:1.5em 0}}
 nav.toc ul{{margin:4px 0;padding-left:0;list-style:none}} hr{{border:0;border-top:1px solid #333;margin:2em 0}}
</style></head><body>
<p><a href="../">← back</a></p>
{body}
</body></html>
"""

def main(src, dst, title):
    body, toc = render(open(src, encoding="utf-8").read())
    if toc:   # contents after the first heading block
        nav = "<nav class=toc><strong>Contents</strong><ul>" + "".join(f'<li><a href="#{s}">{t}</a></li>' for s, t in toc) + "</ul></nav>"
        k = body.find("<h2")
        body = body[:k] + nav + "\n" + body[k:] if k >= 0 else body + nav
    open(dst, "w", encoding="utf-8").write(PAGE.format(title=html.escape(title), body=body))

if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
