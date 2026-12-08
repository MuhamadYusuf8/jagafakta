import os
import re
import zipfile
from xml.sax.saxutils import escape
import markdown

BASE_DIR = r"c:\Users\Public\jagafakta-main\jagafakta-main\ml_experiment"
ROOT_DIR = r"c:\Users\Public\jagafakta-main\jagafakta-main"
PRISM_REF_DOCX = os.path.join(
    ROOT_DIR,
    "Data",
    "PRISM — Comprehensive Technical Architecture & Product Analysis (1).docx",
)

# Read markdown files
with open(os.path.join(BASE_DIR, "LAPORAN_JAGAFAKTA_AI.md"), "r", encoding="utf-8") as f:
    laporan_md = f.read()

with open(os.path.join(BASE_DIR, "SLIDE_PRESENTASI.md"), "r", encoding="utf-8") as f:
    slide_md = f.read()

# ─────────────────────────────────────────────────────────────
# 1. GENERATE STATIC LAPORAN_JAGAFAKTA_AI.html
# ─────────────────────────────────────────────────────────────
laporan_body = markdown.markdown(
    laporan_md,
    extensions=["tables", "fenced_code", "toc", "sane_lists"],
)

laporan_html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Laporan Proyek Akhir — JagaFakta AI</title>
  <style>
    @page {{
      size: A4;
      margin: 20mm 18mm 20mm 18mm;
    }}
    * {{
      box-sizing: border-box;
    }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.7;
      color: #1e293b;
      background-color: #f1f5f9;
      margin: 0;
      padding: 0;
    }}
    .no-print-bar {{
      position: sticky;
      top: 0;
      background: #0f172a;
      color: white;
      padding: 12px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      box-shadow: 0 4px 12px rgba(0,0,0,0.15);
      z-index: 1000;
    }}
    .btn-print {{
      background: #2563eb;
      color: white;
      border: none;
      padding: 9px 20px;
      border-radius: 6px;
      font-weight: 600;
      cursor: pointer;
      font-size: 14px;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      transition: background 0.2s;
    }}
    .btn-print:hover {{
      background: #1d4ed8;
    }}
    .container {{
      max-width: 920px;
      margin: 30px auto;
      background: #ffffff;
      padding: 60px 75px;
      box-shadow: 0 4px 20px rgba(0,0,0,0.06);
      border-radius: 8px;
    }}
    h1 {{
      font-size: 26px;
      color: #0f172a;
      border-bottom: 2px solid #2563eb;
      padding-bottom: 10px;
      margin-top: 40px;
    }}
    h2 {{
      font-size: 20px;
      color: #1e40af;
      border-bottom: 1px solid #e2e8f0;
      padding-bottom: 8px;
      margin-top: 32px;
    }}
    h3 {{
      font-size: 16px;
      color: #334155;
      margin-top: 24px;
    }}
    p, li {{
      font-size: 14.5px;
      color: #334155;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 24px 0;
      font-size: 13px;
    }}
    th, td {{
      border: 1px solid #cbd5e1;
      padding: 10px 14px;
      text-align: left;
    }}
    th {{
      background: #f8fafc;
      color: #1e40af;
      font-weight: 600;
    }}
    tr:nth-child(even) {{
      background: #f8fafc;
    }}
    pre {{
      background: #0f172a;
      color: #f8fafc;
      padding: 16px 20px;
      border-radius: 6px;
      overflow-x: auto;
      font-size: 12.5px;
      font-family: 'Consolas', 'Courier New', monospace;
      line-height: 1.5;
    }}
    code {{
      font-family: 'Consolas', 'Courier New', monospace;
      background: #f1f5f9;
      color: #e11d48;
      padding: 2px 6px;
      border-radius: 4px;
      font-size: 13px;
    }}
    pre code {{
      background: transparent;
      color: inherit;
      padding: 0;
    }}
    blockquote {{
      border-left: 4px solid #2563eb;
      margin: 18px 0;
      padding: 12px 20px;
      background: #eff6ff;
      color: #1e40af;
      border-radius: 0 6px 6px 0;
    }}
    hr {{
      border: 0;
      height: 1px;
      background: #e2e8f0;
      margin: 35px 0;
    }}
    img {{
      max-width: 100%;
      height: auto;
      border-radius: 6px;
      margin: 15px 0;
    }}
    @media print {{
      body {{
        background: white;
      }}
      .no-print-bar {{
        display: none !important;
      }}
      .container {{
        box-shadow: none;
        padding: 0;
        margin: 0;
        max-width: 100%;
      }}
      h1, h2, h3 {{
        page-break-after: avoid;
      }}
      table, pre, blockquote {{
        page-break-inside: avoid;
      }}
    }}
  </style>
