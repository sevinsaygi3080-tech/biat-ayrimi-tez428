# -*- coding: utf-8 -*-
"""Tez419: ozgun (uploads) vs calisma-kopya (uygulanmis) fark-haritasi.
Satir-duzeyi unified diff + her degisen satir icin kelime-duzeyi ekleme/silme listesi."""
import difflib
import re

ORIG = "/home/user/uploads/Biat Ayrımı İşlenmiş Tez 419.md"
NEW = "/home/user/Tez419_R2_uygulanmis_taslak.md"

a = open(ORIG, encoding="utf-8").read().split("\n")
b = open(NEW, encoding="utf-8").read().split("\n")

print("ozgun satir:", len(a), "| kopya satir:", len(b))

sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
ops = sm.get_opcodes()
hunks = [o for o in ops if o[0] != "equal"]
print("fark-bloğu sayisi:", len(hunks))

def wdiff(sa, sb):
    """kelime-duzeyi: silinen + eklenen parcalari listele"""
    wa, wb = sa.split(), sb.split()
    smw = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    dele, ins = [], []
    for tag, i1, i2, j1, j2 in smw.get_opcodes():
        if tag == "delete":
            dele.append(" ".join(wa[i1:i2]))
        elif tag == "insert":
            ins.append(" ".join(wb[j1:j2]))
        elif tag == "replace":
            dele.append(" ".join(wa[i1:i2]))
            ins.append(" ".join(wb[j1:j2]))
    return dele, ins

out = []
out.append("# Tez 419 — ÖZGÜN ↔ ÇALIŞMA-KOPYA FARK-HARİTASI (DIFF)\n")
out.append("**Tarih:** 10.11.2026 · **Yöntem:** satır-düzeyi SequenceMatcher + her değişen satırda kelime-düzeyi fark")
out.append("**Özgün:** uploads/\"Biat Ayrımı İşlenmiş Tez 419.md\" (%d satır) · **Kopya:** Tez419_R2_uygulanmis_taslak.md (%d satır)" % (len(a), len(b)))
out.append("**Amaç:** yazar, madde-uygulamalarını birebir buradan görebilir; Madde 1–7 + 9'un dışında beklenti-dışı fark **SIFIR** olmalıdır.\n")

summary = []
out.append("## FARK-BLOKLARI (satır-alamı)\n")
out.append("| # | işlem | özgün-satır | kopya-satır | içerik-özeti |")
out.append("|---|---|---|---|---|")
for n, (tag, i1, i2, j1, j2) in enumerate(hunks, 1):
    sa = " ".join(a[i1:i2])
    sb = " ".join(b[j1:j2])
    # ozet: ilk 60 anlamlı karakter
    oz = re.sub(r"\s+", " ", (sb or sa))[:70]
    ar = "sat. %d" % (i1 + 1) if i1 + 1 == i2 else ("sat. %d–%d" % (i1 + 1, i2)) if i2 > i1 else "—"
    br = "sat. %d" % (j1 + 1) if j1 + 1 == j2 else ("sat. %d–%d" % (j1 + 1, j2)) if j2 > j1 else "—"
    out.append("| %d | %s | %s | %s | %s… |" % (n, tag, ar, br, oz))
out.append("")

out.append("## KELİME-DÜZEYİ DETAY\n")
for n, (tag, i1, i2, j1, j2) in enumerate(hunks, 1):
    out.append("### Blok %d — %s — özgün %s ↔ kopya %s" % (n, tag,
             "sat. %d" % (i1 + 1) if i1 + 1 == i2 else ("sat. %d–%d" % (i1 + 1, i2)) if i2 > i1 else "—",
             "sat. %d" % (j1 + 1) if j1 + 1 == j2 else ("sat. %d–%d" % (j1 + 1, j2)) if j2 > j1 else "—"))
    if tag == "insert":
        txt = re.sub(r"\s+", " ", " ".join(b[j1:j2]))
        out.append("**+ EKLENEN:** %s" % (txt[:1200] + (" …[uzun]" if len(txt) > 1200 else "")))
        out.append("")
        continue
    if tag == "delete":
        txt = re.sub(r"\s+", " ", " ".join(a[i1:i2]))
        out.append("**− SİLİNEN:** %s" % (txt[:1200] + (" …[uzun]" if len(txt) > 1200 else "")))
        out.append("")
        continue
    for k in range(max(i2 - i1, j2 - j1)):
        sa = a[i1 + k] if i1 + k < i2 else ""
        sb = b[j1 + k] if j1 + k < j2 else ""
        dele, ins = wdiff(sa, sb)
        if not dele and not ins:
            continue
        out.append("**sat. %d:**" % (i1 + k + 1 if i1 + k < i2 else j1 + k + 1))
        if dele:
            out.append("- silinen: " + "; ".join("«%s»" % d[:220] for d in dele[:12]))
        if ins:
            out.append("- eklenen: " + "; ".join("«%s»" % d[:220] for d in ins[:12]))
        out.append("")

open("/home/user/Tez419_R2_diff.md", "w", encoding="utf-8").write("\n".join(out))
print("yazildi: Tez419_R2_diff.md")
for n, (tag, i1, i2, j1, j2) in enumerate(hunks, 1):
    print(n, tag, (i1 + 1, i2), (j1 + 1, j2))
