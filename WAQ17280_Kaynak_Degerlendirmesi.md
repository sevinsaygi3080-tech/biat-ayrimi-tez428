# WAQ17280 — Internet Archive taraması kaynak olarak faydalı mı?

**Kısa cevap: Evet — ve sanılandan daha faydalı. Çünkü bu tarama, tezin kullandığı baskının kendisi; ve açıldığı anda çerçevede bir hata buldu.**

Değerlendirme tarihi: 10 Ekim 2026 · Karşılaştırma: çerçeve v6.3 → v6.4

---

## 1. Künye: birebir aynı baskı

| | Tezin bibliyografyası | WAQ17280 (trm01p künye sayfası) |
|---|---|---|
| Eser | Taberî, *Târîhu'r-rusül ve'l-mülûk* | ذخائر العرب — تاريخ الرسل والملوك |
| Tahkik | Muhammed Ebü'l-Fazl İbrâhim | تحقيق محمد أبو الفضل إبراهيم |
| Yayınevi | Dâru'l-Maârif, Mısır | دار المعارف — القاهرة |
| Baskı | 2. baskı, 1387/1967 | الطبعة الثانية (معدلة ومنقحة) — ۱۳۸۷ / ۱۹۶۷ |

**Sonuç: bu bir "başka baskı" değil, aynı baskı.** Yani tezdeki bütün Taberî sayfa göndermeleri bu taramadan **doğrudan** teyit edilebilir — ikinci bir neşre çeviri yapmaya gerek yok.

**Cilt yapısı:** trm00 (küçük) + trm01p (mukaddime) + trm01–trm11 = 12 cilt. **Cilt 5 = trm05.** Her ciltte djvu.txt, jp2 zip, pdf ve epub var; 300 ppi; tesseract 5.3 Arapça OCR.

---

## 2. Sayfa eşlemesi — dikkat, ilk tahmin yanlıştı

Internet Archive'ın `trm05_page_numbers.json` dosyası "yaprak → basılı sayfa" eşlemesini veriyor ama **confidence 49** (yani güvenilmez). İlk okuma "basılı = yaprak + 6" dedi. **Yanlış.**

**Görüntüler tek tek açılarak doğrulanan gerçek eşleme:**

| Yaprak (jp2) | Basılı sayfa |
|---|---|
| trm05_0360 | 361 |
| trm05_0361 | 362 |
| trm05_0364 | 365 |
| trm05_0366 | 367 |
| trm05_0367 | 368 |
| trm05_0368 | 369 |
| trm05_0370 | 371 |

> **Kural: basılı sayfa = yaprak + 1.** Yedi ayrı noktada doğrulandı.

**Dosya adresi deseni (çalışan yol):**
```
https://archive.org/download/WAQ17280/trm05_jp2.zip/trm05_jp2%2Ftrm05_0365.jp2
```
Bu URL doğrudan .jp2 indirir; Pillow açar, PNG'ye çevirir. BookReader ve fulltext API'leri çalışmıyor — kullanmayın.

---

## 3. Metin katmanı (djvu.txt) — kullanılır, ama tek başına yeterli değil

`https://dn760007.eu.archive.org/0/items/WAQ17280/trm05_djvu.txt` (1,6 MB) indirilebiliyor ve genel olarak faydalı. **Ama OCR kalitesi düşük:** kelimeler sık bozuluyor, sayfa numaraları metne karışmıyor (ayırıcı yok).

**Somut örnek — bu turda tuzağa düşürdü:** `ثمانية عشر ألف` (on sekiz bin) araması **hiç sonuç vermedi**; oysa V, 368'te bu ifade açıkça yazılı. Aynı şekilde `تسعة نفر` de bulunamıyor — ama bu kez **gerçekten yok**.

> **Altın kural: djvu.txt'de negatif sonuç, "metinde yok" demek değildir. Negatif hüküm yalnız görüntüyle birlikte verilir.**

---

## 4. Taramanın hemen bulduğu hata: "dokuz kişi"

Bu tarama açılır açılmaz, çerçevede **dört yerde** geçen bir iddia çöktü:

> ~~"Hânî … yanında yalnızca **dokuz kişi** olduğunu söyler" (V, 365)~~

**V, 365 yaprağı (trm05_0364) açıldı.** Sayfada diyalog **aynen** var:

> `يا بن أخي، إني والله لهذا الرجل لخائف، فما ترى؟`
> `أي عم، والله ما أتخوّف عليك شيئًا، ولم تجعل على نفسك سبيلًا وأنت بريء`

**Sayı yok.** Ne dokuz, ne başka bir sayı.