</head>
<body>
  <div class="no-print-bar">
    <div>
      <strong style="font-size: 16px;">📄 JagaFakta AI — Laporan Proyek Akhir</strong>
      <span style="opacity: 0.8; font-size: 13px; margin-left: 12px;">Mata Kuliah: Artificial Intelligence | President University</span>
    </div>
    <button class="btn-print" onclick="window.print()">
      🖨️ Cetak / Simpan sebagai PDF (Ctrl + P)
    </button>
  </div>

  <div class="container">
    {laporan_body}
  </div>
</body>
</html>
"""

with open(os.path.join(BASE_DIR, "LAPORAN_JAGAFAKTA_AI.html"), "w", encoding="utf-8") as f:
    f.write(laporan_html)
print("[OK] Re-generated static: LAPORAN_JAGAFAKTA_AI.html")


# ─────────────────────────────────────────────────────────────
# 2. GENERATE STATIC SLIDE_PRESENTASI.html (PRISM EXECUTIVE STYLE)
# ─────────────────────────────────────────────────────────────
sections = [s.strip() for s in re.split(r"\n---+\n", slide_md) if s.strip()]

def derive_badge(sec_text: str, index: int) -> str:
    if index == 0 or "# JagaFakta AI —" in sec_text:
        return "Slide 1 · Cover & Metadata"
    if "## Executive Summary" in sec_text:
        return "Slide 2 · Executive Summary"
    m = re.search(r"^##\s+(.+)$", sec_text, re.MULTILINE)
    if m:
        heading = m.group(1).strip()
        return f"Slide {index + 1} · {heading}"
    return f"Slide {index + 1}"

cards_html = []
nav_options = []
for i, sec in enumerate(sections):
    sec_html = markdown.markdown(sec, extensions=["tables", "fenced_code", "sane_lists"])
    badge_label = derive_badge(sec, i)
    sec_id = f"section-{i+1}"
    nav_options.append(f'<option value="#{sec_id}">{badge_label}</option>')

    card = f"""
    <section class="slide-card" id="{sec_id}">
      <div class="slide-meta-bar">
        <span class="slide-badge">{badge_label}</span>
        <span class="slide-counter">{i + 1} / {len(sections)}</span>
      </div>
      <div class="slide-content">
        {sec_html}
      </div>
    </section>
    """
    cards_html.append(card)

all_cards = "\n".join(cards_html)
all_nav_options = "\n".join(nav_options)

slide_html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>JagaFakta AI — Technical Architecture & Presentation Deck</title>
  <style>
    @page {{
      size: letter portrait;
      margin: 18mm 18mm 18mm 18mm;
    }}
    * {{
      box-sizing: border-box;
    }}
    body {{
      font-family: Calibri, "Segoe UI", -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
      margin: 0;
      background: #eef2f6;
      color: #111827;
      line-height: 1.55;
      font-size: 14.5px;
    }}
    .topbar {{
      position: sticky;
      top: 0;
      background: #ffffff;
      padding: 12px 28px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid #cbd5e1;
      box-shadow: 0 2px 10px rgba(15, 23, 42, 0.06);
      z-index: 1000;
      gap: 16px;
      flex-wrap: wrap;
    }}
    .topbar-title {{
      font-size: 15px;
      font-weight: 700;
      color: #0f172a;
    }}
    .topbar-sub {{
      font-size: 12.5px;
      color: #475569;
      margin-left: 10px;
    }}
    .topbar-actions {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .nav-select {{
      padding: 7px 12px;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      font-family: inherit;
      font-size: 13px;
      color: #1e293b;
      background: #f8fafc;
      max-width: 280px;
    }}
    .nav-btn {{
      background: #0f172a;
      color: #ffffff;
      border: none;
      padding: 8px 16px;
      border-radius: 6px;
      font-weight: 600;
      cursor: pointer;
      font-size: 13px;
      font-family: inherit;
      transition: background 0.15s;
    }}
    .nav-btn:hover {{ background: #1e293b; }}
    .nav-btn.secondary {{
      background: #f1f5f9;
      color: #0f172a;
      border: 1px solid #cbd5e1;
    }}
    .nav-btn.secondary:hover {{ background: #e2e8f0; }}

    .slide-container {{
      max-width: 920px;
      margin: 28px auto 60px auto;
      padding: 0 20px;
    }}
    .slide-card {{
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      padding: 46px 56px;
      margin-bottom: 28px;
      box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05);
    }}
    .slide-meta-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid #e2e8f0;
      padding-bottom: 10px;
      margin-bottom: 22px;
    }}
    .slide-badge {{
      display: inline-block;
      background: #f2f2f2;
      color: #1f2937;
      border: 1px solid #d1d5db;
      font-size: 11px;
      font-weight: 700;
      padding: 3px 10px;
      border-radius: 4px;
      letter-spacing: 0.3px;
      text-transform: uppercase;
    }}
    .slide-counter {{
      font-size: 12px;
      font-weight: 600;
      color: #64748b;
    }}

    /* PRISM Typography & Elements */
    h1 {{
      font-size: 23px;
      font-weight: 700;
      color: #000000;
      margin: 4px 0 14px 0;
      line-height: 1.3;
    }}
    h2 {{
      font-size: 18px;
      font-weight: 700;
      color: #000000;
      margin: 6px 0 12px 0;
      padding-bottom: 4px;
      border-bottom: 1px solid #e5e7eb;
    }}
    h3 {{
      font-size: 15.5px;
      font-weight: 700;
      color: #111827;
      margin: 22px 0 8px 0;
    }}
    h4 {{
      font-size: 14.5px;
      font-weight: 700;
      color: #1f2937;
      margin: 14px 0 6px 0;
    }}
    p {{
      margin: 0 0 10px 0;
      color: #1f2937;
    }}
    ul, ol {{
      margin: 6px 0 14px 0;
      padding-left: 26px;
    }}
    li {{
      margin-bottom: 6px;
      color: #1f2937;
    }}
    strong {{
      color: #000000;
      font-weight: 700;
    }}

    /* PRISM TableGrid Styling (#F2F2F2 Header + Crisp Borders) */
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 14px 0 18px 0;
      font-size: 13px;
    }}
    th, td {{
      border: 1px solid #8c8c8c;
      padding: 7px 10px;
      text-align: left;
      vertical-align: top;
      color: #111827;
    }}
    th {{
      background: #f2f2f2;
      color: #000000;
      font-weight: 700;
    }}

    /* PRISM Code Shading (#F5F5F5 + Consolas) */
    pre {{
      background: #f5f5f5;
      color: #111827;
      padding: 10px 14px;
      border-radius: 3px;
      border-left: 3px solid #9ca3af;
      overflow-x: auto;
      font-size: 12.5px;
      font-family: Consolas, "Courier New", monospace;
      line-height: 1.45;
      margin: 10px 0 14px 0;
    }}
    code {{
      font-family: Consolas, "Courier New", monospace;
      background: #f5f5f5;
      color: #111827;
      padding: 1px 5px;
      border-radius: 3px;
      font-size: 12.5px;
    }}
    pre code {{
      background: transparent;
      padding: 0;
    }}
    blockquote {{
      border-left: 3px solid #a0a0a0;
      margin: 12px 0;
      padding: 6px 16px;
      color: #404040;
      font-style: italic;
    }}

    @media print {{
      body {{
        background: #ffffff !important;
      }}
      .topbar, .slide-meta-bar {{
        display: none !important;
      }}
      .slide-container {{
        margin: 0 !important;
        padding: 0 !important;
        max-width: 100% !important;
      }}
      .slide-card {{
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
        margin-bottom: 24px !important;
        page-break-after: always;
        break-after: page;
      }}
      .slide-card:last-child {{
        page-break-after: auto;
        break-after: auto;
      }}
      h1, h2, h3, h4 {{
        page-break-after: avoid;
      }}
      table, pre {{
        page-break-inside: avoid;
      }}
    }}
  </style>
</head>
<body>
  <div class="topbar">
    <div>
      <span class="topbar-title">JagaFakta AI — Technical Architecture & Presentation Deck</span>
      <span class="topbar-sub">{len(sections)} Slides · PRISM Executive Layout</span>
    </div>
    <div class="topbar-actions">
      <select class="nav-select" onchange="if(this.value) document.querySelector(this.value).scrollIntoView({{behavior:'smooth'}})">
        <option value="">Lompat ke Slide...</option>
        {all_nav_options}
      </select>
      <button class="nav-btn secondary" onclick="window.scrollTo({{top: 0, behavior: 'smooth'}})">⬆️ Atas</button>
      <button class="nav-btn" onclick="window.print()">🖨️ Cetak / Simpan PDF</button>
    </div>
  </div>

  <div class="slide-container">
    {all_cards}
  </div>
</body>
</html>
"""

