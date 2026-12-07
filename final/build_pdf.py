#!/usr/bin/env python3
"""Build the First edition print PDF (Classic Formal) with WeasyPrint.

    python3 final/build_pdf.py

Reads final/perth-civic-study-v1.2-draft-02-2026-11-22.md and writes, beside this
script:

    greater-perth-civic-study-first-edition-v1.0.html
    first-edition-print.css
    greater-perth-civic-study-first-edition-v1.0.pdf

Figures are taken from final/figures/. Working greyscale/vector notes are omitted
from the print HTML.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import markdown
from weasyprint import CSS, HTML

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "perth-civic-study-v1.2-draft-02-2026-11-22.md"
HTML_OUT = ROOT / "greater-perth-civic-study-first-edition-v1.0.html"
CSS_OUT = ROOT / "first-edition-print.css"
PDF_OUT = ROOT / "greater-perth-civic-study-first-edition-v1.0.pdf"

# Classic Formal palette (08-visuals/classic_formal.py / tools/print.css)
BG = "#F8F6F1"
TEXT = "#2C2C2C"
CAPTION = "#5A5A5A"
RULE = "#D9D4CC"
PRIORITY = "#6B2D3C"
STRENGTH = "#2F5D3A"

CSS_TEXT = f"""\
/* Classic Formal print stylesheet for the First edition PDF.
   Palette from 08-visuals/classic_formal.py and tools/print.css. */
@page {{
  size: A4;
  margin: 18mm 16mm 20mm 16mm;
  @top-center {{
    content: "Greater Perth Civic Area Study — First edition";
    font-family: "Source Serif Pro", "Liberation Serif", Georgia, serif;
    font-size: 8pt;
    color: {CAPTION};
  }}
  @bottom-center {{
    content: counter(page);
    font-family: "Source Serif Pro", "Liberation Serif", Georgia, serif;
    font-size: 9pt;
    color: {CAPTION};
  }}
}}
@page :first {{
  margin: 0;
  background: {BG};
  @top-center {{ content: none; }}
  @bottom-center {{ content: none; }}
}}

