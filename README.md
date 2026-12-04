# Biat Ayrımı İşlenmiş Tez 428 — çalışma deposu

Kerbelâ öncesi Kûfe olaylarını, **biat / davet / teslim** ayrımı üzerinden inceleyen bir
tez metninin kaynak denetimi, düzeltme kayıtları ve teslim üretimi.

> **Bu depo bir "tez sürümü" deposu değil, bir "düzeltme izi" deposudur.**
> Her metinsel müdahale numaralı bir kayda (K1, K2, …) bağlanır; kaynağı, gerekçesi ve
> sınırı yazılmadan hiçbir cümle değiştirilmez.

---

## Güncel durum

| | |
|---|---|
| **Sürüm** | v9.15 |
| **Ana metin** | `teslim/Biat Ayrımı İşlenmiş Tez 428.md` — 774.803 B |
| **Dipnot** | **345** (sıralı; yetim yok, tanımsız yok) |
| **PDF** | `teslim/Tez428_v9.15.pdf` — 153 sayfa, 719.482 B |
| **DOCX** | `teslim/Tez428_v9.15.docx` — 358.713 B |
| **Düzeltme kaydı** | **K1–K51** — `Tez428_duzeltme_kayitlari.md` |
| **Son doğrulama** | 2 Aralık 2026, `lib.eshia.ir` elektronik metni (İbn A'sem, *el-Fütûh* C. V) |

**Bütünlük:**

```
sha256  95e0848f…  Tez428_v9.15.pdf
sha256  bcf9af39…  Tez428_v9.15.docx
```

---

## Yöntem — dört kural

Bu depodaki her değişiklik şu dört kurala tabidir:

1. **Kaynağa sadakat.** Okunmayan sayfa "okunmadı" diye işaretlenir. Kaynakta olmayan
   bir cümle, "muhtemelen vardır" gerekçesiyle metne girmez.
2. **Katman ayrımı.** Elektronik metin ≠ basılı neşir ≠ yazma nüsha. Bu üçü
   birbirine eşitlenmeden önce farkı yazılır.
3. **Doğrulama ≠ örtüşme.** İki kaynağın aynı rakamı vermesi, iki bağımsız tanığın
   örtüşmesi demek değildir. Neşir notu okunmadan "bağımsız kaynak" iddia edilemez.
4. **Geri alınabilirlik.** Yanlış bir hük verildiğinde, düzeltme **tezin içine de**
   yazılır; hata gizlenmez. (Bkz. K45: geri alınan bir emân hükmü.)

---

## Depo yapısı

```
.
├── teslim/                        ← teslim edilen sürüm (md + PDF + DOCX)
│   ├── Biat Ayrımı İşlenmiş Tez 428.md
│   ├── Tez428_v9.15.pdf
│   ├── Tez428_v9.15.docx
│   ├── Tez428_duzeltme_kayitlari.md     ← K1–K45
│   └── DIPNOT_HARITASI_428.md           ← dipnot → sayfa haritası
│
├── uploads/                       ← ham kaynak sürümleri (428 / 436 / 467)
├── build_pdf.py                   ← md → PDF (Arapça bidi + tablo yerleşimi)
├── build_docx.py                  ← md → DOCX (RTL run'ları, tablo)
│
├── taberi_V_yeni/  (git dışı)     ← Taberî C. V yaprak görüntüleri, 173 dosya
├── taberi_V_tarama/ (git dışı)    ← OCR tarama çıktıları
│
├── duman_testi/                   ← Playwright duman testi (10 kontrol)
├── Tez436_INCELEME_RAPORU.md      ← paralel dal incelemesi
└── TEZ436_…                       ← karşılaştırma notları
```

---

## Metin üretimi

PDF ve DOCX, markdown'dan **yeniden üretilir** — elle düzenlenmez.

```bash
pip install reportlab arabic_reshaper python-bidi python-docx pypdf fonttools pymupdf

python3 build_pdf.py  "teslim/Biat Ayrımı İşlenmiş Tez 428.md" teslim/Tez428_v9.15.pdf
python3 build_docx.py "teslim/Biat Ayrımı İşlenmiş Tez 428.md" teslim/Tez428_v9.15.docx
```

### Arapça dizgi hakkında (bu deponun en kırılgan yeri)

ReportLab sürüm 5.1, `Paragraph` içinde **kendi bidi'sini uygulamıyor**. Bu yüzden:

- **Tablo hücresi:** içerik mantıksal satırlara bölünür → her satır
  `get_display(reshape(…))` ile görünüm sırasına çevrilir → `<br/>` ile birleştirilir.
  Satır sarma yapılırsa sıra bozulur.
- **Uzun Arapça paragraf:** aynı yöntem; `wordWrap="RTL"` **kullanılmaz** (çift bidi).
- **Satır içi kod:** Arapça + Latin karışıksa span'ın **tamamı** tek blok olarak bidi edilir;
  parça parça edilirse kelime sırası ters döner.

Bu üç kural, üç ayrı üretim hatasının düzeltilmesiyle bulundu — değiştirmeden önce
PDF'i görüntü olarak doğrulayın.

---

## Dipnot disiplini

```
338 dipnot · sıralı · yetim [] · tanımsız []
```

Her üretimden sonra şu denetim koşar:

```python
import io, re
s = io.open("teslim/Biat Ayrımı İşlenmiş Tez 428.md", encoding="utf-8").read()
n = [int(x) for x in re.findall(r'^\[\^(\d+)\]:', s, re.M)]
d, r = set(map(str, n)), set(re.findall(r'\[\^(\d+)\](?!:)', s))
assert n == list(range(1, len(n) + 1)), "numaralar sıralı değil"
assert not (d - r), "yetim dipnot"
assert not (r - d), "tanımsız atıf"
```

---

## Bilinen sınırlar

| Sınır | Durum |
|---|---|
| Basılı neşir (Şîrî 1991 Beyrut) **görüntüsü** | ❌ İncelenmedi — tezin kendi standardına göre en büyük eksik |
| Taberî C. V, s. 398–399 | ❌ Okunmadı |
| İbn A'sem C. V, s. 45–52 | ❌ Okunmadı |
| Farsça tercümenin bağımsız nüshası | ❌ İncelenmedi |
| Arapça yazma nüshalar | ❌ İncelenmedi |

**Statü:** Ana metin, **elektronik sunum** düzeyinde doğrulanmıştır. Basılı nüsha ile
birebir aynı olduğu **kanıtlanmamıştır** — depo bunu gizlemez, her teslimde yazar.

---

## Kaynaklar

| Kısaltma | Kaynak |
|---|---|
| **[B]** | Taberî, *Târîhu't-Taberî*, C. V — `lib.eshia.ir/40077/5/…` |
| **[G]** | İbn A'sem, *el-Fütûh*, C. V — `lib.eshia.ir/40046/5/…` |
| **[C]** | Belâzürî, *Ensâbü'l-eşrâf* — paralel dal |
| **436 / 467** | Aynı tezin paralel çalışma dalları |

Arapça alıntılar harekeli, `> \`…\`` bloğunda ve sayfa numaralı verilir.
