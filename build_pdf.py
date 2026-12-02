# -*- coding: utf-8 -*-
"""Tez 428 markdown -> PDF (reportlab + DejaVuSans, Arapca reshaping)."""
import re, sys, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, KeepTogether, Table, TableStyle)
from reportlab.lib import colors
import arabic_reshaper
from bidi.algorithm import get_display

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
pdfmetrics.registerFont(TTFont("DejaVu", f"{FONT_DIR}/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", f"{FONT_DIR}/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DejaVu", normal="DejaVu", bold="DejaVu-Bold",
                              italic="DejaVu", boldItalic="DejaVu-Bold")

TITLE = "Tez 428 — Kur’an kıssaları, grup dinamikleri ve Kûfe olayları"
AR = re.compile(r'[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]+')

# fontta olmayan ozel glifler -> esdeger
GLYPH_FIX = {"\ufdf2": "\u0627\u0644\u0644\u0647", "\ufdfa": "(s.a.v.)", "\ufd3e": "(", "\ufd3f": ")"}
def fixglyphs(t):
    for k, v in GLYPH_FIX.items(): t = t.replace(k, v)
    return t

_RS = arabic_reshaper.ArabicReshaper(configuration={"support_ligatures": False})
def resh(txt):
    if hasattr(txt, "group"): txt = txt.group(0)
    txt = fixglyphs(txt)
    try: return get_display(_RS.reshape(txt))
    except Exception: return txt

def rtl_cell(t):
    """Hucre agirlikli Arapca ise True: Arapca karakter sayisi latin harflerden fazlaysa."""
    ar = sum(1 for c in t if '\u0600' <= c <= '\u06FF' or '\uFB50' <= c <= '\uFDFF' or '\uFE70' <= c <= '\uFEFF')
    la = sum(1 for c in t if ('a' <= c.lower() <= 'z'))
    return ar > 0 and ar > la

def bidi_line(t):
    t = fixglyphs(t)
    try: return get_display(_RS.reshape(t))
    except Exception: return t

def plain_cell(c, avail_pt=300, fs=8.2):
    """Arapca hucre: icerik sigiyorsa tek satir; sigmiyorsa MANTIKSAL satirlara bol,
    her satiri ayri bidi et ve <br/> ile birlestir -> sarma sirasi bozulmaz."""
    c = c.replace("`", "").replace("**", "")
    maxch = max(8, int(avail_pt / (fs * 0.50)))
    if len(c) <= maxch:
        return esc(bidi_line(c))
    lines, cur = [], ""
    for wd in c.split():
        if len(cur) + len(wd) + 1 <= maxch:
            cur = (cur + " " + wd).strip()
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return "<br/>".join(esc(bidi_line(x)) for x in lines)

def cellpar(c, base, avail_pt=300):
    if rtl_cell(c):
        st = ParagraphStyle("tcr_%d" % id(base), parent=base, alignment=TA_RIGHT)
        return Paragraph(plain_cell(c, avail_pt, base.fontSize), st)
    return Paragraph(fmt(c), base)

def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

PH = re.compile("\x00(\\d+)\x00")

def fmt(t):
    """markdown-inline -> reportlab markup. Yer tutucu yontemi: etiketler dengeli kalir."""
    store = []
    def stash(s):
        store.append(s); return "\x00%d\x00" % (len(store)-1)
    # 1) satir ici kod (arapca da olabilir)
    t = fixglyphs(t)
    def code(m):
        inner = m.group(1)
        if AR.search(inner):
            # Arapca + Latin karisik span: tek blok olarak bidi (sira bozulmasin)
            return stash('<font name="DejaVu" size="8.2" color="#333333">%s</font>'
                         % esc(bidi_line(inner.replace("**", ""))))
        inner = AR.sub(lambda x: resh(x.group(0)), inner)
        # kod blogu icindeki **kalin** isaretlerini gercek kalina cevir
        segs = re.split(r'(\*\*.+?\*\*)', inner, flags=re.S)
        out = []
        for sg in segs:
            if sg.startswith("**") and sg.endswith("**") and len(sg) > 4:
                out.append('<b>%s</b>' % esc(sg[2:-2]))
            elif sg:
                out.append(esc(sg))
        return stash('<font name="DejaVu" size="8.2" color="#333333">%s</font>' % "".join(out))
    t = re.sub(r'`([^`]*)`', code, t)
    # 2) arapca
    t = AR.sub(lambda m: stash('<font name="DejaVu">%s</font>' % esc(resh(m.group(0)))), t)
    # 3) kacis
    t = esc(t)
    # 4) kalin / italik / dipnot
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t, flags=re.S)
    t = re.sub(r'(?<![\w*])\*(?![\s*])(.+?)(?<![\s*])\*(?![\w*])', r'<i>\1</i>', t, flags=re.S)
    t = re.sub(r'\[\^(\d+)\](?!:)', r'<super><font size="5.6">\1</font></super>', t)
    t = t.replace("\\[", "[").replace("\\]", "]").replace("\\:", ":")
    # 5) geri yukle
    def back(m):
        return store[int(m.group(1))]
    for _ in range(3):
        t2 = PH.sub(back, t)
        if t2 == t: break
        t = t2
    return t


