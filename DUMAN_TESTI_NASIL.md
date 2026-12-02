# Duman testi — bu ortamda nasıl koşulur

**Kısa cevap: evet, koşulabiliyor — ama `xvfb` ile değil.** Xvfb bir *sanal ekran* yaratır; buna yalnızca **görünür penceresi olan** tarayıcılar ihtiyaç duyar. Headless Chromium ekran çizmez, bu yüzden Xvfb'ye hiç gerek kalmaz.

## Ortamın gerçeği (ölçüldü)

| Bileşen | Durum |
|---|---|
| `Xvfb` / `xvfb-run` | ❌ yok |
| `chromium` / `chrome` / `firefox` (sistem) | ❌ yok |
| `/dev/dri` (GPU) | ❌ yok — yazılım render |
| `node` | ✅ v20.20.2 |
| `npm` erişimi | ✅ var |
| Playwright + Chromium | ✅ **kuruldu ve çalıştı** |

Yani "atlandı" notunun sebebi ortamın *yetersizliği* değil, **yanlış araç seçimi**: `xvfb-run` aranmış, bulunamamış, test atlanmış. Oysa headless yeterliydi.

## Kanıt (bu turda koşuldu)

```
GECTI  HTTP 200             status 200
GECTI  sayfa yuklendi       complete
GECTI  baslik var           Duman Testi Hedefi
GECTI  icerik var           66 karakter
GECTI  metin: "headless"    1 eslesme
GECTI  JS hatasi yok        0
GECTI  konsol hatasi yok    0
GECTI  basarisiz istek yok  0
GECTI  yatay tasma yok      0px
GECTI  ekran goruntusu      shots/sunucu.png
SONUC: 10/10 gecti  ·  cikis 0
```

Negatif kontrol de yapıldı — kasten bozuk sayfada test **gerçekten kırmızıya döndü**:

```
KALDI  baslik dolu          title bos
KALDI  govde bos degil      icerik cok az: 0
KALDI  JS hatasi yok        kasten atilan hata
KALDI  yatay tasma yok      tasma 1120px
SONUC: 3/7 gecti  ·  cikis 1
```

## Kurulum (tek sefer)

```bash
cd ~ && mkdir -p duman_testi && cd duman_testi
npm init -y
npm install playwright
npx playwright install chromium --with-deps     # ~126 MB
```

> `--with-deps` sudo ister; bu ortamda root var. Yoksa sistem kütüphaneleri eksik kalır ve Chromium açılmaz.

## Kullanım

```bash
node smoke.mjs <url> [--shot dosya.png] [--grep "metin"] [--wait ms] [--timeout ms]
```

Örnekler:

```bash
node smoke.mjs http://127.0.0.1:8765/ --grep "Giris" --shot shots/giris.png
node smoke.mjs file:///home/user/sayfa.html          # yerel dosya da olur
node smoke.mjs https://site.example/ --timeout 60000 # yavas siteler
```

Çıkış kodu `0` = hepsi geçti, `1` = en az bir test kaldı. **CI'da doğrudan kullanılabilir.**

Ürettiği kontroller:

1. HTTP 200
2. `readyState=complete`
3. `<title>` dolu
4. gövde metni ≥ 30 krkt
5. `--grep` verilmişse metin eşleşmesi
6. `pageerror` yok
7. konsol `error` yok
8. başarısız istek yok (favicon hariç)
9. yatay taşma yok
10. tam sayfa ekran görüntüsü

`sonuc.json` her koşuda yazılır — CI artefaktı olarak saklanabilir.

## Arka planda çalıştırma

İki yolu var, ikisi de bu turda denendi:

**a) `start_process` ile (uzun süren testler):**

```
start_process(command="node yavas.mjs", name="Duman testi", cwd="~/duman_testi")
```

Test 20 sn sürdü, biz bu arada tez kontrolü yaptık, sonra `get_process_output(wait_for="exit")` ile sonucu okuduk:

```
[bg] adim 1/4 ... [bg] adim 4/4 ... [bg] BITTI — hata: 0
```

**b) Kabuk içinde `&` ile (kısa testler):**

```bash
node smoke.mjs http://127.0.0.1:8765/ > /tmp/duman.log 2>&1 &
tail -f /tmp/duman.log
```

> ⚠️ Arka plan süreci **bu turda** yaşar. Tur bitince ortam sıfırlanır; `node_modules`, `~/.cache/ms-playwright` ve süreçler kaybolur. Kalıcı olan yalnız `/home/user` altındaki **kaynak dosyalar** (`smoke.mjs`, `sonuc.json`, `shots/`). Yani her yeni turda `npm install playwright` + `npx playwright install chromium` **tekrar** gerekir (≈30 sn).

## Sınırlar — dürüst liste

| Sınır | Sebep | Çözüm |
|---|---|---|
| Gerçek tarayıcı **penceresi** yok | X yok | Gerekmiyor; headless yeterli |
| GPU hızlandırma yok | `/dev/dri` yok | Yazılım render; yavaş ama doğru |
| **PDF görüntüleme** testi | Headless'ta PDF eklentisi yok, dosya **indirilir** | PDF'i `pypdf` ile ayrı doğrula (aşağıda) |
| Video/ses autoplay | Codec + politika | Ayrı test gerekir |
| Görsel **regresyon** (piksel farkı) | Karşılaştırma yok | `pixelmatch` eklenebilir |
| Native masaüstü uygulaması | X/GTK yok | Bu ortamda mümkün değil |

**PDF kontrolü ayrı bir araçla** (bu turda koşuldu):

```
sayfa: 144
ilk sayfa: 3884 krkt — okunabilir: True
meta baslik: Tez 428 — Kur'an kissalari, grup dinamikleri ve Kufe olaylari
```

## Öneri: "atlandı" yerine "şu araçla koşuldu"

Duman testi satırını şöyle yazmak, atlamaktan her zaman daha iyidir:

> **6) Duman testi 2 — ✅ koşuldu.** Headless Chromium (Playwright); 10/10 geçti, 0 JS hatası, 0 başarısız istek, 0 yatay taşma. Ekran görüntüsü: `shots/sunucu.png`. Xvfb gerekmedi (headless ekran çizmez).
