# -*- coding: utf-8 -*-
"""Madde 12 (yazar-olcutleri): (a) Kaynakca-girisine olcut-paragrafi; (b) [D] yil-durumu.
Yazar yonergesi: tekrarli-erisim / yazar-belli / basim-yili-belli / makale=tespit-araclari /
asil-kaynak=basili kitap ve basilmayan e-kitap."""
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

# (a) olcut-paragrafi: Kaynakca basligindan hemen sonra
H = "## **Kaynakça**"
assert s.count(H) == 1, s.count(H)
PAR = H + "\n\n**Kaynak-kontrol ölçütleri.** Bu kaynakçada denetlenen her kayıtta esas alınan ölçütler şunlardır: elektronik erişim kayıtlarının tekrar tekrar erişilebilir olması (erişim adresinin veya kayıt numarasının yeniden izlenebilirliği); yazar beyanının belirli olması (kişi, kurum veya anonimlik beyanı); basım yılı beyanının belirli olması (yıl bilinmiyorsa t.y. beyanı ve gerekçesi). Gazete, portal ve makale türü kayıtlar, kaynakların tespiti için kaynakça araçlarıdır; olay-kanıtının asıl kaynakları basılı kitaplar ve basılmayan e-kitaplardır. Bu nedenle makale veya web kaydına dayanan bir içerik, mümkün olduğunda makalenin tanıttığı asıl eserle eşlenir; bu eşleme tek başına neşir kimliği doğrulaması değildir."
s = s.replace(H, PAR)

# (b) [D] yil-durumu (kaynakca-girdisi)
OLD = "yayın ve aktarım açıklaması denetim ekindedir\\]."
NEW = "yayın ve aktarım açıklaması denetim ekindedir; basım yılı nüshanın tırmaşasından teyit edilmeden dıştan beyan edilemez, dış perakende kayıtlarında çelişkili yıl beyanları (2000 / 2007 / 2023) mevcuttur\\]."
n = s.count(OLD)
assert n == 1, "12-b vurus beklenen 1, bulunan %d" % n
s = s.replace(OLD, NEW)

open(PATH, "w", encoding="utf-8").write(s)
print("Madde 12: a=1 vurus, b=1 vurus OK")

# UYGULAMA NOTU guncelle
s = open(PATH, encoding="utf-8").read()
old = "Madde 1–7, 9, 10 ve 11 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
new = "Madde 1–7, 9, 10, 11 ve 12 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası"
new2 = ("Madde 12 (yazar-kontrol-ölçütleri): Kaynakça girişine kaynak-kontrol ölçüt-paragrafı eklendi (tekrarlı-erişilebilirlik; yazar-beyanı; basım-yılı-beyanı; makale/portal kayıtlarının kaynak-tespit-araçları olması; asıl kaynakların basılı kitaplar ve basılmayan e-kitaplar olması) ve [D] Gürtunca girdisine yıl-durum beyanı eklendi (tırmaşa-teyidi olmadan dıştan yıl beyanı edilemez; dış kayıtlarda çelişkili beyanlar 2000/2007/2023). "
        "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası")
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(PATH, "w", encoding="utf-8").write(s)
print("UYGULAMA NOTU guncellendi (Madde 1–7, 9, 10, 11 ve 12)")