def ar_heavy(t):
    """Paragraf agirlikli Arapca mi? (Latin harflerin 2 katindan fazla Arapca)"""
    t0 = t.replace("`", "").replace("*", "")
    ar = len(AR.findall(t0)); la = len(re.findall(r'[A-Za-zÇĞİÖŞÜçğıöşü]', t0))
    return ar > 12 and la * 2 < ar

def arabic_para(t, width_pt, fs=9.2):
    """Uzun Arapca paragraf: mantiksal satirlara bol -> her satir bidi -> <br/>.
    Boylece ReportLab'in LTR sarma sirasi metni karistirmaz."""
    t = t.replace("`", "").replace("**", "").strip()
    maxch = max(20, int(width_pt / (fs * 0.52)))
    lines, cur = [], ""
    for wd in t.split():
        if len(cur) + len(wd) + 1 <= maxch:
            cur = (cur + " " + wd).strip()
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return "<br/>".join(esc(bidi_line(x)) for x in lines)

ss = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=ss["Normal"], fontName="DejaVu", fontSize=9.6,
                      leading=14.4, alignment=TA_JUSTIFY, spaceAfter=5.5)
H1 = ParagraphStyle("h1", parent=BODY, fontName="DejaVu-Bold", fontSize=16, leading=21,
                    alignment=TA_CENTER, spaceBefore=0, spaceAfter=14)
H2 = ParagraphStyle("h2", parent=BODY, fontName="DejaVu-Bold", fontSize=12.2, leading=16.5,
                    spaceBefore=11, spaceAfter=6)
H3 = ParagraphStyle("h3", parent=BODY, fontName="DejaVu-Bold", fontSize=10.5, leading=15,
                    spaceBefore=9, spaceAfter=4.5)
QUOTE = ParagraphStyle("q", parent=BODY, leftIndent=15, rightIndent=8, fontSize=9.2,
                       leading=14, textColor=colors.HexColor("#222222"), spaceBefore=3, spaceAfter=6)
FN = ParagraphStyle("fn", parent=BODY, fontSize=7.6, leading=10.8, alignment=TA_LEFT,
                    spaceAfter=3.2, leftIndent=13, firstLineIndent=-13)
BULL = ParagraphStyle("bul", parent=BODY, leftIndent=16, bulletIndent=5, spaceAfter=3)

def header_footer(canv, doc):
    canv.saveState()
    canv.setFont("DejaVu", 7.4)
    canv.setFillColor(colors.HexColor("#666666"))
    canv.drawString(2.0*cm, A4[1]-1.25*cm, TITLE)
    canv.drawRightString(A4[0]-2.0*cm, A4[1]-1.25*cm, str(doc.page))
    canv.setStrokeColor(colors.HexColor("#CCCCCC")); canv.setLineWidth(0.4)
    canv.line(2.0*cm, A4[1]-1.42*cm, A4[0]-2.0*cm, A4[1]-1.42*cm)
    canv.restoreState()