**Sayı başka yerde ve başka kipte:** V, 368'de (trm05_0367), Hânî sarayda Şüreyh'e seslenirken:

> `إن دخل عليّ عشرة نفر أنقذوني` — **"Yanıma on kişi girse beni kurtarırlar."**

Yani üç hata birden:
1. **Sayı uydurma** — metinde "dokuz" yok, olan sayı **on**.
2. **Yer yanlış** — V, 365 değil **V, 368**.
3. **Anlam ters** — bu bir *mevcut refakat* değil, bir *kurtarılma eşiği*. Yani "kalabalık yok" değil, "kalabalığın yetmesi için gereken eşik bile gelmedi".

**Dördüncü hata, aynı sahnede:** çerçeve bu sahnenin "yalnız Taberî'de" olduğunu söylüyordu. **Yanlış.** *el-İrşâd* II, 47 aynı diyaloğu birebir veriyor. Tek tanıklı olan sahne değil, **sayıdır**.

---

## 5. Taramanın doğruladığı şeyler (bunlar sağlam çıktı)

Aynı turda çerçevenin şu iddiaları **görüntüden** teyit edildi:

| İddia | Sayfa | Durum |
|---|---|---|
| Şüreyh'in "içeri gir, bak, sonra çık ve sağ olduğunu bildir" emri | V, 367 | ✅ birebir |
| Hânî'nin hapiste feryadı (`يا آل مذحج…`) | V, 367 | ✅ birebir |
| İsnad: **Ebû Mihnef ← Sa'kab b. Zuhayr ← Abdurrahman b. Şüreyh ← İsmâil b. Talha** | V, 367 | ✅ birebir, **kalın harflerle** |
| "18.000 biat + evlerde 4.000 adam" | V, 368 | ✅ aynı cümlede |
| "Dört bin ile çıktık, saraya üç yüz olarak vardık" | V, 369 | ✅ birebir |
| "30 şurta + 20 eşraf" | V, 369 | ✅ birebir |
| Müslim'in yanında **30 kişi** kalması | V, 371 | ✅ birebir |
| Hânî'nin rehin + yemin teklifi ve valinin reddi | V, 366 | ✅ birebir |

**Yani §4.6.3a'nın isnad haritası ve §4.6.4'ün sayı tablosu ayakta.** Tarama bunları çürütmüyor, **sağlamlaştırıyor**.

---

## 6. Verdict

| Soru | Cevap |
|---|---|
| Tezin kullandığı baskı mı? | **Evet, birebir** — Dâru'l-Maârif, 2. bsk., 1387/1967, tahkik Ebü'l-Fazl İbrâhim |
| Sayfa göndermeleri tutuyor mu? | **Evet** — ama `page_numbers.json`'a güvenmeyin; **basılı = yaprak + 1** |
| Kaynak olarak faydalı mı? | **Evet.** Ücretsiz, tam 12 cilt, doğrudan jp2 erişimi |
| Tek başına yeterli mi? | **Hayır** — görüntü şart. OCR negatifleri yanıltıcı |
| Ne kazandırdı? | **Bir hata buldu** (dokuz → on) ve **bir hatayı önledi** (kardeş notu yanlışlıkla "düzeltmekten" döndürdü) |
| Tezde ne değişmeli? | Çerçeve **v6.4**: §4.4 Anlatı, §4.4b-3, §4.4h, §7.5a tablosu, "Kaynak durumu" başlığı — ve Kayıt **14** |

**Pratik öneri:** Bu item'i (WAQ17280) tezin kaynakça/erişim notuna ekleyin. Tezdeki her Taberî sayfa göndermesi artık **tek tıkla görüntüyle doğrulanabilir** durumda; bu, hakem karşısında en güçlü savunma.

---

## 7. Erişim notu (teknik)

```
Künye/cilt listesi : https://archive.org/details/WAQ17280
Tam metin (cilt 5) : https://dn760007.eu.archive.org/0/items/WAQ17280/trm05_djvu.txt
Sayfa görüntüsü    : https://archive.org/download/WAQ17280/trm05_jp2.zip/trm05_jp2%2Ftrm05_0364.jp2
                     (trm05_0364 = basılı s. 365)
Çalışmayan yollar  : /fulltext/inside.php?…  ·  BookReader/BookReaderImages.php?…
```

Sayfa görüntüleri bu çalışma için `/home/user/` altına PNG olarak kaydedildi:
`trm05_0359.png` … `trm05_0370.png` (basılı 360–371), ayrıca `trm05_0364_crop.png` ve `trm05_0368_alt.png`.
