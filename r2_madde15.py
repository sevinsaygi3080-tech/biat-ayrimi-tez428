# -*- coding: utf-8 -*-
"""Madde 15 (kayit 37; olcut-3'un dis-katalog-katmani): Musannef kart-yili (Samile 84:
Dar al-Tasil 2. bs 1437H/2013, 10 cuz); Necmi ISBN-dis-kaydi (2014, tek-perakende);
Mukarram cekisen-dis-baski-beyanlari (1407/186s. vs 1436/2015/284s.); Cevdet Pasa
ikinci-el-kutuk (Cile 1981). Beyan-dili korunur; nusa-tirmasasi hala yazar-isidir."""
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, "vurus %d (beklenen %d): %r" % (c, n, old[:70])
    s = s.replace(old, new)

# 1) Musannef (Şâmile 84 kart-beyanı; ayna + yıl)
rep("2\\. bsk., t.y., 10 cilt",
    "2\\. bsk. (Şâmile kartı 10.11.2026’da okunmuştur: Dâru’t-Te’sîl, 2. baskı, 1437 H./2013, 10 cüz, ‘هذه الطبعة الثانية أُعيد تحقيقها على ٧ نسخ خطية’; beyan platformundur, bağımsız doğrulama değildir), 10 cilt")
# 2) Necmî (ISBN-dis-kaydı; tek-perakende)
rep("ISBN 978-9944-709-10-1. Künye–ön söz uyuşmazlığının açıklaması kaynak denetim ekindedir.",
    "ISBN 978-9944-709-10-1. Künye–ön söz uyuşmazlığının açıklaması kaynak denetim ekindedir. Dış perakende kaydında (ravzakitap, 10.11.2026 okuması) bu ISBN 2014 basım yılı ve 460 sayfa ile kayıtlıdır; tek-dış-kaydın yılı tek başına kesinleştirmez, nüshanın tırmaşasından teyidi fiil-işidir.")
# 3) Mukarram (çelişkili-dış-baskı-beyanları; 2 yer)
rep("Müessesetü’l-Bi‘se, t.y., yüklenen Arapça PDF nüshası.",
    "Müessesetü’l-Bi‘se, t.y., yüklenen Arapça PDF nüshası (dış kayıtlar iki farklı baskı-beyanı vermektedir: 1. baskı, 1407 H., 186 s. [rafed.net]; 1. baskı, 1436 H./2015, 284 s. [imamhussain.org]; nüshanın hangi baskıya ait olduğu tırmaşasından belirlenmelidir).", 2)
# 4) Cevdet Paşa (ikinci-el-kütük beyanı; 3 yer)
rep("Çile Yayınları, t.y.",
    "Çile Yayınları, t.y. (dış ikinci-el kütük-kaydında Çile Yayınları 1981 beyanı mevcuttur [nadirkitap, 10.11.2026 okuması]; tek-ikincil-kaydın yılı tek başına kesinleştirmez, nüshanın tırmaşasından teyidi fiil-işidir)", 3)

open(PATH, "w", encoding="utf-8").write(s)
print("Madde 15: 4 girdi-işlemi OK (1+1+2+3 vuruş)")

# UYGULAMA NOTU guncelle
s = open(PATH, encoding="utf-8").read()
old = "Madde 1–7, 9, 10, 11, 12, 13 ve 14 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
new = "Madde 1–7, 9, 10, 11, 12, 13, 14 ve 15 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası"
new2 = ("Madde 15 (kayıt 37; ölçüt-3'ün dış-katalog-katmanı): el-Musannef girdisine Şâmile-kartı yılı eklendi (Dâru't-Te'sîl 2. baskı 1437 H./2013, 10 cüz; ayna-kayıt); Necmî'ye ISBN-eşli dış-perakende-beyanı (2014; tek-kaydın yılı); Mukarram'a çelişkili-dış-baskı-beyanları (1407/186 s. ↔ 1436/2015/284 s. — yıl-seçimi yapılmadı, tırmaşa-işi); Cevdet Paşa'ya ikinci-el-kütük-beyanı (Çile 1981; tek-ikincil-kaydın yılı). Nüsha-tırmaşası hâlâ fiil-işidir. "
        "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası")
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(PATH, "w", encoding="utf-8").write(s)
print("UYGULAMA NOTU guncellendi (…14 ve 15)")