def build(md_path, pdf_path, title=TITLE):
    raw = open(md_path, encoding="utf-8").read()
    lines = raw.split("\n")
    story = []
    i = 0
    # YAML/ilk baslik
    if lines and lines[0].startswith("# "):
        story.append(Paragraph(fmt(lines[0][2:].strip()), H1)); i = 1
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1; continue
        # tablo
        if ln.strip().startswith("|") and i+1 < len(lines) and re.match(r'^\s*\|[\s:|-]+\|\s*$', lines[i+1]):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                if not re.match(r'^\s*\|[\s:|-]+\|\s*$', lines[i]):
                    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                    rows.append(cells)
                i += 1
            ncol = max(len(r) for r in rows)
            rows = [r + [""]*(ncol-len(r)) for r in rows]
            TC = ParagraphStyle("tc", parent=BODY, fontSize=8.2, leading=11.4, spaceAfter=0)
            w = A4[0] - 4.0*cm
            has_ar = any(AR.search(c) for r in rows for c in r)
            if has_ar and ncol >= 2:
                # dogal genislik tahmini (pt): karakter * 0.5 * punto + dolgu
                est = []
                for j in range(ncol):
                    L = max(len(r[j].replace("`", "").replace("**", "")) for r in (rows[1:] or rows))
                    est.append(max(26.0, min(L * 8.2 * 0.50 + 12, w * 0.72)))
                need = sum(est)
                if need <= w:
                    cw = [e for e in est]
                    cw[-1] += (w - need)          # artan alan son sutuna
                else:
                    cw = [max(w * 0.09, w * e / need) for e in est]
                    k = w / sum(cw)
                    cw = [x * k for x in cw]
            elif ncol == 3:
                cw = [w * 0.15, w * 0.55, w * 0.30]
            elif ncol == 2:
                cw = [w * 0.25, w * 0.75]
            elif ncol == 4:
                cw = [w * 0.20, w * 0.36, w * 0.30, w * 0.14]
            else:
                cw = [w / ncol] * ncol
            TC = ParagraphStyle("tc", parent=BODY, fontSize=8.2, leading=11.4, spaceAfter=0)
            data = [[cellpar(c, TC, cw[j]-8) for j, c in enumerate(r)] for r in rows]
            tbl = Table(data, hAlign="LEFT", repeatRows=1, colWidths=cw)
            tbl.setStyle(TableStyle([
                ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#BBBBBB")),
                ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#EFEFEF")),
                ("VALIGN", (0,0), (-1,-1), "TOP"),
                ("LEFTPADDING", (0,0), (-1,-1), 4), ("RIGHTPADDING", (0,0), (-1,-1), 4),
                ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3),
            ]))
            story += [tbl, Spacer(1, 7)]
            continue
        m = re.match(r'^(#{1,6})\s+(.*)$', ln)
        if m:
            lvl = len(m.group(1)); txt = m.group(2).replace("**", "").strip()
            story.append(Paragraph(fmt(txt), H2 if lvl <= 2 else H3))
            i += 1; continue
        if ln.strip().startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            # blok icinde her satir ayri alinti: satir sonlari korunur
            for qline in (buf if len(buf) > 1 else [" ".join(buf)]):
                if not qline.strip():
                    continue
                if ar_heavy(qline):
                    story.append(Paragraph(arabic_para(qline, A4[0]-4.0*cm-23, 9.2),
                                           ParagraphStyle("arbq", parent=QUOTE, alignment=TA_RIGHT)))
                else:
                    story.append(Paragraph(fmt(qline), QUOTE))
            continue
        if re.match(r'^\s*[-*]\s+', ln):
            m2 = re.match(r'^\s*[-*]\s+(.*)$', ln)
            story.append(Paragraph(fmt(m2.group(1)), BULL, bulletText="•")); i += 1; continue
        if re.match(r'^\s*\d+\.\s+', ln):
            m2 = re.match(r'^\s*(\d+)\.\s+(.*)$', ln)
            story.append(Paragraph(fmt(m2.group(2)), BULL, bulletText=m2.group(1)+".")); i += 1; continue
        if ln.strip() == "---":
            story.append(Spacer(1, 6)); i += 1; continue
        # dipnot tanimi
        mfn = re.match(r'^\[\^(\d+)\]:\s*(.*)$', ln)
        if mfn:
            body = mfn.group(2)
            j = i+1
            while j < len(lines) and lines[j].startswith("    ") and not re.match(r'^\[\^\d+\]:', lines[j]):
                body += " " + lines[j].strip(); j += 1
            story.append(Paragraph(f'<super><font size="5.6">{mfn.group(1)}</font></super> ' + fmt(body), FN))
            i = j; continue
        # normal paragraf (ardisik satirlari birlestir)
        buf = [ln.strip()]
        j = i+1
        while j < len(lines) and lines[j].strip() and not re.match(r'^(#{1,6}\s|>|\s*[-*]\s|\s*\d+\.\s|\||\[\^\d+\]:|---)', lines[j]):
            buf.append(lines[j].strip()); j += 1
        para = " ".join(buf)
        if ar_heavy(para):
            story.append(Paragraph(arabic_para(para, A4[0]-4.0*cm, 9.6),
                                   ParagraphStyle("arb", parent=BODY, alignment=TA_RIGHT)))
        else:
            story.append(Paragraph(fmt(para), BODY))
        i = j
    doc = BaseDocTemplate(pdf_path, pagesize=A4, title=title, author="Araştırma notu",
                          leftMargin=2.0*cm, rightMargin=2.0*cm, topMargin=1.95*cm, bottomMargin=1.8*cm)
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="n")
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=header_footer)])
    doc.build(story)
    import pypdf
    return len(pypdf.PdfReader(pdf_path).pages)

if __name__ == "__main__":
    md, pdf = sys.argv[1], sys.argv[2]
    n = build(md, pdf)
    print(f"{pdf}: {n} sayfa, {os.path.getsize(pdf)} B")
