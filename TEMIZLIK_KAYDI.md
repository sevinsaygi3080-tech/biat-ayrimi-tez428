# Temizlik Kaydı — 23 Kasım 2026

**Kural:** bir dosya silinmeden önce **Drive'da kopyası olduğu doğrulanır**.

---

## Sonuç

| | Önce | Sonra |
|---|---|---|
| Çalışma alanı | **339 MB** | **23 MB** |
| Dosya sayısı | 1.300+ | **150** |
| Küçülme | | **%93** |

---

## Drive'a taşınıp yerelden silinenler

| Ne | Dosya | Boyut | Drive'daki yeri |
|---|---|---|---|
| `kaynakca/` | 670 | 109 MB | `kaynakca — 31 paket` (31 zip, 82 MB) |
| `degoje_txt/` | 118 | 105 MB | `degoje_txt — 1 paket` (7 zip, 61 MB) |
| `scratch_iiif/` | 26 | 14 MB | `scratch_iiif — 1 paket` (1 zip, 12,7 MB) |
| `qa_v423_v34/` | 4 | 0,8 MB | `qa_v423_v34 — 1 paket` (1 zip, 0,8 MB) |
| **Kök dağınık görüntüler** | **311** | **46 MB** | **`kok_arsiv — 8 paket`** |
| **TOPLAM** | **1.129** | **175 MB** | **48 paket** |

Kök dağınık görüntüler: Mes'ûdî Mürûc (140), Fütûh (35), sınıflandırılmamış (70), 003-004 (10), 000944 (19), Paris (9), Alexandrina (26), BBib (2).

---

## Yerelden silinen, Drive'da zaten olanlar

| Ne | Boyut | Neden |
|---|---|---|
| `Tez419_yedek_*.zip` (33 zip) | 24 MB | Drive'da `Tez419_Çalışma_Yedekleri` klasörü |
| `scratch_pdf/*.png` (69) | 11 MB | Dönüştürücü denemelerinin artığı; `.py` betikleri duruyor |
| `Drive_Duzeni_Kuruldu.pdf/.docx` | 89 KB | md'den yeniden üretilir, md Drive'da |
| `ARSIV_DEVIR_NOTU.pdf/.docx` | 87 KB | Aynı |
| `003-004_0087_download`, `futuh_5_6_0215_raw` | ~1 MB | Uzantısız indirme artıkları; asılları paketlerde |

---

## DOKUNULMADI

| Ne | Neden |
|---|---|
| **71 markdown** — 62 not + teslimler + 9 yönetim belgesi | Metin kaynağı, tek kopya |
| `Tez426_*.pdf/.docx` | Çerçevenin teslim biçimleri |
| `uploads/` (6,4 MB) | Kullanıcının bıraktığı tez sürümleri |
| `scratch_pdf/*.py`, `r2_audit2.py` | Dönüştürücüler ve denetim betikleri |
| `arsiv_paketle.sh` | Paketleri yeniden üretir |
| `google_drive/` (8 MB) | Eski tez ihracı kopyaları |

---

## Uyarı

`kaynakca/`, `degoje_txt/`, `scratch_iiif/`, `qa_v423_v34/` ve kök görüntülerin **artık tek kopyası Drive'da**.
Yerelde yeniden gerekiyorsa Drive'daki zip'ler indirilip açılmalı. `arsiv_paketle.sh` bu klasörleri bulamaz — sessizce atlar.

---

## Tekrar kontrolü (tez488-arsiv-kontrol dalı)

Kural aynı: silinmeden önce aynı içerikli bir kopyanın depoda kaldığı doğrulandı.

| Silinen | Kalan kopya | Not |
|---|---|---|
| `_YEDEK_426_v78.md` | `_YEDEK_426_v79.md` (md5 aynı) | Hiçbir dosya bu yolu göstermiyor |
| `_YEDEK_426_v80.md` | `Tez426_Kuran_Kissalari_…_Cerceve.md` (md5 aynı) | Hiçbir dosya bu yolu göstermiyor |

**Bilinçli olarak silinmeyenler:**
- `DIPNOT_HARITASI_428.md` ve `Tez428_duzeltme_kayitlari.md` kökteki kopyaları; `teslim/` içindeki aynı dosyalara bağlı değil, `README`, `ARSIV_DEVIR_NOTU.md` ve `TEZ436_INCELEME_RAPORU.md` kök yolunu gösteriyor.
- `uploads/` (kullanıcı bırakmaları; yukarıdaki "DOKUNULMADI" kuralı).
- `duman_testi/shots/` içindeki üç özdeş ekran görüntüsü (klasörün kendi betikleri referans verebilir; ayrıca incelenmeli).

## Takip 9 — repo hijyeni (tez488-arsiv-kontrol)
Kural: silinmeden önce Drive'da aynı içerikli kopya md5 ile doğrulanır.

| Silinen | Drive kopyası (md5) | Repo atfı |
|---|---|---|
| `_YEDEK_426_v74.md` | `Tez426_Cerceve_SUPERSEDED_v7.4.md` (45a9234a…) | yok |
| `_YEDEK_426_v75.md` | `Tez426_Cerceve_v7.5_SUPERSEDED.md` (6f7b8252…) | `ARSIV_DEVIR_NOTU.md`, `ARSIV_DEVIR_NOTU_v6.md`, `Tez426_duzeltme_kayitlari.md` yönlendirildi |
| `_YEDEK_426_v76.md` | `Tez426_v7.7_SUPERSEDED.md` (4e999937…) | yok |
| `_YEDEK_426_v77.md` | `Tez426_v7.8_SUPERSEDED.md` (8418c3bd…) | yok |

- Drive sürüm adları repo numarasıyla kayık (repo v76 = Drive "v7.7"). Eşleme md5 ile yapıldı.
- Geri alma: `git show 3cf3c31:_YEDEK_426_vNN.md`.
- Silinmedi: `Yukleme_Kuyrugu.md` ve iki `.diff`. Drive'da kopyaları yok.
