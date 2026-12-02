# -*- coding: utf-8 -*-
"""Madde 9 revizyon (kayit 31): Brill sayfa-atfi 348–349 -> 248–249.
Gerekce: Kerbela-61 sayfa-kafasi (vol7_leaf277 'سنة 61') yil-sirasi yoluyla
Muslim-penceresini 2xx scale'e sabitler. Yalniz sat 263, 1068, 1180."""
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

fix(262, [
    (r"ss\. 348–349(.)dadır \(s\. 348(.)in sayfa kafasında",
     r"ss. 248–249\1dadır (s. 248\2in sayfa kafasında"),
    (r"347–348'den 348–349'a düzeltilmiştir — kayıt 30\)",
     r"347–348'den 248–249'a düzeltilmiştir; sayfa ölçeği, aynı ciltte Kerbela yılı (61) sayfa kafasının çapraz denetimiyle sabitlenmiştir — kayıtlar 30–31)"),
])
fix(1067, [
    (r"Secunda Series I 348–349(.)dur", r"Secunda Series I 248–249\1dur"),
])
fix(1179, [
    (r"ss\. 348–349 olarak saptanmış ve s\. 348–349 görüntüleri",
     r"ss. 248–249 olarak saptanmış ve s. 248–249 görüntüleri"),
])

open(PATH, "w", encoding="utf-8").write("\n".join(lines))
print("yazildi.")
