# -*- coding: utf-8 -*-
"""Madde 20 (kayit 42; yazar-yonergesi): kaynaklara uc-yonlu sihhat-notu beyani
(T teknik-erisim/OCR; A aktarim-ekseni; G guven-gerilimi; taniklik-derecesi).
Kategori-paragrafina 1 cumle; hukum-dili yok (notlar tek basina hukum kurmaz)."""
PATH = "/home/user/Tez419_R2_uygulanmis_taslak.md"
s = open(PATH, encoding="utf-8").read()

OLD = "dönemin idarî personelini, atama-akışını ve siyasî iklimi tanıma imkânı sağlar."
NEW = (OLD + " Ayrıca kaynaklara üç yönlü sıhhat-notu tutulabilir: teknik-erişim (metin-katmanının varlığı, "
       "görüntü-okuma, OCR imkânı), aktarım-ekseni (aktarıcının mevkii ve derleyicilik; taraflılık nitelemeleri "
       "yalnız belgeye bağlı kaydedilir) ve döneme-tanıklık-derecesi (doğrudan eser, aktarım-aracılı, ikincil); "
       "bu notlar tek başına hüküm kurmaz, tartımda yardımcıdır; döneme tanıklık edenlerin listesi, rolleri ve "
       "kayıtlı söz-beyanları bu notlarla birlikte izlenebilir.")
assert s.count(OLD) == 1
s = s.replace(OLD, NEW)

old = "Madde 1–7, 9, 10, 11, 12, 13, 14, 15, 16, 18 ve 19 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
new = "Madde 1–7, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19 ve 20 önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası"
new2 = ("Madde 20 (kayıt 42): Kategori-paragrafına üç-yönlü sıhhat-notu beyanı eklendi — teknik-erişim (metin/görüntü/OCR), aktarım-ekseni (mevki/derleyicilik; taraflılık yalnız belgeye-bağlı), döneme-tanıklık-derecesi + tanıklık-edenler-listesi/rolleri/söz-beyanları izlenebilirliği; notlar tek başına hüküm kurmaz. Tam-tablo: Tez419_sihhat_dereceleri_taniklar.md. "
        "Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. Fark-haritası")
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(PATH, "w", encoding="utf-8").write(s)
print("Madde 20: 1 vurus + NOT OK")