with open(os.path.join(BASE_DIR, "SLIDE_PRESENTASI.html"), "w", encoding="utf-8") as f:
    f.write(slide_html)
print("[OK] Re-generated static (PRISM style): SLIDE_PRESENTASI.html")


# ─────────────────────────────────────────────────────────────
# 3. GENERATE NATIVE .DOCX MATCHING PRISM EXACT OPENXML SCHEMA
# ─────────────────────────────────────────────────────────────
def build_inline_runs(text: str, extra_bold: bool = False) -> str:
    """Convert markdown inline **bold**, `code`, and *italic* into OpenXML <w:r> elements."""
    pattern = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")
    parts = pattern.split(text)
    runs = []
    for part in parts:
        if not part:
            continue
        rpr = ""
        content = part
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            content = part[2:-2]
            rpr = "<w:rPr><w:b/><w:bCs/></w:rPr>"
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            content = part[1:-1]
            rpr = '<w:rPr><w:rStyle w:val="CodeChar"/></w:rPr>'
            if extra_bold:
                rpr = '<w:rPr><w:rStyle w:val="CodeChar"/><w:b/><w:bCs/></w:rPr>'
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            content = part[1:-1]
            rpr = "<w:rPr><w:i/><w:iCs/></w:rPr>"
            if extra_bold:
                rpr = "<w:rPr><w:i/><w:iCs/><w:b/><w:bCs/></w:rPr>"
        elif extra_bold:
            rpr = "<w:rPr><w:b/><w:bCs/></w:rPr>"

        runs.append(f'<w:r>{rpr}<w:t xml:space="preserve">{escape(content)}</w:t></w:r>')
    return "".join(runs)


