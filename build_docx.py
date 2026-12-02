# -*- coding: utf-8 -*-
"""Tez markdown -> DOCX (python-docx)."""
import re, sys, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TITLE = "Tez 428 — Kur’an kıssaları, grup dinamikleri ve Kûfe olayları"
AR = re.compile(r'[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]+')

def set_rtl(run):
    rPr = run._element.get_or_add_rPr()
    rtl = OxmlElement('w:rtl'); rtl.set(qn('w:val'), '1'); rPr.append(rtl)

def add_runs(par, text, bold=False, italic=False, size=None, mono=False):
    """**kalin**, *italik*, `kod`, [^n] ve arapca parcalarini isler."""
    # tokenize
    parts = re.split(r'(\*\*.+?\*\*|(?<!\w)\*(?!\s).+?(?<!\s)\*(?!\w)|`[^`]*`|\[\^\d+\])', text)
    for seg in parts:
        if not seg: continue
        if seg.startswith("**") and seg.endswith("**") and len(seg) > 4:
            add_runs(par, seg[2:-2], True, italic, size, mono); continue
        if seg.startswith("*") and seg.endswith("*") and len(seg) > 2:
            add_runs(par, seg[1:-1], bold, True, size, mono); continue
        if seg.startswith("`") and seg.endswith("`"):
            add_runs(par, seg[1:-1], bold, italic, (size or 9), True); continue
        m = re.match(r'\[\^(\d+)\]$', seg)
        if m:
            r = par.add_run(m.group(1)); r.font.superscript = True; r.font.size = Pt(6.5); continue
        # arapca bolme
        last = 0
        for mm in AR.finditer(seg):
            if mm.start() > last:
                r = par.add_run(seg[last:mm.start()]); r.bold = bold; r.italic = italic
                if size: r.font.size = Pt(size)
                if mono: r.font.name = "Consolas"
            r = par.add_run(mm.group(0)); r.bold = bold
            r.font.name = "Arial"
            r._element.get_or_add_rPr().rFonts.set(qn('w:cs'), 'Arial')
            if size: r.font.size = Pt(size)
            set_rtl(r)
            last = mm.end()
        if last < len(seg):
            r = par.add_run(seg[last:]); r.bold = bold; r.italic = italic
            if size: r.font.size = Pt(size)
            if mono: r.font.name = "Consolas"

def cleanup_runs(doc):
    """Kalan markdown artigi (** ve `) run'lardan temizlenir."""
    def fix(par):
        for r in par.runs:
            if "**" in r.text or "`" in r.text:
                r.text = r.text.replace("**", "").replace("`", "")
    for par in doc.paragraphs: fix(par)
    for tb in doc.tables:
        for row in tb.rows:
            for c in row.cells:
                for par in c.paragraphs: fix(par)

def build(md_path, docx_path):
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
    st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.15
    for s in doc.sections:
        s.top_margin = Cm(2.0); s.bottom_margin = Cm(1.9)
        s.left_margin = Cm(2.1); s.right_margin = Cm(2.1)
    # ustbilgi
    hdr = doc.sections[0].header.paragraphs[0]
    hdr.text = TITLE; hdr.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for r in hdr.runs: r.font.size = Pt(7.5); r.font.color.rgb = RGBColor(0x66,0x66,0x66)
    # sayfa numarasi
    ftr = doc.sections[0].footer.paragraphs[0]; ftr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = ftr.add_run(); fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE')
    r._element.append(fld)

    lines = open(md_path, encoding="utf-8").read().split("\n")
    i = 0
    if lines and lines[0].startswith("# "):
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(lines[0][2:].strip()); r.bold = True; r.font.size = Pt(16)
        i = 1
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip(): i += 1; continue
        # tablo
        if ln.strip().startswith("|") and i+1 < len(lines) and re.match(r'^\s*\|[\s:|-]+\|\s*$', lines[i+1]):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                if not re.match(r'^\s*\|[\s:|-]+\|\s*$', lines[i]):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            ncol = max(len(r_) for r_ in rows)
            t = doc.add_table(rows=0, cols=ncol); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for ri, row in enumerate(rows):
                cells = t.add_row().cells
                for ci in range(ncol):
                    txt = row[ci] if ci < len(row) else ""
                    par = cells[ci].paragraphs[0]
                    add_runs(par, txt, bold=(ri == 0), size=8.5)
            doc.add_paragraph()
            continue
        m = re.match(r'^(#{1,6})\s+(.*)$', ln)
        if m:
            lvl = len(m.group(1)); txt = m.group(2).replace("**","").strip()
            p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(12 if lvl<=2 else 9)
            r = p.add_run(txt); r.bold = True; r.font.size = Pt(13 if lvl<=2 else 11)
            i += 1; continue
        if ln.strip().startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            for qline in (buf if len(buf) > 1 else [" ".join(buf)]):
                if not qline.strip():
                    continue
                p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.8)
                add_runs(p, qline, italic=False, size=9.5)
            continue
        if re.match(r'^\s*[-*]\s+', ln):
            p = doc.add_paragraph(style="List Bullet")
            add_runs(p, re.match(r'^\s*[-*]\s+(.*)$', ln).group(1)); i += 1; continue
        if re.match(r'^\s*\d+\.\s+', ln):
            p = doc.add_paragraph(style="List Number")
            add_runs(p, re.match(r'^\s*\d+\.\s+(.*)$', ln).group(1)); i += 1; continue
        if ln.strip() == "---":
            doc.add_paragraph(); i += 1; continue
        mfn = re.match(r'^\[\^(\d+)\]:\s*(.*)$', ln)
        if mfn:
            body = mfn.group(2); j = i+1
            while j < len(lines) and lines[j].startswith("    ") and not re.match(r'^\[\^\d+\]:', lines[j]):
                body += " " + lines[j].strip(); j += 1
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.5)
            p.paragraph_format.first_line_indent = Cm(-0.5)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run(mfn.group(1) + " "); r.font.superscript = True; r.font.size = Pt(6.5)
            add_runs(p, body, size=8)
            i = j; continue
        buf = [ln.strip()]; j = i+1
        while j < len(lines) and lines[j].strip() and not re.match(r'^(#{1,6}\s|>|\s*[-*]\s|\s*\d+\.\s|\||\[\^\d+\]:|---)', lines[j]):
            buf.append(lines[j].strip()); j += 1
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        add_runs(p, " ".join(buf))
        i = j
    cleanup_runs(doc)
    doc.save(docx_path)
    return os.path.getsize(docx_path)

if __name__ == "__main__":
    n = build(sys.argv[1], sys.argv[2])
    print(f"{sys.argv[2]}: {n} B")
