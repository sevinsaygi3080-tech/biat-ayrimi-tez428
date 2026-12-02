# Drive Düzeni Kuruldu — Tez 428

**Tarih:** 22 Kasım 2026 · **Durum:** Uygulandı, denetlendi.

---

## Ne yapıldı

| İşlem | Önce | Sonra |
|---|---|---|
| Tez sürümleri kökte, düz listede | **130** | **0** |
| Arşiv klasöründe | — | **129** (42–427 + 3 numarasız) |
| Güncel sürüm ayrı klasörde | hayır | **evet** (428 → `00_GÜNCEL`) |
| Kök klasör sayısı | 43 | 44 (yeni ana klasör) |
| Yeni yapıdaki belge | — | **182** |

Taşıma geri alınabilir: hiçbir dosya silinmedi, yalnızca üst klasör değişti.

---

## Yapı

**[TEZ 428 — ANA ÇALIŞMA](https://drive.google.com/drive/folders/1tMdz4fm5BPC9pWSWK0WL6ANtm5DETvy1)**

| Klasör | İçerik | Dosya |
|---|---|---|
| **[00_GÜNCEL](https://drive.google.com/drive/folders/1MwE53UUQfyhfxg2IxCl1skhZVZjBP0xW)** | Tez 428 (Docs + MD), çerçeve v6.0 (MD/PDF/DOCX), çerçeve Docs, envanter | **7** |
| **[01_KATKI_NOTLARI](https://drive.google.com/drive/folders/1KSvnlXjoacL58k39awRRGOFzlnPQ1iwp)** | Teze doğrudan giren notlar: Hânî, emân, fetk, sayılar, Kûfe, rub', Ebû Sümâme, mehdî, idarî isnat | **16** |
| **[02_BASKI_DENETIMI](https://drive.google.com/drive/folders/1K4z7NMhfI56UnJhSPgvus3fC5iwvosLx)** | Neşir/tabaka denetimleri: Semâvî, Hadaik, Emâlî, Mahmûdî, İklil, İbn Tâvûs, İbn Sa'd | **12** |
| **[03_KURAM_YONTEM](https://drive.google.com/drive/folders/1_0cTnyy_l3rQaEotKHMom1kAmzfmP3Ok)** | Asch/Granovetter/Kuran künyeleri, katman kuralları, 1.4 etiketli taslak | **4** |
| **[04_SUREC_DENETIM](https://drive.google.com/drive/folders/1jpoS2H6M0UhtOrk8nUAso1_emOBfD_bc)** | Düzeltme kayıtları, 107. tur, revizyon planı, iç hakem, dipnot envanteri, R2 dizini | **10** |
| **[99_ARSIV — TEZ SÜRÜMLERİ 42–427](https://drive.google.com/drive/folders/1PQOHr_GxgjpqsxnfXuCubNi8eXQ9Qr98)** | Tüm eski sürümler; **428 burada değil** | **129** |
| **[KAYNAK ARŞİVİ](https://drive.google.com/drive/folders/1nIZg6vdjRF5HmGvXNIjm4f78X_UqHEmG)** | Çevrimiçi tarama raporları (108. tur + PDF + MD), Kûfe–Kerbelâ yanıt derlemeleri | **4** |

---

## Değişen kararlar

**1. İki mükerrer belge çöpe atıldı.** Kökteki `Tez426_idari_isnat_mehdi_arastirma_notu.md` ve `Tez426_mehdi_kaynak_denetimi.md`, çalışma alanındaki sürümlerin aynısıydı; tek kopya `01_KATKI_NOTLARI`'nda bırakıldı. Aynı şekilde yüklediğim `Kufe-Kerbela_Asistan_Yanitlari_Arsivi.md` (kopya) çöpe gitti — asıl Docs `KAYNAK ARŞİVİ`'nde.

**2. Tez 428'in iki biçimi yan yana duruyor.** `Biat Ayrımı İşlenmiş Tez 428` (Docs, güncel) ve `Biat_Ayrimi_Islenmis_Tez_428.md` (592 KB kaynak). İkincisi çerçevenin atıf yaptığı metin olduğu için bilinçli olarak saklandı.

**3. `TEZ` klasörü yerinde bırakıldı.** Kaynak külliyatı (Türkçe/Arapça/Farsça kitaplar, 74 dosya) ana çalışma ağacının **dışında** duruyor — külliyat ile tez üretimi ayrı şeyler. Yeni `KAYNAK ARŞİVİ` yalnızca **tarama ve görüntü** belgelerini taşır.

---

## Yapılmayanlar — bilinçli

| Belge | Neden |
|---|---|
| `kaynakca/` **670 görüntü, 109 MB** | Tek tek yüklemek 670 çağrı; 100 MB sınırı riski. Arşiv olarak (zip) yüklenebilir |
| `degoje_txt/` **122 dosya, 105 MB** | Aynı gerekçe |
| `scratch_iiif/` **26 dosya, 14 MB** | Aynı gerekçe; 26 çağrıyla yüklenebilir |
| 17 öncelik-1 notun **4'ü** | Çerçeve §4.6 metnine gömülü; ayrı dosya yok |
| R2 kayıt 30–35, Tez 419 seti | Arşiv değeri var, güncel işe girmiyor; `04_SUREC_DENETIM`'e eklenebilir |

---

## Sıradaki iki iş

1. **Kûfe–Kerbelâ arşivindeki `Kufe-Kerbela_Asistan_Yanitlari_Arsivi.md`** çöpten çıkarılıp asıl Docs ile karşılaştırılmalı mı — yoksa yeni bir kaynak mı?
2. **`kaynakca/` tek zip** hâlinde `KAYNAK ARŞİVİ`'ne yüklenmeli mi? (109 MB → parçalı yükleme gerekebilir.)
