# -*- coding: utf-8 -*-
"""Madde 21 (kayit 43; yazar-yonergesi): (a) dolayli-kaynaklara Sunni-ve-Sii hadis-
kaynaklari eklenebilir; (b) makaleler cogunlukla yanli/propaganda-turu olabilecegi
icin makalenin kaynakca-kismina bakilmasi (icerik-beyani yerine). 2 vurus; her ikisi
mevcut-paragraflarda (bitisik-blok; diff-blok-sayisi sabit kalir)."""
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, "vurus %d (beklenen %d): %r" % (c, n, old[:70])
    s = s.replace(old, new)

# (a) kategori-paragrafi: hadis-kaynaklari cümlesi (M20-sihhat-cümlesinin sonuna)
OLD_A = "döneme tanıklık edenlerin listesi, rolleri ve kayıtlı söz-beyanları bu notlarla birlikte izlenebilir."
NEW_A = (OLD_A + " Dolaylı kaynaklara Sünnî ve Şiî hadis kaynakları da eklenebilir: hadis derlemeleri "
         "yazım dönemi bakımından dönem-eseri olsalar da bu çalışmanın olay-sorusuna tanıklıkları dolaylıdır; "
         "rolleri biat terminolojisi ve peygamber biatı çerçevesinin izlenmesiyle sınırlıdır.")
rep(OLD_A, NEW_A)

# (b) ölçüt-paragrafi: makale-kaynakça-kuralı (M12-ölçüt-paragrafının sonuna)
OLD_B = "bu eşleme tek başına neşir kimliği doğrulaması değildir."
NEW_B = (OLD_B + " Makale türü kayıtlar çoğunlukla taraflı veya propaganda türü olabileceğinden, makalenin "
         "kendi içerik beyanından çok, makalenin kaynakça kısmındaki birincil kaynak kayıtlarına bakılır; "
         "makaleden yararlanma burada da tespit ve takip düzeyinde kalır.")
rep(OLD_B, NEW_B)

# NOT guncelle
old = "Madde 1–7, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19 ve 20 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
new = "Madde 1–7, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20 ve 21 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
rep(old, new)
old2 = "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası"
new2 = ("Madde 21 (kayıt 43): (a) dolaylı-kaynak-kategorisine Sünnî ve Şiî hadis-kaynakları eklendi — hadis-derlemeleri yazım-dönemi-bakımından dönem-eseri olsa da bu-çalışmanın olay-sorusuna tanıklıkları dolaylıdır; rol: biat-terminolojisi ve peygamber-biatı-çerçevesi. (b) ölçüt-paragrafına makale-kaynakça-kuralı eklendi — makaleler çoğunlukla taraflı/propaganda-türü olabileceğinden içerik-beyanı yerine makalenin kaynakça-kısmındaki birincil-kaynak-kayıtlarına bakılır; yararlanma tespit/takip-düzeyinde kalır. Envanter: kategori- ve sıhhat-dosyaları güncellendi (Buhârî-6830/Abdürrezzâk/Taberî-Câmiʿ tezde-hadis-rolünde mevcut; Kâfî/Tehzîb/İstibṣâr/Nehc tezde-yok). "
        "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası")
rep(old2, new2)

open(PATH, "w", encoding="utf-8").write(s)
print("Madde 21: a+b vuruslari + NOT OK")