def build_paragraph(text: str, style: str = None, num_id: str = None) -> str:
    ppr_parts = []
    if style:
        ppr_parts.append(f'<w:pStyle w:val="{style}"/>')
    if num_id:
        ppr_parts.append(f'<w:numPr><w:ilvl w:val="0"/><w:numId w:val="{num_id}"/></w:numPr>')
    ppr = f"<w:pPr>{''.join(ppr_parts)}</w:pPr>" if ppr_parts else "<w:pPr></w:pPr>"
    runs = build_inline_runs(text)
    return f"<w:p>{ppr}{runs}</w:p>"


def build_code_paragraphs(code_lines: list[str]) -> str:
    xml_out = []
    for line in code_lines:
        xml_out.append(
            f'<w:p><w:pPr><w:pStyle w:val="Code"/></w:pPr>'
            f'<w:r><w:t xml:space="preserve">{escape(line)}</w:t></w:r></w:p>'
        )
    return "".join(xml_out)


def build_table(rows: list[list[str]]) -> str:
    if not rows:
        return ""
    num_cols = max(len(r) for r in rows)
    total_width = 9360  # Letter width (12240) - 2*1440 margins
    # Assign balanced proportional widths
    if num_cols == 2:
        col_widths = [2500, 6860]
    elif num_cols == 3:
        col_widths = [1800, 2200, 5360]
    elif num_cols == 6:
        col_widths = [3160, 1240, 1240, 1240, 1240, 1240]
    else:
        base_w = total_width // num_cols
        col_widths = [base_w] * num_cols
        col_widths[-1] += total_width - sum(col_widths)

    grid_cols = "".join(f'<w:gridCol w:w="{w}"/>' for w in col_widths)
    tbl_xml = [
        '<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="0" w:type="auto"/>'
        '<w:tblLayout w:type="fixed"/><w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" '
        'w:firstColumn="0" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr>'
        f'<w:tblGrid>{grid_cols}</w:tblGrid>'
    ]

    for r_idx, row in enumerate(rows):
        padded = row + [""] * (num_cols - len(row))
        is_header = r_idx == 0
        tr_pr = "<w:trPr><w:tblHeader/></w:trPr>" if is_header else ""
        tbl_xml.append(f"<w:tr>{tr_pr}")
        for c_idx, cell_text in enumerate(padded):
            w = col_widths[c_idx]
            shd = '<w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/>' if is_header else ""
            runs = build_inline_runs(cell_text.strip(), extra_bold=is_header)
            p_xml = f"<w:p><w:pPr></w:pPr>{runs}</w:p>" if cell_text.strip() else "<w:p><w:pPr></w:pPr></w:p>"
            tbl_xml.append(f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shd}</w:tcPr>{p_xml}</w:tc>')
        tbl_xml.append("</w:tr>")

    tbl_xml.append("</w:tbl>")
    return "".join(tbl_xml)


