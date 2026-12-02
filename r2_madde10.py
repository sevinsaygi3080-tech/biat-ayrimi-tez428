# -*- coding: utf-8 -*-
"""Madde 10 (v4-denetim K2-kapanisi): ad-yazim tekbiçimi.
(a) 'İbn Ziyad' -> 'İbn Ziyâd' (tezin uzun-â transliterasyon-sistemi; Akîl/Hânî/Taberî hâkim)
(b) 'Ekteki Herseme' -> 'Ek 1'deki Herseme' (v4 Açik-itemi, tek vurus)
Beyan-disi-disiplin: yalniz Türkçe anlatim/dipnot metni; Arapça alinti ve URL'ler dokunulmaz
(Arapça özgün yazim Latin-'Ziyad' icermez; URL'ler Latin-alan-adidir -> çakisma imkani yok)."""

PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

before_z = s.count("İbn Ziyad")
before_a = s.count("İbn Ziyâd")
# güvenlik: 'İbn Ziyad' alt-dizgesi 'İbn Ziyâd' ile çakismaz (â != a)
assert before_z > 0, "hedef-zamanlar yok?"
s = s.replace("İbn Ziyad", "İbn Ziyâd")
after_a = s.count("İbn Ziyâd")
print("İbn Ziyad -> İbn Ziyâd: %d vurus; İbn Ziyâd toplam %d -> %d" % (before_z, before_a, after_a))

e = s.count("Ekteki Herseme")
assert e == 1, "Ekteki Herseme beklenen 1, bulunan %d" % e
s = s.replace("Ekteki Herseme", "Ek 1'deki Herseme")
print("Ekteki Herseme -> Ek 1'deki Herseme: 1 vurus")

open(PATH, "w", encoding="utf-8").write(s)
print("yazildi:", PATH)

# kalan karisiklik yok mu?
t = open(PATH, encoding="utf-8").read()
print("kalan 'İbn Ziyad' (â'siz):", t.count("İbn Ziyad"))
print("kalan 'Ekteki':", t.count("Ekteki"))
