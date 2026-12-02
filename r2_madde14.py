# -*- coding: utf-8 -*-
"""Madde 14 (kayit 36): Islamport 5212 Belazuri-Zekkar-Zirikli kayidinin kunye-basi
10.11.2026'da birebir okundu (fetch; sayfa-basi kunye blogu). Beyan-dili korunur."""
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

OLD = "Belâzürî: **Ensâbü’l-Eşrâf**, Arapça elektronik erişim kaydı, Islamport ve Kitâbhâne-i Medrese-i Fıkāhat, t.y., (Çevrimiçi)"
NEW = ("Belâzürî: **Ensâbü’l-Eşrâf**, Arapça elektronik erişim kaydı, Islamport ve Kitâbhâne-i Medrese-i Fıkāhat "
       "(Islamport kaydının künye-başlığı 10.11.2026'da birebir okunmuştur: tahkik Süheyl Zekkâr ve Riyâd Ziriklî, "
       "Dâru’l-Fikr – Beyrut, 1. baskı 1417 H./1996, 13 cüz, «ترقيم الكتاب موافق للمطبوع»; bu kayıt, Zekkâr–Ziriklî "
       "neşir-girdisinin ayna-metnidir; beyan kaydın kendi başlığındadır, bağımsız doğrulama değildir), (Çevrimiçi)")
n = s.count(OLD)
assert n == 1, "vurus %d" % n
s = s.replace(OLD, NEW)
open(PATH, "w", encoding="utf-8").write(s)
print("Madde 14: 1 vurus OK")

# UYGULAMA NOTU guncelle
s = open(PATH, encoding="utf-8").read()
old = "Madde 1–7, 9, 10, 11, 12 ve 13 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
new = "Madde 1–7, 9, 10, 11, 12, 13 ve 14 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası"
new2 = ("Madde 14 (kayıt 36): Islamport-Belâzürî (5212) kaydının künye-başlığı fiilen okundu ve girdiye beyan-diliyle eklendi (tahkik Zekkâr–Ziriklî, Dâru'l-Fikr–Beyrut, 1. baskı 1417/1996, 13 cüz; Zekkâr–Ziriklî girdisinin ayna-kayıtı). pdf.lib.eshia.ir görsel-kütüphanesi ayrı-ID-uzaylıdır (96xxx–97xxx); 40077/22009 kayıtlarıyla eşleme uzaktan yapılamaz (meşru-olumsuz). "
        "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası")
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(PATH, "w", encoding="utf-8").write(s)
print("UYGULAMA NOTU guncellendi (…13 ve 14)")
