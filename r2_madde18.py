# -*- coding: utf-8 -*-
"""Madde 18 (kayit 40; yazar-kategorizasyonu): Kaynakca-girisine donem-kategori-beyani
(K1 Tâbiûn/Tâbiû'l-tâbiîndan matbaaya; K2 matbaa-sonrasi doneme-isik-tutan;
K3 yan-konu-deginmeli dolayli-anlatilar kabul-edilebilir). Mevcut-kurallar korunur."""
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

OLD = "bu eşleme tek başına neşir kimliği doğrulaması değildir."
NEW = (OLD + "\n\n**Dönem-kategorileri.** Kaynaklar üç kategoride okunabilir: (i) Tâbiûn ve Tâbiû’l-tâbiîn "
       "kuşaklarından matbaanın icadına kadar yazılan dönem-kaynakları — «erken dönem» hükmü bu eserlerin "
       "yazım dönemine aittir; (ii) matbaa-sonrası dönemde ortaya çıkan ama döneme ışık tutan kaynaklar — "
       "neşirler, çeviriler, elektronik katmanlar ve modern literatür; bunlar erken-dönem iddialarına dayanak "
       "yapılırken erişim-katmanı kurallarıyla tartılır ve yazım-dönemi hükmü taşımaz; (iii) bazı yan konularda "
       "değinmelerle bahsedilen dolaylı anlatılar — yan-konu bağlamında kabul edilebilir; olay-çekirdeğinin "
       "bağımsız tanıklığı olarak değil, bağlam ve yan-konu desteği olarak kullanılır.")
n = s.count(OLD)
assert n == 1, "vurus %d" % n
s = s.replace(OLD, NEW)
open(PATH, "w", encoding="utf-8").write(s)
print("Madde 18: kategori-beyani OK (1 vurus)")

# UYGULAMA NOTU guncelle
s = open(PATH, encoding="utf-8").read()
old = "Madde 1–7, 9, 10, 11, 12, 13, 14, 15 ve 16 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
new = "Madde 1–7, 9, 10, 11, 12, 13, 14, 15, 16 ve 18 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası"
new2 = ("Madde 18 (yazar-kategorizasyonu; kayıt 40): Kaynakça-girişine dönem-kategori-beyanı eklendi — (i) Tâbiûn/Tâbiû'l-tâbiîn kuşaklarından matbaaya-kadar yazılan dönem-kaynakları, (ii) matbaa-sonrası döneme-ışık-tutan kaynaklar (neşir/çeviri/elektronik/modern-literatür; yazım-dönemi-hükmü-yok), (iii) yan-konularda değinmelerle bahsedilen dolaylı-anlatılar (kabul-edilebilir; olay-çekirdeğinin bağımsız-tanıklığı olarak değil). Tam-tablo: Tez419_kaynak_donem_kategorileri.md; L0–L5/R1–R7 ile uyumlu. "
        "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası")
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(PATH, "w", encoding="utf-8").write(s)
print("UYGULAMA NOTU guncellendi (…16 ve 18)")
