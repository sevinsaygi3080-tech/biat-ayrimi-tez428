# -*- coding: utf-8 -*-
"""Madde 11 (v4-denetim M8-kalintisi): Giriş'teki 'bütün ihanet yorumlari' kalibinin
7. bölüme göndermeyle sinirlanmasi. Tek vurus; beyan-dili korunur."""
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

OLD = "sonraki literatürdeki bütün ihanet yorumlarının tek başına dayanağı değildir."
NEW = ("sonraki literatürdeki ihanet yorumlarının tek başına dayanağı değildir; "
       "literatür karşılaştırması bu çalışmada 7. bölümde seçilmiş pasajlarla sınırlıdır.")
n = s.count(OLD)
assert n == 1, "vurus beklenen 1, bulunan %d" % n
s = s.replace(OLD, NEW)
open(PATH, "w", encoding="utf-8").write(s)
print("Madde 11: 1 vurus OK; kalan 'bütün ihanet':", s.count("bütün ihanet"))