def markdown_to_prism_document_xml(md_text: str) -> str:
    lines = md_text.splitlines()
    body_parts = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Skip horizontal rules cleanly
        if re.match(r"^---+$", stripped):
            i += 1
            continue

        # Blank line
        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # skip closing ```
            body_parts.append(build_code_paragraphs(code_lines))
            continue

        # Headings
        if stripped.startswith("#### "):
            body_parts.append(build_paragraph(stripped[5:].strip(), style="Heading4"))
            i += 1
            continue
        if stripped.startswith("### "):
            body_parts.append(build_paragraph(stripped[4:].strip(), style="Heading3"))
            i += 1
            continue
        if stripped.startswith("## "):
            body_parts.append(build_paragraph(stripped[3:].strip(), style="Heading2"))
            i += 1
            continue
        if stripped.startswith("# "):
            body_parts.append(build_paragraph(stripped[2:].strip(), style="Heading1"))
            i += 1
            continue

        # Markdown Table
        if stripped.startswith("|"):
            table_rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                raw_row = lines[i].strip()
                # Check if alignment separator row e.g. |:---|:---:|
                if re.match(r"^\|[\s:\-\|]+\|$", raw_row):
                    i += 1
                    continue
                # Split by | removing leading/trailing pipe
                cells = [c.strip() for c in raw_row[1:-1].split("|")]
                table_rows.append(cells)
                i += 1
            body_parts.append(build_table(table_rows))
            continue

        # Bulleted List
        if stripped.startswith("- "):
            body_parts.append(build_paragraph(stripped[2:].strip(), style="ListParagraph", num_id="1"))
            i += 1
            continue

        # Numbered List
        m_num = re.match(r"^(\d+)\.\s+(.+)$", stripped)
        if m_num:
            body_parts.append(build_paragraph(m_num.group(2).strip(), style="ListParagraph", num_id="2"))
            i += 1
            continue

        # Regular paragraph
        body_parts.append(build_paragraph(stripped))
        i += 1

    sect_pr = (
        '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
        '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" '
        'w:header="720" w:footer="720" w:gutter="0"/></w:sectPr>'
    )
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f'<w:body>{"".join(body_parts)}{sect_pr}</w:body></w:document>'
    )


docx_out_path = os.path.join(BASE_DIR, "JagaFakta_AI_Slide_Presentation_PRISM_Style.docx")
if os.path.exists(PRISM_REF_DOCX):
    doc_xml_bytes = markdown_to_prism_document_xml(slide_md).encode("utf-8")
    with zipfile.ZipFile(PRISM_REF_DOCX, "r") as zin, zipfile.ZipFile(
        docx_out_path, "w", zipfile.ZIP_DEFLATED
    ) as zout:
        for item in zin.infolist():
            if item.filename == "word/document.xml":
                zout.writestr(item, doc_xml_bytes)
            else:
                zout.writestr(item, zin.read(item.filename))
    print(f"[OK] Generated PRISM-matched DOCX: {docx_out_path}")
else:
    print(f"[WARN] Reference PRISM DOCX not found at {PRISM_REF_DOCX}")


# ─────────────────────────────────────────────────────────────
# 4. UPDATE JAGAFAKTA_AI_SUBMISSION.zip
# ─────────────────────────────────────────────────────────────
zip_path = os.path.join(ROOT_DIR, "JAGAFAKTA_AI_SUBMISSION.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(BASE_DIR):
        for file in files:
            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, ROOT_DIR)
            zipf.write(full_path, rel_path)

print(f"[OK] Updated ZIP: {zip_path} ({round(os.path.getsize(zip_path)/1024/1024, 2)} MB)")
