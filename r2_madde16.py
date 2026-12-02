# -*- coding: utf-8 -*-
"""Madde 16 (kayit 38): eshia per-kitap /1-probeleri — 2 VAR kunye (Ibn Side TAM:
Hindawi, Dar al-Kutub al-Ilmiyye 1421H/2000; Saduk KISMI: tahkik Mu'esseset al-Bi'se,
yil-yok), 4 definitive-olumsuz (40077/1+5 redirect, 13234/8 bos-sayfa, 22035/1 metin-basi,
27035/2 scan-only). Beyan-dili korunur."""
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, "vurus %d (beklenen %d): %r" % (c, n, old[:70])
    s = s.replace(old, new)

# 1) İbn Sîde: tam-kart beyanı (c. III sayfa-1)
rep("Fiziksel neşir künyesi kesinleştirilmemiştir.",
    "Fiziksel neşir künyesi kesinleştirilmemiştir; kaydın c. III sayfa-1 künye-başlığı 10.11.2026’da birebir okunmuştur: tahkik Abdülhamîd Hindâvî, Dâru’l-Kütübi’l-İlmiyye – Beyrut, 1. baskı 1421 H./2000, 10 cüz + fihristler, «ترقيم الكتاب موافق للمطبوع» (beyan kaydın kendi başlığındadır, bağımsız doğrulama değildir).")
# 2) Sadûk: kısmi beyan (tahkik-kurumu VAR, yıl YOK)
rep("Sadûk, Şeyh: **el-Emâlî**, Kitâbhâne-i Medrese-i Fıkāhat, Arapça elektronik erişim kaydı, t.y., (Çevrimiçi)",
    "Sadûk, Şeyh: **el-Emâlî**, Kitâbhâne-i Medrese-i Fıkāhat, Arapça elektronik erişim kaydı, t.y. (kaydın c. I sayfa-1 başlığı 10.11.2026’da okunmuştur: tahkik Müessesetu’l-Bi’se İslâmî-Çalışmalar-Bölümü; yıl-beyanı kartta yoktur), (Çevrimiçi)")

open(PATH, "w", encoding="utf-8").write(s)
print("Madde 16: 2 girdi-beyani OK")

# UYGULAMA NOTU guncelle
s = open(PATH, encoding="utf-8").read()
old = "Madde 1–7, 9, 10, 11, 12, 13, 14 ve 15 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
new = "Madde 1–7, 9, 10, 11, 12, 13, 14, 15 ve 16 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası"
new2 = ("Madde 16 (kayıt 38; eshia per-kitap /1-probeleri): İbn Sîde-girdisine tam-kart beyanı eklendi (tahkik Hindâvî, Dâru'l-Kütübi'l-İlmiyye 1. baskı 1421 H./2000, 10 cüz + fihrist); Sadûk-Emâlî-girdisine kısmi-beyan (tahkik Müessesetu'l-Bi'se; yıl yok). Definitive-olumsuz (tez-düzenlemesi gerektirmedi): [B] 40077 c. I ve V (ön-madde taranmamış, metinle başlıyor), İbn Kesîr 13234/8/1 ('bu sayfa asıl-kitapta boştur' beyanı), Nasr 22035/1/1 (isnâd-metniyle başlıyor), Müfid 27035/2/1 (yalnız-taranmış-görüntü). "
        "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası")
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(PATH, "w", encoding="utf-8").write(s)
print("UYGULAMA NOTU guncellendi (…15 ve 16)")
