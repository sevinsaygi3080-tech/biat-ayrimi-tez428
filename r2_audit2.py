# -*- coding: utf-8 -*-
"""Kayit 39: (A) butunlesik-integrite-auditi (Madde 10-16 sonrasi);
(B) dipnot-konsolidasyonu on-envanteri (SADECE saptama; duzenleme YOK)."""
import re, unicodedata
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()
lines = s.split("\n")

print("== A. İNTEGRİTE-AUDİTİ ==")

# 1) Dipnot-bütünlüğü
defs = {}
for i, ln in enumerate(lines, 1):
    m = re.match(r"\[\^(\d+)\]\s*:", ln)
    if m:
        defs.setdefault(int(m.group(1)), []).append(i)
refs = {}
for i, ln in enumerate(lines, 1):
    for m in re.finditer(r"\[\^(\d+)\](?!:)", ln):
        refs.setdefault(int(m.group(1)), []).append(i)
dupdef = [k for k, v in defs.items() if len(v) > 1]
orphan_ref = sorted(k for k in refs if k not in defs)
orphan_def = sorted(k for k in defs if k not in refs)
print("1) dipnot-def: %d benzersiz | ref: %d benzersiz | çoklu-def: %s | ref'siz-def: %s | def'siz-ref: %s"
      % (len(defs), len(refs), dupdef[:10] or "YOK", orphan_def[:10] or "YOK", orphan_ref[:10] or "YOK"))

# 2) Dil-disiplini
d = s.count("doğrulanmıştır") + s.count("doğrulanmıştir") + s.count("Doğrulanmıştır")
k = s.count("kesinleşmemiştir")
ty = s.count("t.y.")
print("2) 'doğrulanmıştır': %d | 'kesinleşmemiştir': %d | 't.y.': %d" % (d, k, ty))
for i, ln in enumerate(lines, 1):
    if "doğrulanmıştır" in ln.lower():
        print("   D-satırı:", i, ln[:100])

# 3) Tarih-disiplini (gün.ay.yıl kalıbı + 'Ekim/Kasım 2026')
dates = re.findall(r"\b\d{2}\.\d{2}\.\d{4}\b", s)
from collections import Counter
print("3) noktalı-tarihler:", dict(Counter(dates)))
tr_dates = re.findall(r"\d{1,2}(?:–\d{1,2})?\s+(?:Ekim|Kasım|Mayıs)\s+2026", s)
print("   yazı-tarihleri 2026:", dict(Counter(tr_dates)))

# 4) Benim-düzenlediğim satırlarda parantez/köşe-dengesi + markdown-link riski
marker_words = ["beyanı", "okunmuştur", "okunmuştur:", "Beyanı"]
sus = []
for i, ln in enumerate(lines, 1):
    if any(w in ln for w in ["okunmuştur", "beyanları iki farklı", "ikinci-el kütük", "perakende kayıtlarında çelişkili"]):
        if ln.count("(") != ln.count(")") or ln.count("[") != ln.count("]"):
            sus.append((i, "dengesiz", ln[:80]))
        if re.search(r"\]\s*\(", ln):
            sus.append((i, "link-riski", ln[:80]))
print("4) dengesiz/link-riski satırlar:", sus[:10] or "YOK")

# 5) UYGULAMA NOTU + diff-teyidi
m = re.search(r"UYGULAMA NOTU[^→]*?Madde ([^.]*?) önerilerinin", s)
print("5) NOT-madde-listesi:", m.group(1) if m else "BULUNAMADI")

print()
print("== B. DİPNOT-KONSOLİDASYONU ÖN-ENVANTERİ (saptama-yalnız) ==")

def norm(t):
    t = unicodedata.normalize("NFKD", t)
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    t = re.sub(r"\[\^\d+\]", "", t)
    t = re.sub(r"\s+", " ", t).strip().lower()
    return t

long_defs = []
for n, (idxs) in defs.items():
    for i in idxs:
        body = lines[i-1]
        body = re.sub(r"^\[\^\d+\]\s*:\s*", "", body)
        if len(body) >= 60:
            long_defs.append((n, i, norm(body), body))
# birebir-yinelenenler (ilk-140-norm üzerinden; sayfa-atfı farkları için ilk-140)
groups = {}
for n, i, nb, raw in long_defs:
    groups.setdefault(nb[:140], []).append((n, i, raw))
cl = sorted([v for v in groups.values() if len(v) > 1], key=len, reverse=True)
print(">=60-karakterli uzun-def: %d | birebir(ilk-140)-yinelenen-küme: %d" % (len(long_defs), len(cl)))
for g in cl[:14]:
    print("  küme ×%d → dipnotlar %s" % (len(g), [x[0] for x in g]))
    print("    öncü:", g[0][2][:110])
# kaynak-klasterleri (aynı-eser-adı geçen uzun-defler)
for src in ["Tarih-i Taberî", "Kitâbü’t-Tabakâti’l-Kebîr", "et-Tabakâtü’l-kübrâ", "eş-Şehîd Müslim", "Kısas-ı Enbiyâ"]:
    hits = [(n, i) for n, i, nb, raw in long_defs if src in raw]
    print("kaynak-klasteri '%s': %d uzun-def → %s" % (src, len(hits), [h[0] for h in hits][:24]))
