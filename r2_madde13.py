# -*- coding: utf-8 -*-
"""Madde 13 (yazar-olcut-3/kart-teyitleri): e-metin kayitlarina 10.11.2026 kart-beyanlari.
Kanal-kanitlari: shamela.ws/book/9351 + /1686 kartlari; lib.efatwa.ir/40083/1 karti;
ablibrary.net /book_content/b/6254/1 on-madde + /b/1805 baslik-etiketi. Beyan-dili korunur."""
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, "vurus %d (beklenen %d): %r" % (s.count(old), n, old[:80])
    s = s.replace(old, new)

# 1) İbn Sa'd c. I (Şâmile 9351)
rep("platformda Dâr Sâdır neşri olarak tanıtılan kayıt, C.",
    "platformda Dâr Sâdır neşri olarak tanıtılan kayıt (kart beyanı 10.11.2026'da okunmuştur: takdim İhsân Abbâs, Dâr Sâdır – Beyrut, 1. baskı 1968, 9 cüz; beyan platformundur, bağımsız doğrulama değildir), C.")
# 2) İbn Sa'd c. II (Şâmile 1686) — kaynakça + dipnot-atıfı: aynı kaydın 2 yeri
rep("Şâmile’de ‘ط العلمية’ olarak tanıtılan kayıt, C.",
    "Şâmile’de ‘ط العلمية’ olarak tanıtılan kayıt (kart beyanı 10.11.2026'da okunmuştur: tahkik Muhammed Abdülkādir Atâ, Dâru’l-Kütübi’l-İlmiyye – Beyrut, 1. baskı 1410 H./1990, 9 cüz; beyan platformundur, bağımsız doğrulama değildir), C.", 2)
# 3) Halîfe (efatwa 40083)
rep("Halîfe b. Hayyât: **Târîh (Târîhu Halîfe b. Hayyât)**, Arapça elektronik erişim kaydı, t.y., (Çevrimiçi)",
    "Halîfe b. Hayyât: **Târîh (Târîhu Halîfe b. Hayyât)**, Arapça elektronik erişim kaydı (platform kartı 10.11.2026'da okunmuştur: tahkik d. Ekrem Diye el-Ömerî, Dâru’l-Kalem ve Muʾessesetu’r-Risâle – Dımaşk, Beyrut, 2. baskı 1397, 1 cüz; beyan platformundur, bağımsız doğrulama değildir), (Çevrimiçi)")
# 4) [H] AB Library 6254
rep("kitap kaydı 6254, site erişim dizinleri 491–493, t.y., (Çevrimiçi)",
    "kitap kaydı 6254, site erişim dizinleri 491–493 (ön-madde sayfası 10.11.2026'da görüntüden okunmuştur: c. IV başı ‘[قوبلت هذه الطبعة على النسخة المطبوعة بمطبعة بريل بمدينة ليدن في سنة 1879 م]’ ibaresi ve ‘منشورات مؤسسة الأعلمي للمطبوعات، بيروت’ yayını beyanı; beyan nüshanın kendi ön-maddesidir, neşir kimliği bağımsız doğrulanmamıştır), (Çevrimiçi)")
# 5) AB-Belâzürî 1805
rep("Belâzürî: **Ensâbü’l-Eşrâf**, Arapça elektronik erişim kaydı, AB Library, t.y., (Çevrimiçi)",
    "Belâzürî: **Ensâbü’l-Eşrâf**, Arapça elektronik erişim kaydı, AB Library (site kaydının sayfa başlığı 10.11.2026'da okunmuştur: tahkikçi adı ‘الشيخ محمد باقر محمودي’ beyanı; yayın ve yıl beyanı kartta görülmemiştir), (Çevrimiçi)")

open(PATH, "w", encoding="utf-8").write(s)
print("Madde 13: 5 girdi-beyani OK")

# UYGULAMA NOTU guncelle
s = open(PATH, encoding="utf-8").read()
old = "Madde 1–7, 9, 10, 11 ve 12 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
new = "Madde 1–7, 9, 10, 11, 12 ve 13 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası"
new2 = ("Madde 13 (yazar-ölçüt-3 kart-teyitleri): e-metin kayıtlarına 10.11.2026 fiil-okuma beyanları eklendi — İbn Sa'd c. I (Şâmile 9351: İhsân Abbâs takdim, Dâr Sâdır–Beyrut 1. baskı 1968), İbn Sa'd c. II (Şâmile 1686: tahkik M. Abdülkādir Atâ, Dâru'l-Kütübi'l-İlmiyye 1410/1990), Halîfe (efatwa 40083: tahkik el-Ömerî, Dâru'l-Kalem–Risâle 2. baskı 1397), [H] AB-6254 (c. IV ön-maddesi: el-A'lâmî yayını + 'Brill-Leyden 1879 ile karşılaştırıldı' ibaresi), AB-Belâzürî-1805 (başlık-beyanı: tahkikçi Maḥmûdî; yayın/yıl görülmedi). eshia شناسنامه'leri JS-modal (uzaktan okunamadı); Islamport 403; al-Islam ve KSU yayın-beyansız (t.y. aynen). "
        "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası")
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(PATH, "w", encoding="utf-8").write(s)
print("UYGULAMA NOTU guncellendi (…12 ve 13)")
