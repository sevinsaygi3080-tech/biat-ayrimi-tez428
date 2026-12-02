# Tez 419 — R2 TESLİM-İNDEKSİ (yazar-handoff)

**Tarih:** 10.11.2026 · **Amaç:** R2 denetim-serisinin (32 kayıt) tüm çıktılarının tek-sayfalık haritası.
**Okuma-sırası (benimseme-kararı için):** ① bu indeks → ② `Tez419_R2_gerekce_ozeti.md` → ③ `Tez419_R2_diff.md` → ④ `Tez419_R2_uygulanmis_taslak.md` → ⑤ gerekirse kayıt-defterleri.

---

## A. KARAR-PAKETİ (yazar-benimseme için)

| Dosya | İçerik | Docs |
|---|---|---|
| Tez419_R2_gerekce_ozeti.md | Madde 1–7+9+**10–21** yer/tabanak-tablosu; dokunulanlar; denetim-sayıları; benimseme/redd adımları | EK 19 (+22–27/33) |
| Tez419_kaynakca_kontrolu.md | Yazar-ölçütleriyle kaynakça-kontrol tablosu (~63 girdi; 20 t.y.; makale/kitap-rolleri; Madde 12) | EK 24 |
| dipnot_konsolidasyon_envanteri.md | v4-26. tur ön-envanteri: 23 yinelenen-künye-kümesi (saptama-yalnız; yazar-redaksiyon-kararı) | EK 29 |
| Tez419_kaynak_donem_kategorileri.md | Yazar-sınıflaması: K1 dönem-kaynakları (16 eser) / K2 matbaa-sonrası-ışık-tutan / K3 dolaylı-anlatılar; L0–L5 çapraz-referans | EK 30 |
| Tez419_yeni_kaynak_arastirmasi.md | Yeni-kaynak-araştırması: 6-aday (Makâtil, Dineverî, ʿAvâne, Ya'kûbî, Mus'ab-Ṭabaḳāt, İbn-Kuteybe); saptama-yalnız; yazar-kararı | EK 31 |
| Tez419_sihhat_dereceleri_taniklar.md | Sıhhat-dereceleri (T/A/G ×23-satır) + döneme-tanıklık-edenler (roller/söz-beyanları) | EK 32 |
| Tez419_mehdi_deccal_arastirmasi.md | Ayrı-araştırma-hattı: nevi-Mehdî (7-aday) / Deccal-nevinden (3-aday); atf-düzeni (4-katman); §5 tez-bağlantısı (sat. 516/518/^97); §6 Taberî-Muhtâr fiil-taraması (41-sayfa birebir; kayıt 47–68; EK 37–58); §8 tez-katkısı özeti; yazım-düzeltmesi (kayıt 68); tez-içi-dokunma-yok | EK 35–36 (+37–58) |
| Tez419_R2_diff.md | Özgün↔kopya fark-haritası (**52 blok**; kelime-düzeyi; DOĞRULAMA-v3: beklenti-dışı fark yok) | EK 20 |
| Tez419_R2_uygulanmis_taslak.md | **Madde 1–7, 9, 10–16, 18–21 işlenmiş çalışma-kopya** (başında UYGULAMA NOTU; özgün dokunulmadı) | EK 14 (+19, +22–33'te rev.) |
| Tez419_R2_duzeltme_listesi.md | Madde 1–9 + 4 genel-uyarı + Madde-9-revizyon/nihai + **Madde 10–16 ve 18–21 blokları** | EK 13 (+16–18, +22–27, +30–33'te ekler) |
| uploads/"Biat Ayrımı İşlenmiş Tez 419.md" | **ÖZGÜN — hiçbir oturumda değişmedi** | — |

## B. KAYIT-DEFTERLERİ (delil-zinciri)

| Dosya | Kapsam | Docs |
|---|---|---|
| r2_birebir_sayfa_kayitlari.md | **43 kayıt** (görüntü-okumaları + kayıt 29–43 tamamları: v5-denetim, kart-teyitler, kategoriler, sıhhat, audit) | EK 6/8/…/18 (+22–33 dağınık) |
| r2_kayit33.md; r2_kayit35.md | Beşinci-oturum kapanış-kayıtları (v5-denetim + kayıt 34–43 §8–17) | EK 22/23/25–33 |
| r2_yazma_temeli_okumalari.md | R2 ana-defteri (kayıt 1–27 ekleri; Sakkâ ⭐; EK 1–3) | EK 2–5, 9–11 |
| r2_kayit30.md | Cilt-kimliği (Secunda I ankârı) + tarama-numaralama-kayması + Madde 9 ilk-adım | EK 16 |
| r2_kayit31.md | Opsiyonel-yaprak-okumaları + Madde 9-revizyon (248–249; Kerbela-61 çapraz-denetimi) | EK 17 |
| r2_kayit32.md | s. 249 bizzat-okuma (üçlü-kanal) + Sakkâ çift-kanal-teyit + katalog-izleri olumsuz-sonuç + tutarlılık-taraması + diff | EK 18 (+19/20) |
| R2_sonuclari_raporu.md | Tek-sayfa sonuç-raporu (neşir-başı ✅/✗ durumları; [C]-satırı 248–249-güncel) | EK 12 |
| katman_kurallari_matbaa_oncesi_sonrasi.md; tez_degerlendirme_raporu.md; revizyon_plani_v2.md; revizyon_denetimi.md; tez419_denetimi.md; biat_kaynaklari_pdf.md | Önceki-oturum teslimleri (L0–L5/R1–R7; v4-denetim; biat-kaynak-satirları — İbn Hişâm güncel) | (erken EK'ler / yerel) |

## C. BETİKLER (zincir-tekrarlanabilir)

- `r2_uygula.py` — Madde 1–7 uygulaması (7/7 vuruş; tekrar-koşu idempotent-değil, kayıt-tut).
- `r2_madde9.py` → `r2_madde9b.py` — Madde 9 iki-adım (347–348→348–349→**248–249**; son-hâl 248–249).
- `r2_diff.py` — fark-haritası üretici (`python3 r2_diff.py` → Tez419_R2_diff.md; 52 blok).
- `r2_madde10.py` … `r2_madde21.py` — Madde 10–16 ve 18–21 uygulama-betikleri (assert'li; İbn-Ziyâd-tekbiçimi, M11–M21-beyanları).
- `r2_audit2.py` — bütünleşik-integrite-audit + dipnot-konsolidasyonu-saptaması (kayıt 39).
- `r2_zincir.py`, `r2_sayfa.py`, `r2_yil.py`, `r2_bas.py`, `r2_yaprak.py`, `r2_kafa.py`, `r2_comp2.py` — araştırma-araçları (XML-yürüyüş, kafa-haritası, kompozit-üretim).

## D. KANIT-GÖRSELLERİ (`scratch_iiif/`, ~6 MB)

- `k362, k363, k365, k366, k367, k368, k364(+kafa)` — Müslim-penceresi (Secunda I 246–251; 249 bizzat-okundu).
- `k576, k578, k579, k581, k582, k583, k586` — Mugīre-çağı penceresi (235–244).
- `comp_d150/151/276/277` — yıl-kafası 8x-zoomları («سنة ٦٥» + ٣٤٣/٣٤٢; «سنة ٦١» ×2).
- `comp_hisham_a/b`, `comp_vol4` — İbn Hişâm mukaddime-sayfaları; vol4 Prima-II unvan/Argumentum.
- İsteğe bağlı-uzak kaynak: IIIF `iiif.archive.org/iiif/{item}$leaf/full/full/0/default.jpg` (302-redirect: `curl -L`).

## E. BÜTÜNLÜK-AUDİT'İ SONUCU (10.11.2026)

- Teslim-dosyalarındaki gerçek-referansların **tamamı mevcut** (11 md/py + kanıt-JPG'ler) — kırık-bağlantı yok.
- Kayıtlarda geçen ama **bilinçli-silinen** harcanan-araçlar (yeniden-indirilebilir): baladhuri/vol4/intro1901/vol7 `djvu.xml`, `vol8/9.txt`, `hisham_01.pdf` (187 MB). Kalan-kanıt: `degoje_txt/` içinde 125 dosya/105 MB (hisham00_p00 + p01–13 PNG'ler, hisham1_leaf/scan araçları, vol4/vol7 leaf-JPG'leri, baladhuri leaf'ler, 23833/sira1 epub'lar).
- Regex-parazıtı (URL-fragmentleri) ve tezin-kaynakçasından geçen teorik-PDF adları (Derrida, Foucault, Halbwachs vb. — workspace-dışı, normal) audit-çıktısından ayıklanmıştır.

## F. İŞ DURUMU (v2 — beşinci-oturum kapanışı, kayıt 44)

**R2-hattı: YOK** (kayıt 32'de kapandı; benimseme-paketi hazır). **Yazar-yönergesi-hattı: İŞLENDİ** — ölçüt-dört'lüsü (M12), dönem-kategorileri (M18), dolaylı-anlatı-genişlemesi (M19), sıhhat-dereceleri/tanıklar (M20), hadis-kaynakları + makale-kaynakça-kuralı (M21) + bunların saptama-dosyaları (kaynakça-kontrolu, aday-havuzu, sıhhat-tablosu, dipnot-envanteri).

**Yazar-kararı-kuyruğu (bilinçli-işlenmedi):**
1. **Benimseme/redd-kararı** — 19-madde-lik çalışma-kopya için: kabul → özgün-geçiş + NOT-temizliği; red → madde-başı ret-sebep-kayıtı.
2. **Dipnot-konsolidasyonu** (23-küme-envanteri hazır; redaksiyon-kararı).
3. **Aday-kaynakların işlenmesi/fiil-taraması** (Makâtil, Dineverî, ʿAvâne, Ya'kûbî, Mus'ab-Ṭabaḳāt, İbn-Aʿsem; İbn-Kuteybe-atf-ihtilâfıyla) + hadis-aderler (Kâfî, Nehc, Müsned vb.).
4. **Fiziksel/dosya-erişimi işleri:** eshia-PDF tırnaşaları (6 kayıt; kartlar definitive-olumsuz-beyanlı), tarama/kütük-künyeleri tırmaşaları (Mukarram-çelişki, Necmî-2014, Cevdet-1981, [D]-2000/2007/2023), yüklenen-nüsha erişim-kaydı-ekleri.
