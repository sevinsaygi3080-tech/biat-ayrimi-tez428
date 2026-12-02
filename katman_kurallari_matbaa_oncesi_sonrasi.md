# Matbaa Öncesi / Sonrası Katman Kuralları — Kaynak Erişim Stratejisi

**Tarih:** 10 Kasım 2026 (kullanıcı kriteri işleniyor)
**Bağlantılı kurallar:** Tarama raporu 15. tur (aslî eser > ikincil yazı), 25. tur (tarama/OCR kalitesi), 27. tur (fiziki erişim kısıtı; yapılamayan denetimden olumsuz sonuç çıkarılmaz), revizyon_denetimi.md v3 (metin karşılaştırması ≠ neşir kimliği).
**Durum:** Bu belge, tez Yöntem/1.4 bölgesine işlenebilecek katman kuralları seti ve mevcut kaynak kayıtlarının katman sınıflamasıdır. Tezde değişiklik yapılmamıştır.

---

## 1. Temel ayrım

**"Erken dönem kaynak" eserin yazım dönemine ait bir hükümdür; erişim biçimine değil.** Bu tezin birincil kaynakları (Taberî, Belâzürî, İbn Hişâm, Vâkıdî, İbn Sa'd, Abdurrezzâk, Halîfe b. Hayyât, Müfîd, İbn A'them, Ya'kûbî, Musned) matbaa öncesinde kaleme alınmış eserlerdir; ancak hepsine bugün yalnız matbaa sonrası üretimler üzerinden ulaşılmaktadır: ilk baskılar (önemli kısmı 19.–20. yüzyıl Arap kitap baskısı), modern tahkikli neşirler, bu neşirlerden yazılan elektronik metin katmanları ve taramaların OCR katmanları. Dolayısıyla:

- "Erken tanıklık" dili **yalnız eser katmanı** için kullanılır (yazarın ölüm tarihi, eserin yazımı matbaa öncesidir).
- Erişim katmanı (baskı, elektronik metin, OCR) **asla "erken" sayılmaz**; katman ne kadar aşağıdaysa (bkz. §2), aktarım riski o kadar artar.

**İkinci ayrım: "yazma" ≠ otomatik "matbaa öncesi".** Yazma kopyacılığı, matbaanın girişinden sonra da yüzyıllarca sürmüştür; bir eserin matbaa sonrası döneme ait yazma nüshaları da vardır ve bazıları basılı neşirlerden kopyalanmış olabilir. Bu nedenle bir nüshadan söz edilirken **iki tarih birlikte kaydedilir**: (i) eserin yazım dönemi, (ii) eldeki nüshanın/kaynağın türü ve tarih kesiti (yazma mı, baskı mı; yazmaysa tahmini tarihi).

## 2. Katman merdiveni

| Katman | Tanım | Bu tezdeki örnekler | Risk düzeyi |
|---|---|---|---|
| **L0** | Olay (VII. yüzyıl Kûfe) | — | — |
| **L1** | Yazma nüshalar (matbaa öncesi ve sonrası yazma) | Neşirlerin dayandığı yazmalar (ör. Brill neşrinin mukaddimede bildirdiği nüshalar; Belâzürî Türkçe çevirisinin künyesinde işaret edilen Reisülküttâb 597 kaydı) | Orijinal tanıklığa en yakın; fiziki erişim kısıtı nedeniyle **çoğunlukla fiilen erişilemez** |
| **L2** | İlk baskılar / litografi (matbaa sonrası) | Eski Kahire/Bulak tipi baskılar | Yazma düzeltmesi + baskı hatası birikimi |
| **L3** | Modern tahkikli neşirler | Brill/Leiden Taberî; İbrâhîm (Dâru'l-Maârif 1967); İbn Hişâm (Abdülhamîd 1937); İbn Sa'd (Sachau); Vâkıdî (Jones 1966); Musned (Arnaût vd.); Zekkâr–Ziriklî Belâzürî | Neşrin yazma temeli mukaddimede **bildirilebilir** — bu bilgi okunup kaydedilmediği sürece L3 kaydının L1 bağı bilinmez |
| **L4** | Elektronik metin katmanları (neşirden yazılmış) | [B] eshia 40077; [C] eshia 22009; [G] Şâmile 9783; efatwa Halîfe | L3'ün ne olduğunun kendisi belirsiz olabilen kayıtlar; **sessiz düzeltme/eksiltme riski en yüksek katman** |
| **L5** | Tarama PDF + OCR / salt görüntü | İbrâhîm V. cilt ayrı taraması (görüntü okumaları); İA taramaları | Görüntü kalitesi (çözünürlük, harf ayırt edilebilirliği, hareke) okuyuşun sınırıdır; OCR metni **okuyuş kanıtı değildir** (25. tur kuralı) |

## 3. Kurallar

**R1 — Katman etiketi.** Her kaynakça/erişim kaydına katman etiketi (L1–L5) eklenir. "[B], [C], [G] = L4; ayrı İbrâhîm taraması = L3'ün L5 görüntüsü" gibi. Etiket, kaydın ağırlığını tartışılabilir kılar.

**R2 — L3 kaydında yazma temeli sorusu.** Tahkikli bir neşir kullanıldığında, mukaddimesinde bildirilen yazma temeli (hangi nüshalarla kurulduğu) okunup kaydedilir; kaydedilemiyorsa künyeye **"yazma temeli bu erişimden belirlenemedi"** notu düşülür. (Bu, v3'ün "neşir kimliği" adımının bir adım ilerisi: kimlik → yazma temeli.)

**R3 — L4 kayıtları tek başına neşir hükmü taşımaz.** [B]/[C] gibi dayandığı neşir belirsiz elektronik kayıtlar, bir lafzın varlığı/yokluğu hakkında ancak "bu erişimde" düzeyinde hüküm verir (tez zaten bu dili kullanıyor — "bu iki erişime taşınmaz"). L4'te görülen farklar L3/L1 sorusu olarak yeniden formüle edilir.

**R4 — Varyant sorularının nihai katmanı L1'dir.** Neşirler arası fark (ör. s. 371 namaz cümlesi: İbrâhîm baskısında VAR; [B] ve [G] erişimlerinde YOK) **baskı katmanında kesinleşen bir neşir farkıdır**; "yazma aktarımda cümle var mıydı?" sorusu ancak yazma karşılaştırmasıyla yanıtlanır ve bu, 27. turdaki fiziki erişim kısıtı gereği **"fiilen yapılamaz — yazma görüntüsü bekletir" havuzuna** yazılır. A1 kapanışı bu nedenle "L3–L4 ayrışması netleşti" demektir; "cümlenin erken katmanı belirlendi" demek değildir.

**R5 — OCR gerekli/gereksiz ayrımı ve kalite ölçütü.**
- Metin katmanı olmayan salt görüntü taramalarda okuma **görüntüden insan-devri** yapılır (mevcut Ek 3 pratiği — doğru).
- Metin katmanı olan taramalarda OCR kalitesi ayrıca değerlendirilir: çözünürlük, harflerin ayırt edilebilirliği, hareke durumu, satır/sayfa eşlemesi. Kalitesi düşük OCR metni çalışma aracı olabilir; **alıntı ve lafız hükmü görüntüyle doğrulanmadan yapılmaz**.
- Born-digital PDF (tarama değil, doğrudan sayısal üretilmiş belge) tarama-OCR'den farklıdır; künyede bu ayrım korunur.

**R6 — "Matbaa sonrası eser" ayrı kategori.** Çalışmanın kuramsal kaynakları (Derrida, Foucault, Lewin, Bion, Klein, Halbwachs, Hobsbawm, Fusaro) matbaa sonrası eserlerdir; bu doğaldır ve sorun değildir. Katman tartışması yalnız **erken dönem iddialarına dayanak yapılırken** bağlayıcıdır: L2–L5'teki hiçbir halka, L0'daki olaya doğrudan tanıklık etmez.

**R7 — Zincir iddiası.** "Erken dönem kaynak" hükminin erişim zinciri şu biçimde okunur: olay (L0) → yazma (L1) → baskı (L2/L3) → elektronik/OCR (L4/L5). Her hükümde hangi halkalara ulaşıldığı ve hangi halkaların belirsiz kaldığı kaydedilir. Zincirde bir halkanın bilinmemesi, önceki halkaların değerini yok etmez; yalnız sonucun katmanını belirler.

## 4. Tez kayıtlarının katman sınıflaması (uygulama tablosu)

| Kayıt | Katman | Yazma temeli | Not |
|---|---|---|---|
| [B] eshia 40077 | L4 | Belirsiz | V. cilt pasajları [G] ile karşılaştırıldı; neşir kimliği hâlâ açık |
| [C] eshia 22009 | L4 | Belirsiz (Brill iddiası) | [G] V 362–364 ile karşılaştırıldı; Brill karşılaştırması ayrı iş |
| [G] Şâmile 9783 | L4 (İbrâhîm neşri üzerinden) | **İbrâhîm neşrinin mukaddimesindeki yazma bilgisi okunmalı (R2)** | Platform künye beyanı kayıtlı |
| İbrâhîm V. cilt ayrı taraması | L3'ün L5 görüntüsü | Aynı (mukaddimeden) | Görüntü okumaları insan-devri; OCR katmanının kalitesi ayrıca notlanmalı |
| Brill/Leiden Taberî (İA) | L3 | Mukaddime + İndeks cildinde bildirilir — okunup kaydedilmeli | [C] karşılaştırmasının malzemesi |
| Belâzürî Türkçe çev. (TESEV) | Çeviri; Arapça taban ayrı | Künyede Reisülküttâb 597 işaretli; çevirinin taban neşri açık soru (rapor madde 6) | Zekkâr–Ziriklî Şâmile kaydı = L4 |
| İbn Hişâm (Abdülhamîd 1937) | L3 | Mukaddimeden okunmalı | Ege çevirisiyle özdeş değil (tezde kayıtlı) |
| İbn Sa'd (Sachau/Brill) | L3 | Parça mukaddimelerinden okunmalı | Setin diğer parçaları ayrıca bulunacak |
| Vâkıdî (Jones 1966) | L3 | Neşrin yazma temeli mukaddimede | Taramanın katmanı: görüntü |
| Musned (Arnaût vd.) | L3 | Merkezî yazma tasvirine dayalı neşir; kayıt künyesi kapaktan teyitli | Rıdvân hadisleri için kullanılacaksa mukaddime okunmalı |
| Halîfe (efatwa) | L4 | Neşir kimliği belirsiz | Zekkâr neşrinin açık PDF'i raporda mevcut (9. tur) — L3'e geçiş imkânı |
| Garavî Arapça neşri | L3 (yeniden kurma riski) | Raporun mevcut uyarısı geçerli | — |

## 5. Tez Yöntem/1.4'e işlenebilecek kısa metin bloğu (taslak)

> Bu çalışmada kullanılan birincil kaynaklar matbaa öncesinde kaleme alınmış eserlerdir; bugüne erişimleri ise baskı, elektronik metin ve tarama katmanları üzerinden gerçekleşmektedir. Kaynak kayıtlarında şu katman ayrımı esas alınır: yazma nüsha; ilk/modern baskı; baskıdan yazılan elektronik metin; tarama görüntüsü ve OCR katmanı. Bir kaydın "erken dönem" sayılması eserin yazım dönemi bakımındandır; erişim katmanı erken sayılmaz. Tahkikli neşir kullanıldığında neşrin mukaddimesinde bildirilen yazma temeli okunmaya çalışılır; belirlenemediğinde bu durum künyede kaydedilir. Elektronik metin katmanında saptanan varlık veya yokluk, yalnız o erişim düzeyinde hükme bağlanır; lafız sorularının nihai dayanağı yazma nüshalardır ve yazma karşılaştırması yapılmadan bir lafzın erken katmanda kesinleştiği söylenmez. Salt görüntü taramalarda okuma görüntüden yapılır; OCR metni alıntı ve lafız hükmünde görüntüyle doğrulanmadan dayanak sayılmaz.

## 6. Sonraki adımlar (katman kuralına göre)

1. **R2 uygulaması — mukaddime okumaları:** İbrâhîm (Dâru'l-Maârif) ve Brill mukaddimelerindeki yazma temeli bilgilerinin okunup Ek 3'e kaydı; Zekkâr Belâzürî ve İbn Hişâm mukaddimeleri aynı işte.
2. **[B]/[C] için hedef:** L4'ten L3'e inen her adım, "neşir kimliği belirsiz" notunu daraltır; yazma temeline kadar inen adımlar dipnotta ayrıca işaretlenir.
3. **A1 tarzı sorular için havuz:** Yazma karşılaştırması gerektiren lafız soruları (371 namaz cümlesi dâhil) "yazma görüntüsü bekletir" havuzuna yazılır; kapanışları L3–L4 düzeyinde raporlanır (27. tur kuralıyla uyumlu).
4. **OCR kalite kaydı:** Her yeni taramada çözünürlük/harf ayırt edilebilirliği notu Ek 3 kaydına eklenir; düşük kaliteli metin katmanları yalnız arama aracı olarak etiketlenir.
