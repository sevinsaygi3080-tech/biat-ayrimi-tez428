# -*- coding: utf-8 -*-
"""Madde 9: tez calisma-kopyasinda [C]/[G] Brill sayfa-atfi 347–348 -> 348–349.
Yalniz sat 263, 1068, 1180; [B] dipnotlari (Dâru't-Türâs pag.) ve 1272 (eshia 40077 c.V pag.) DOKUNULMAZ."""
import re

PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
lines = open(PATH, encoding="utf-8").read().split("\n")

def fix(idx, subs):
    ln = lines[idx]
    for pat, rep in subs:
        new, n = re.subn(pat, rep, ln)
        assert n == 1, "VURUŞ!=1 sat %d pattern %r (n=%d)" % (idx + 1, pat, n)
        ln = new
    lines[idx] = ln
    print("sat %d OK" % (idx + 1))

# sat 263 (0-based 262): iki degisiklik
fix(262, [
    (r"ss\. 347–348(.)indedir \(s\. 347(.)nin sayfa kafasında",
     r"ss. 348–349\1dadır (s. 348\2in sayfa kafasında"),
    (r"görüntüden okunmuştur\); (\[C\])(.)nin numaralandırması",
     r"görüntüden okunmuştur; bu sayfa-karşılığı aynı günün IIIF görüntü-zincir denetimiyle 347–348'den 348–349'a düzeltilmiştir — kayıt 30); \1\2nin numaralandırması"),
])
# sat 1068 (0-based 1067)
fix(1067, [
    (r"Secunda Series I 347–348(.)tür", r"Secunda Series I 348–349\1dur"),
])
# sat 1180 (0-based 1179)
fix(1179, [
    (r"ss\. 347–348 olarak saptanmış ve s\. 347–348 görüntüleri",
     r"ss. 348–349 olarak saptanmış ve s. 348–349 görüntüleri"),
])

open(PATH, "w", encoding="utf-8").write("\n".join(lines))
print("yazildi.")