html {{ background: #ffffff; }}
body {{
  font-family: "Source Serif Pro", "Liberation Serif", "Source Serif 4", Georgia, "Times New Roman", serif;
  font-size: 10.5pt;
  line-height: 1.45;
  color: {TEXT};
  margin: 0;
  hyphens: auto;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}}

/* ----- Cover ----- */
.cover {{
  box-sizing: border-box;
  width: 210mm;
  height: 297mm;
  display: flex;
  flex-direction: column;
  background: {BG};
  break-after: page;
  page-break-after: always;
}}
.cover-band {{
  flex: 0 0 8mm;
  height: 8mm;
  background: {PRIORITY};
}}
.cover-band.bottom {{
  flex: 0 0 5mm;
  height: 5mm;
}}
.cover-inner {{
  flex: 1 1 auto;
  display: flex;
  flex-direction: column;
  padding: 14mm 18mm 10mm 18mm;
  min-height: 0;
}}
.cover-title {{
  flex: 0 0 auto;
}}
.cover .kicker {{
  font-size: 10pt;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: {PRIORITY};
  margin: 0 0 8pt;
}}
.cover h1 {{
  font-size: 28pt;
  line-height: 1.12;
  font-weight: 600;
  color: {TEXT};
  margin: 0 0 10pt;
  border: 0;
  padding: 0;
}}
.cover .edition {{
  font-size: 13pt;
  font-style: italic;
  font-weight: 400;
  color: {PRIORITY};
  margin: 0 0 12pt;
}}
.cover .rule {{
  border: 0;
  border-top: 2.5pt solid {PRIORITY};
  width: 42mm;
  margin: 0;
}}
.cover-visual {{
  flex: 1 1 auto;
  display: flex;
  align-items: flex-start;
  justify-content: center;
  min-height: 0;
  margin: 8mm 0 0;
}}
.cover-visual img {{
  display: block;
  width: 100%;
  height: auto;
  max-height: 148mm;
  object-fit: contain;
}}

.cover-foot {{
  flex: 0 0 auto;
  padding-top: 8mm;
}}
.cover .footer-rule {{
  border: 0;
  border-top: 0.8pt solid {RULE};
  width: 42mm;
  margin: 0 0 8pt;
}}
.cover .meta {{
  font-size: 10pt;
  color: {CAPTION};
  margin: 0;
  line-height: 1.5;
}}

/* ----- Table of contents ----- */
.toc-pages {{
  break-before: page;
}}
.toc-pages h1 {{
  font-size: 18pt;
  margin: 0 0 12pt;
  padding-bottom: 4pt;
  border-bottom: 1.5pt solid {PRIORITY};
}}
.toc {{
  list-style: none;
  padding: 0;
  margin: 0;
}}
.toc li {{
  margin: 0;
  padding: 1.5pt 0;
}}
.toc a {{
  color: {TEXT};
  text-decoration: none;
  display: block;
}}
.toc a::after {{
  content: leader('.') target-counter(attr(href url), page);
  color: {CAPTION};
  font-variant-numeric: tabular-nums;
}}
.toc .level-2 {{
  margin-left: 14pt;
  font-size: 10pt;
}}

/* ----- Body ----- */
.study-body {{
  break-before: page;
}}
h1, h2, h3, h4 {{
  font-family: "Source Serif Pro", "Liberation Serif", Georgia, serif;
  color: {TEXT};
  line-height: 1.25;
  break-after: avoid;
  hyphens: none;
}}
h1 {{ font-size: 20pt; margin: 0 0 8pt; }}
h2 {{
  font-size: 14.5pt;
  margin: 16pt 0 6pt;
  padding-bottom: 3pt;
  border-bottom: 1.5pt solid {PRIORITY};
}}
h2.main-section {{
  break-before: page;
  margin-top: 0;
}}
h3 {{ font-size: 12pt; margin: 13pt 0 4pt; }}
h4 {{ font-size: 11pt; margin: 11pt 0 4pt; }}
p, li {{ orphans: 3; widows: 3; }}
a {{ color: {PRIORITY}; text-decoration: none; }}
hr {{
  border: 0;
  border-top: 1pt solid {RULE};
  margin: 12pt 0;
}}
blockquote {{
  margin: 8pt 0;
  padding: 4pt 10pt;
  border-left: 3pt solid {STRENGTH};
  background: {BG};
  color: {TEXT};
}}
strong {{ font-weight: 600; }}

/* Tables: shrink to the type width; wrap rather than overflow. */
.table-wrap {{
  width: 100%;
  overflow: visible;
  margin: 8pt 0 10pt;
}}
table {{
  border-collapse: collapse;
  width: 100%;
  table-layout: auto;
  margin: 0;
  font-size: 8pt;
  line-height: 1.28;
  hyphens: auto;
}}
table.wide {{ font-size: 7pt; }}
table.xwide {{ font-size: 6.2pt; }}
thead {{ display: table-header-group; }}
tr {{ break-inside: avoid; }}
th {{
  background: {TEXT};
  color: #ffffff;
  text-align: left;
  font-weight: 600;
  hyphens: none;
}}
th, td {{
  border: 0.6pt solid {RULE};
  padding: 2.5pt 3.5pt;
  vertical-align: top;
}}
th {{
  overflow-wrap: normal;
  word-break: normal;
}}
td {{
  overflow-wrap: break-word;
  word-break: normal;
}}
tbody tr:nth-child(even) td {{ background: {BG}; }}

img {{
  max-width: 100%;
  height: auto;
  display: block;
  margin: 8pt auto;
  break-inside: avoid;
}}
figure, figure.study-figure {{
  margin: 8pt 0 12pt;
  break-inside: avoid;
  page-break-inside: avoid;
}}
figure.study-figure p {{
  font-size: 9pt;
  font-style: italic;
  color: {CAPTION};
  margin: 0 0 6pt;
}}
figure.study-figure img {{
  margin: 0 auto 0;
  max-height: 200mm;
  width: auto;
}}
figcaption, p.caption {{
  font-size: 9pt;
  font-style: italic;
  color: {CAPTION};
  margin: 2pt 0 8pt;
}}
code, pre {{
  font-family: "DejaVu Sans Mono", "Liberation Mono", Menlo, monospace;
  font-size: 8.5pt;
  hyphens: none;
}}
pre {{
  white-space: pre-wrap;
  background: {BG};
  border: 0.6pt solid {RULE};
  padding: 6pt;
}}
"""


def slugify(text: str) -> str:
    import html as htmlmod
    text = htmlmod.unescape(re.sub(r"<[^>]+>", "", text))
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.U)
    text = re.sub(r"[\s_]+", "-", text).strip("-")
    return text or "section"


def is_main_heading(title: str) -> bool:
    t = title.strip()
    return bool(re.match(r"^(Section\s+\d+|Appendix\s+[A-K])\b", t, re.I))


def _split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def _is_separator(line: str) -> bool:
    if not line.strip().startswith("|"):
        return False
    cells = _split_row(line)
    if not cells:
        return False
    return all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) or c == "" for c in cells)


def _inline(text: str) -> str:
    html = markdown.markdown(text, extensions=["extra", "smarty"], output_format="html5")
    html = re.sub(r"^<p>", "", html.strip())
    html = re.sub(r"</p>$", "", html.strip())
    return html


def convert_pipe_tables(raw: str) -> str:
    """Turn pipe tables into HTML so a mismatched separator cannot drop a table."""
    lines = raw.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        if (
            i + 1 < n
            and lines[i].lstrip().startswith("|")
            and _is_separator(lines[i + 1])
        ):
            header = _split_row(lines[i])
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].lstrip().startswith("|"):
                rows.append(_split_row(lines[i]))
                i += 1
            cols = len(header)
            def pad(cells: list[str]) -> list[str]:
                cells = list(cells)
                if len(cells) < cols:
                    cells += [""] * (cols - len(cells))
                return cells[:cols]
            parts = ['<table>', "<thead><tr>"]
            parts.extend(f"<th>{_inline(c)}</th>" for c in pad(header))
            parts.append("</tr></thead><tbody>")
            for row in rows:
                parts.append("<tr>")
                parts.extend(f"<td>{_inline(c)}</td>" for c in pad(row))
                parts.append("</tr>")
            parts.append("</tbody></table>")
            out.append("")
            out.append("".join(parts))
            out.append("")
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def prepare_markdown(raw: str) -> str:
    # Drop working-file figure notes from the print edition.
    raw = re.sub(
        r"\n\*?A greyscale check is at\*?\s*`[^`]+`\.?(?:\s*\*Vector original:\*\s*`[^`]+`\.?)?\n",
        "\n",
        raw,
    )
    raw = re.sub(r"\n\*Vector original:\*\s*`[^`]+`\.?\n", "\n", raw)
    # Remove the in-document Contents list; a paged TOC is generated instead.
    raw = re.sub(
        r"^## Contents\n(?:.*?)(?=^---\s*$|^## )",
        "",
        raw,
        count=1,
        flags=re.M | re.S,
    )
    return convert_pipe_tables(raw)


def classify_tables(html: str) -> str:
    def wrap(match: re.Match) -> str:
        table = match.group(0)
        cols = table[: table.find("</tr>") + 5].count("<th") or table[: table.find("</tr>") + 5].count("<td")
        klass = "xwide" if cols >= 12 else ("wide" if cols >= 8 else "")
        cls = f' class="{klass}"' if klass else ""
        if table.startswith("<table"):
            table = re.sub(r"^<table\b", f"<table{cls}", table, count=1)
        return f'<div class="table-wrap">{table}</div>'

    return re.sub(r"<table\b.*?</table>", wrap, html, flags=re.S)


def add_heading_ids(html: str) -> tuple[str, list[tuple[str, str, bool]]]:
    """Add ids to h1–h3 and return (html, toc entries of main h2s plus front h2s)."""
    used: dict[str, int] = {}
    toc: list[tuple[str, str, bool]] = []

    def repl(m: re.Match) -> str:
        tag, attrs, text = m.group(1), m.group(2) or "", m.group(3)
        import html as htmlmod
        plain = htmlmod.unescape(re.sub(r"<[^>]+>", "", text))
        existing = re.search(r'\bid=["\']([^"\']+)["\']', attrs)
        if existing:
            sid = existing.group(1)
        else:
            sid = slugify(plain)
            if sid in used:
                used[sid] += 1
                sid = f"{sid}-{used[sid]}"
            else:
                used[sid] = 1
        extra = ""
        if tag == "h2" and is_main_heading(plain):
            extra = " main-section"
            toc.append((sid, plain, True))
        elif tag == "h2":
            if plain.lower() in {"purpose and reader", "study area", "about this edition"}:
                toc.append((sid, plain, False))
        cls = ""
        if extra:
            if re.search(r"class=", attrs):
                attrs = re.sub(r'class="([^"]*)"', r'class="\1' + extra + '"', attrs)
            else:
                cls = f' class="{extra.strip()}"'
        if existing:
            if extra and "main-section" not in attrs:
                if re.search(r"class=", attrs):
                    attrs = re.sub(r'class="([^"]*)"', r'class="\1' + extra + '"', attrs)
                else:
                    attrs += f' class="{extra.strip()}"'
            return f"<{tag}{attrs}>{text}</{tag}>"
        return f'<{tag}{attrs}{cls} id="{sid}">{text}</{tag}>'

    html = re.sub(r"<(h[1-3])(\s[^>]*)?>(.*?)</\1>", repl, html, flags=re.S)
    return html, toc


def cover_html() -> str:
    return f"""\
<section class="cover">
  <div class="cover-band"></div>
  <div class="cover-inner">
    <div class="cover-title">
      <p class="kicker">Greater Perth</p>
      <h1>Civic Area Study<br/>and Engagement Plan</h1>
      <p class="edition">First edition</p>
      <hr class="rule"/>
    </div>
    <div class="cover-visual">
      <img src="figures/fig-2-1-subregions-base.png" alt="The six approved sub-regions of Greater Perth"/>
    </div>
    <div class="cover-foot">
      <hr class="footer-rule"/>
      <p class="meta">Released 22 November 2026 (AWST)<br/>
      Classic Formal · Public sources only</p>
    </div>
  </div>
  <div class="cover-band bottom"></div>
</section>
"""


def toc_html(entries: list[tuple[str, str, bool]]) -> str:
    items = []
    for sid, title, main in entries:
        klass = "main" if main else "front"
        items.append(f'    <li class="{klass}"><a href="#{sid}">{title}</a></li>')
    return (
        '<section class="toc-pages">\n'
        "  <h1>Contents</h1>\n"
        '  <ul class="toc">\n'
        + "\n".join(items)
        + "\n  </ul>\n</section>\n"
    )


FIG_CAPTION = r"<p><strong>Figure\s+[^<]+</strong>(?:(?!</p>).)*</p>"
FIG_IMG = r"(?:<p>)?(<img\b[^>]*>)(?:</p>)?"


def wrap_figures(html: str) -> str:
    """Keep each Figure caption with its own adjacent image (one paragraph only)."""
    img_then_caption = re.compile(FIG_IMG + r"\s*(" + FIG_CAPTION + r")", re.S)
    html = img_then_caption.sub(r'<figure class="study-figure">\1\2</figure>', html)
    caption_then_img = re.compile(r"(" + FIG_CAPTION + r")\s*" + FIG_IMG, re.S)
    html = caption_then_img.sub(r'<figure class="study-figure">\1\2</figure>', html)
    return html


def convert(md_text: str) -> str:
    md = markdown.Markdown(
        extensions=["extra", "sane_lists", "smarty"],
        output_format="html5",
    )
    return md.convert(md_text)


def build() -> None:
    if not SRC.exists():
        sys.exit(f"source not found: {SRC}")
    raw = prepare_markdown(SRC.read_text(encoding="utf-8"))
    body = wrap_figures(classify_tables(convert(raw)))
    body, entries = add_heading_ids(body)
    CSS_OUT.write_text(CSS_TEXT, encoding="utf-8")
    doc = f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
  <meta charset="utf-8"/>
  <title>Greater Perth Civic Area Study and Engagement Plan — First edition</title>
  <link rel="stylesheet" href="{CSS_OUT.name}"/>
</head>
<body>
{cover_html()}
{toc_html(entries)}
<div class="study-body">
{body}
</div>
</body>
</html>
"""
    HTML_OUT.write_text(doc, encoding="utf-8")
    print(f"Wrote {HTML_OUT.relative_to(ROOT.parent)} and {CSS_OUT.relative_to(ROOT.parent)}")
    print("Rendering PDF with WeasyPrint…")
    HTML(filename=str(HTML_OUT), base_url=str(ROOT)).write_pdf(
        str(PDF_OUT),
        stylesheets=[CSS(filename=str(CSS_OUT))],
    )
    size = PDF_OUT.stat().st_size
    print(f"Wrote {PDF_OUT.relative_to(ROOT.parent)} ({size:,} bytes)")


if __name__ == "__main__":
    build()
