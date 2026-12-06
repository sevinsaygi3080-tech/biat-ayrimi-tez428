# Kaynak Arşivi — Devir Notu

**Durum: KAPANDI.** 1.129 dosya, 175 MB, Drive'a taşındı.

---

## Sonuç

| Grup | Paket | Dosya | Boyut | Drive klasörü |
|---|---|---|---|---|
| `kaynakca` | 31 | 669 | 82 MB | `kaynakca — 31 paket` ✅ |
| `degoje_txt` | 7 | 118 | 61 MB | `degoje_txt — 1 paket` ✅ |
| `scratch_iiif` | 1 | 26 | 12,7 MB | `scratch_iiif — 1 paket` ✅ |
| `qa_v423_v34` | 1 | 4 | 0,8 MB | `qa_v423_v34 — 1 paket` ✅ |
| **kök görüntüler** | **8** | **311** | **46 MB** | `kok_arsiv — 8 paket` ✅ |
| **TOPLAM** | **48** | **1.129** | **203 MB** | |

---

## Yapı

```
TEZ 428 — ANA ÇALIŞMA / KAYNAK ARŞİVİ /
├── kaynakca — 31 paket        ✅ + TUM_PAKET_ICINDEKILERI.md (21 KB)
├── degoje_txt — 1 paket       ✅ 7 zip
├── scratch_iiif — 1 paket     ✅
├── qa_v423_v34 — 1 paket      ✅
└── kok_arsiv — 8 paket        ✅ + KOK_ARSIV_ICINDEKILERI.md
```

**Arama kuralı:** dosya adı = sayfa numarası. `tabariV_pdf365.png` → Taberî c. V, s. 365.
Hangi dosyanın hangi pakette olduğu iki dizin belgesinde: `TUM_PAKET_ICINDEKILERI.md` (834 dosya) + `KOK_ARSIV_ICINDEKILERI.md` (311 dosya).

---

## Ölçülen yükleme tavanı

| Tur | Yüklenen | Kesildiği yer |
|---|---|---|
| 1 | 13,3 MB / 1 paket | 2. dosyada |
| 2 | 82 MB / 31 paket | 32. dosyada |
| 3 | 61 MB / 7 paket | 8. dosyada |
| 4 | 14 MB / 2 paket | kesilmedi |
| 5 | 46 MB / 8 paket + 1 | kesilmedi |

Tavan hacimle değil **eşzamanlı istek/zamanlama** ile ilgili. Güvenli hedef: **parti başına 60–80 MB**.

---

## Temizlik

Yükleme tamamlandıktan **sonra** yerel dosyalar silindi. Ayrıntı: `TEMIZLIK_KAYDI.md`.

**Çalışma alanı: 339 MB → 23 MB (%93).**

> **Uyarı:** arşivin artık tek kopyası Drive'da. Yerelde yeniden gerekiyorsa zip'ler indirilmeli. `arsiv_paketle.sh` bu klasörleri bulamaz, sessizce atlar.

---

## Sıradaki iş

Arşiv kapandı. Tez işine dönüş:

1. ~~**§1.5 ↔ çerçeve §4.6 çelişki denetimi**~~ — **YAPILDI.** Tez §1.5 temiz; hata çerçevede. §4.6.1, §4.6.3, §4.6.3a, §4.6.4, §4.12, §7.5a hepsi denetlendi ve düzeltildi. **§4.6 tamamen kapandı.**
2. ~~**Kayıt 12**~~ — **YAZILDI.**
3. ~~**Kayıt 13**~~ — **YAZILDI** (Belâzürî elli, Şüreyh işlevi, Dîneverî).
4. ~~**`04_SUREC_DENETIM` güncelliği**~~ — **YAPILDI.** `Tez428_duzeltme_kayitlari.md` içindeki Kayıt 6 (yanlış II, 44) düzeltildi, Kayıt 8 güçlendirildi, **Kayıt 12** eklendi. Eski dosya `99_ARSIV`'e.
5. **Envanter güncelliği** — **YAPILDI.** Madde 1.1/1.2 düzeltildi, `00_GÜNCEL`'e yüklendi.
6. `02_BASKI_DENETIMI` — **sıradaki** (12 notun güncelliği)

### v6.3 durumu

Çerçeve: **35 sayfa**, md/pdf/docx `00_GÜNCEL`'de. v6.0–v6.2 üçer dosya `99_ARSIV`'de (`_SUPERSEDED`).

### Hatanın kökü — kısa

`Tez428_duzeltme_kayitlari.md` **Kayıt 6**, “*el-İrşâd* II, 44'ün Arapça metni okundu, Müfîd Ebû Mihnef'i adıyla anıyor” diyordu. **O sayfa açılmamıştı** — II, 44 İbn Ziyâd'ın hutbesi. Alıntı Taberî V, 367'ye aitti. Hata bir **düzeltme kaydına** yazılmış, oradan çerçeveye taşınmış.

Aynı dosyanın kendi kuralı vardı: *“bir atıf yazılmadan önce o atfın geçtiği sayfanın görüntüsü açılır.”* Kural tutmadı. Ve doğru cevap **zaten kardeş notlarda yazılıydı** (`Yuzbin_Kilic_Defter` §3: “yaklaşık 50”).

### Kayıt 13 — aynı turda ikinci denetim

**Bulgu:** §4.6.1'in “fark” maddelerinden **üçü daha** yanlıştı:

- **Belâzürî “beş kişi”** → doğrusu **elli** (خمسين). Ayrıca Hânî “yaralanmıyor”, **boynu vuruluyor**.
- **Şüreyh “içeri girin”** → doğrusu **Şüreyh içeri giriyor**. İkinci tekil emirler (`edhul, unzur, uhruc, a'lim`) ona veriliyor; ikisinde de aynı.
- **“Müfîd'in onur gerekçesi”** → Taberî V, 366'da **birebir var**.

**Ortak kök:** Üçü de **daha önce doğru yazılmış** bilgiyi bozuyor. `Tez426_Yuzbin_Kilic_Defter` §3 zaten “~50” diyordu.

**Tez etkisi: yok.** Tez 428'de “beş kişi” → 0, “içeri girin” → 0, “elli kişilik” → 7 (doğru). Üç hata da yalnız çerçevede.

### Kayıt 12'nin özeti

**Bulgu:** Çerçeve, Müfîd'i “dört kaynağın bağımsız olmadığının kanıtı” yaparken iki hata taşıyordu:

- *el-İrşâd* **II, 44** Hânî sahnesi değil (İbn Ziyâd'ın hutbesi). Hânî sahnesi **II, 47–49**.
- “Müfîd'in farkı” diye sayılan iki madde **Taberî'de de birebir var** (V, 366). Yani fark yok.

**Daha önemlisi:** Hânî sahnesinin çarpıcı cümleleri (teslim teklifi, “misafirimi öldürtür müyüm”, onur reddi) **isnadsızdır**. Taberî yalnız V, 367 ve V, 369'da zincir veriyor.

**Sonuç:** “Müfîd Ebû Mihnef'i anıyor → bağımlılık kanıtlandı” zinciri kırıldı. Yerine: “Taberî'nin iki isnadı havzayı gösteriyor; Müfîd'in metni **birebir aynı cümlelerle** o havuzdan geliyor — bağımlılık **dolaylı** kanıtlanıyor.”

---

## v6.4 durumu (10 Ekim 2026 — WAQ17280 denetimi)

**Tetikleyici:** Kullanıcı, tezin kullandığı Taberî baskısının Internet Archive taramasını (WAQ17280) verdi ve "kaynak olarak faydalı mı" diye sordu.

**Sonuç:** Baskı birebir aynı (Dâru'l-Maârif, 2. bsk., 1387/1967, tahkik Ebü'l-Fazl İbrâhim). Sayfa eşlemesi **basılı = yaprak + 1** (yedi noktada görüntüyle doğrulandı; `page_numbers.json`'ın +6'sı yanlıştı).

**Bulunan hata — Kayıt 14:** Çerçevede dört yerde geçen **"dokuz kişi"** ifadesi **uydurma.** V, 365 yaprağı açıldı: korku diyaloğu aynen var, **sayı yok**. Doğru: V, 368'de **"on kişi"** — ve bir kurtarılma eşiği, mevcut refakat değil. Ayrıca sahne "yalnız Taberî'de" değil: *el-İrşâd* II, 47 aynı diyaloğu birebir verir.

**Kök neden:** Kayıt 1'de doğru yapılan bir düzeltmenin (oğul → kardeşinin oğlu) yerine konan olumlu cümle **hiçbir metne dayanmıyordu.** Kayıt 12'nin kuralı (olumsuz düzeltme olumlu cümleye dönüşür) tutuldu ama **olumlu cümle uyduruldu.** Kayıt 14 kurala ikinci yarıyı ekledi: *olumlu cümle de görüntüdeki lafza dayanmak zorunda.*

**Aynı turda yakalanan ikinci vaka:** Kayıt yazılırken kardeş nottaki doğru bir cümle (18.000 + 4.000, V, 368) djvu negatif aramasına dayanarak "düzeltilmek" istendi; görüntü açılınca **eski hâlin doğru olduğu** görüldü ve geri alındı. Kurala eklendi: **djvu negatif sonucu tek başına hüküm vermez.**

**Yüklendi:**
- Çerçeve **v6.4** md/pdf/docx → 00_GÜNCEL (`1hZF4cTe…`, `1v32cM3kc…`, `1AIFnl4Do…`); v6.3 üçlüsü 99_ARSIV `_SUPERSEDED_v6.3`.
- Kayıt dosyası (**Kayıt 14**) → `1TqY1i1unI70nFwlt5gmY01ez_etJEOzd`; eski `1j65ab5A…` → 99_ARSIV.
- Envanter (1.3 düzeltildi) → `1xfxb96Uk7Aq3UaSk0PUJwEi6JXnoQfaS`; eski → 99_ARSIV.
- **WAQ17280_Kaynak_Degerlendirmesi** md/pdf/docx → 04_SUREC_DENETIM (`1l_zesqv…`, `171wdWL_…`, `14LNlO19…`).

**Workspace:** `taberi_V_tarama/` — 11 sayfa görüntüsü (basılı 360–371), 1.4 MB.

**Açık kalan:** `02_BASKI_DENETIMI` klasörü hâlâ açılmadı; 04'teki mükerrer "Yapılacaklar" ×2 çözülmedi.

---

## Tur 2 — 02_BASKI_DENETIMI (10 Ekim 2026)

**Çerçeve v6.5'e yükseldi:** md `1RFMuy5SOOH43QbLuW5fjlqJpMKLyilpQ` · pdf `1JNI59zqkSe2C8L-r7LhAMFrgAn1KvJuS` · docx `1H3naxdsfkHp_KoBZa5vpTfkZn9svgNlo`. v6.4 üçlüsü 99_ARSIV'de.

**02_BASKI_DENETIMI taraması:**
- 14 belgenin tamamı bilinen hata kalıpları için tarandı (**beş kişi / içeri girin / dokuz kişi / II, 44 / onur gerekçesi**): **14/14 temiz.** 02 gerçekten temiz bir klasör.
- 12.000 / 25.000 sayıları İbn Şehrâşûb bağlamında **doğru**; karışıklık yok.
- **`Tez426_Kufe_kusatma_dagilma_baski_ikinci_tur.md`'ye §9 eklendi** ve dosyanın tek açık boşluğu kapandı:
  - §7 "V, 363'teki `الإيمان قيد الفتك` köşeli parantezde, neşir tarihi araştırılmalı" diyordu. **V, 363 basılı yaprağında ifade tırnak içinde ve peygamber sözü olarak var** → parantez şüphesi **düştü**. Ama `حدّثَه الناسُ` kaydı sorunu **hadis tenkidine** taşıyor; o tenkit yapılmadı.
  - V, 370'teki **iki silahlı yakalama** (Abdül'a‘lâ b. Yezîd el-Kelbî · Umâre b. Salhab el-Ezdî) **birebir doğrulandı**.
  - **Kesîr'in tehdit listesi dört kalem:** Şam ordusunun bölükleri · atıyye kesimi · uzak seferlere dağıtma · masumun suçluyla cezalandırılması.
  - V, 371: `الناس يكفونك` ve `كذّبني هؤلاء القوم وغرّوني` **birebir**.

**Yeni bulgu — 30 → 10:** Taberî V, 371 aynı geceyi iki kez sayıyor: akşam **otuz kişi**, şehirden çıkarken **on kişi**. Bu, §4.4h'ye **kademeli çözülme tablosu** olarak işlendi (kapasite → biat/4.000 → 30 → 10). Katman ayrımı eklendi: Mes'ûdî kapasitesi başka bir çerçeve, 30→10 aynı örgünün içi. **§2.1.1'deki "tek eğri kurulmaz" uyarısı korundu.**

**Yüklendi:** `Tez426_Kufe_kusatma_dagilma_baski_ikinci_tur.md` → `1QCi8ZcaJ7YsPDc_Donsh8jw4aPXDcVrM` (02) · `Drive_Durumu_ve_Derleme_Plani.md` → `1Sqz0ld0Azx94Msl2VsLgke7RtJeg377W` (04) · `Tez428_duzeltme_kayitlari.md` (14 + ek, 24.305 B) → `1MDqTzAdOsisfdSsUVkI76BRnSITZjVrD`.

**İndeks düzeltmesi:** `Drive_Durumu` satırındaki "Hânî dokuz kişi" → **"on kişi eşiği (V, 368) — Kayıt 14"**.

**Hata yaptım ve düzelttim:** `Tez428_duzeltme_kayitlari.md`'yi güncellerken `update_file_content` ile **gerçek içeriğin üzerine 188 baytlık bir özet** yazdım. Fark edildi (boyut aynı kaldı, `wc -c` kontrolü yakaladı), bozuk kopya 99_ARSIV'e `BOZUK_...UZERINE_YAZILDI` adıyla taşındı ve dosya yeniden **tam metin** olarak yüklendi. **Ders: içerik güncellemesinde `update_file_content` yerine yeni dosya yükleme + eskisini arşive taşıma kullanılmalı; boyut kontrolü şart.**

**Çözülemeyen:** 04'teki mükerrer "Tez: Yapılacaklar ve Öncelik Sırası" (`1CNrDUgusI30u3f3zigSuxiPlGgN41cZNN-8W2x1Aj6K4`) — metadata var ama **içerik okunamıyor (404), çöpe alma ve ad değiştirme de 500 veriyor.** Google tarafında bozuk kayıt. **Kullanıcının Drive arayüzünden silmesi gerekiyor.** Sağlam kopya `1-7bG7kxi003VAf3nc_EpQjIQXrKe_TTsoQ9TyNFy8HU` (132.613 bayt, tam metin) — hiçbir bilgi kaybı yok.

---

## Tur 3 — Cilt 5 ikinci örgü: V, 390–392 (10 Ekim 2026)

**Çerçeve v6.6'ya yükseldi:** md `1H-35WlmacgblOMe6_xgNaiMbNtI-3YVn` · pdf `1sOPbXYchbcXeaad3wmv_exW6PhoJdJp5` (38 s.) · docx `1UuABVwPOjKwzgpc0uAkOFnXNtlmUud3L`. **v6.5 üçlüsü 99_ARSIV'de** (`_SUPERSEDED_v6.5`). 00_GÜNCEL artık temiz: 11 dosya, tek çerçeve sürümü ve tek kayıt dosyası.

**Ana bulgu — aynı isnad, iki farklı fiil.** Taberî V, 390'da **ikinci bir örgü** başlıyor ve bu örgünün isnadı Ebû Mihnef değil:

> `محمد بن عمار الرازي ← سعيد بن سليمان ← عبّاد بن العوّام ← حصين ← عبد الرحمن بن أبي عبد الله ← هلال بن يساف`

Belâzürî (*Ensâbü'l-eşrâf* III, 422) **aynı üç halkayı** veriyor: `سعيد بن سليمان ← عبّاد بن العوّام ← حصين`. Yani §4.6.2'nin "Belâzürî Ebû Mihnef'i adı anmadan kullanır" gerekçesi **bu pasaj için yanlış**. Ana tez (örtüşme bağımsız doğrulama değildir) ayakta; gerekçesi düzeldi. **Yeni bölüm: §4.6.4a.**

Ve aynı isnaddan **farklı fiil** çıkıyor: Taberî `يقاتلونهم… وانهزموا` (savaş + bozgun), Belâzürî `قاتلوا مع مسلم… ولجأ` (birlikte savaş + sığınma; bozgun kelimesi yok). Bu, "fark ayrıntı düzeyindedir" cümlesinin gerçek istisnası.

**Sayılar:** V, 391 `الثلاثون والأربعون` (ayrılanlar 30–40); `فإذا قريب خمسين رجلًا` (ateş sonrası, Belâzürî ile ortak). §4.4h tablosuna **iki ayrı örgü satırı** olarak girdi; "tek eğri kurulmaz" uyarısı korundu.

**İsim kapandı:** V, 355'te `فقام **عابس** بن أبي شبيب الشاكري` — yakın çekimle doğrulandı, `عباس` değil. Şemle 9783/2815 ile uyumlu.

**Sıra farkı — yeni açık uç:** Bu örgüde Hânî, Müslim çıkmadan **önce** öldürülüyor (`ثم ضرب عنقه، فبُلغ ذلك مسلمًا… فخرج`). Ana örgüde (V, 367–371) sıra tersi. İkisi birleştirilmez.

**Yüklendi:** çerçeve üçlüsü → 00 · `Tez426_duzeltme_kayitlari.md` (35.924 B, **Kayıt 15**) → 04 `1jabpLh422z_JbD3W1mfzKebdnaUg7FoE` · `Tez428_duzeltme_kayitlari.md` (27.685 B, **Kayıt 15**) → 00 `1f8bm-3eT3IDf7Onmz-AnJxr3Mwx1pGJS` · `Tez426_Kufe_..._ikinci_tur.md` (§9.7–9.8) → 02 `12A4JJPxeqKUrLq8VFe0hfOy-BNK3gGr0`.

**Arşive taşındı:** v6.5 md/pdf/docx → 99 (`_SUPERSEDED_v6.5.*`) · eski `Tez428_duzeltme_kayitlari.md` (24.305 B) → 99 (`_SUPERSEDED_v1`).

**Açılan yapraklar (toplam):** basılı 269, 355, 360–372, 377–380, 391–392. **Açılmayan:** 373–376, 381–389.

---

## Tur 4 — V, 393–396: ikinci örgünün kapanışı ve eksik kategori (10 Ekim 2026)

**Çerçeve v6.7:** md `1gGUI5wpVyywaN9HKEaR94HdaTaEEy-bx` · pdf `1xHFpUXGTC9Is_F-lG5mB_eRYtmM5tdex` (38 s.) · docx `1heTfQLpKWriAnK2TdvB8yjNCbYmb6s21`. v6.6 üçlüsü 99'da.

**Ana bulgu — çerçevenin atladığı beşinci kategori: zorlanma.** V, 393:

> `قد بعث إليك ابن زياد جُوَيْرِيَة بن بدر التميمي، وأمره إن لم تقاتل القوم أن يضرب عنقك` — “savaşmazsan boynunu vuracak”
> `فوثب إلى فرسه فركبه، ثم دعا سلاحه فلبسه`

Ömer b. Sa'd, **kendi tarafınca ölümle tehdit edilerek** savaşa sokuluyor. §4.9 dört eylem türü sayıyordu (geri dönme, ayrılma, saf değiştirme, katılma); beşincisi eksikti. Aynı örgüde Ömer'in **isteksizliği** de var (`اكفني هذا الرجل، قال: اعفني`) — iki cümle birbirini silmiyor. **§4.9, §4.10 (Nahl 16/106 satırı), §4.11 (ayrı satır + ilke), §8/17** eklendi.

**İkinci örgü nerede bitti:** V, **392** — Müslim'in infazı (`أجئت يا بن حُليّة لتنزع سلطاني؟` → `ضربت عنقه`; `وحُليّة أم مسلم بن عقيل`). V, 393'ün başı Kerbelâ kampı, ortası tehdit, sonu Hüseyin'in ölümü. V, 394: Hüseyin **habersiz** (`وهو لا يشعر بشيء`), Kâdisiyye ablukası. V, 395–396: Züheyr b. Kayn geçişi. **Kûfe karar süreci burada bitiyor.**

**Açılan yapraklar (toplam):** basılı 269, 355, 360–373, 377–380, 391–396.

**Yüklendi:** çerçeve üçlüsü → 00 · `Tez426_duzeltme_kayitlari.md` (39.398 B, **Kayıt 16**) → 04 `130JHICrmLfhP-_bRRMVYfowbjAq1DMn3` · `Tez428_duzeltme_kayitlari.md` (29.484 B, **Kayıt 16**) → 00 `1l7aqyPrq6Qa55bO5_-zlgsfEZgdoikqc` · `Tez426_Kufe_..._ikinci_tur.md` (§9.6–9.9) → 02 `1YQQnmiKUzlPpCDuR8NMud8kdo8lsYdk6`.

**Arşive taşındı:** v6.6 üçlüsü → 99 (`_SUPERSEDED_v6.6.*`) · Tez428 kayıtları v2 → 99.

---

## Tur 5 — V, 373–376: ana örgünün sonu, amân kırılıyor (10 Ekim 2026)

**Çerçeve v6.8:** md `1hWcii-4R7084coYeVU1KFF-kOLcpKY0H` · pdf `1GQKfverp8vS6nBEkXMTzW8hiJNdrKWWd` (40 s.) · docx `1UvyjkaHLLyOEUw0viDhMgQxEP6oxyp55`. v6.7 üçlüsü 99'da.

**Ana bulgu — çerçevenin merkez kavramı kendi elinde kırılıyor.** §4.5.2 amân bayrağını **"maliyet düşürme"** diye tanımlıyordu; §5.9'un tek uçlu / iki uçlu yaptırım hipotezi bunun üstüne kuruluydu. V, 374:

> `لك الأمان، لا تقتل نفسك` → `آمِنٌ أنا؟ قال: نعم` → `أما لو لم تؤمِّنوني ما وضعتُ يدي في أيديكم` → *kılıcı alınıyor* → **`هذا أوّل الغَدر`**

Ve V, 374–375: `ستعجز عن أماني` · `ارجع بأهل بيتك ولا يغرّك أهل الكوفة`.

| Amân | Kime? | Ne oldu? |
|---|---|---|
| V, 369 — **bayrak** | Dönen eşraf/halk | **İşledi** |
| V, 374 — **söz** | Teslim olan Müslim | **İşlemedi** — "ihanetin ilki" |

**Önemli:** §5.9 **çürümüyor**; "eşrafa iki uçlu, Hânî'ye tek uçlu" cümlesi doğru kalıyor. Genişleyen şey **tanım**: amân hem teşvik hem tuzak. §4.5.4 eklendi, §4.2'ye simetrik soru ("amân ne taahhüt ediyor?" → hiçbir şey), §4.11'e "amân verip bozma" satırı, §8/16.

**Tezle ilişki — ters yön:** `هذا أول الغدر` ve `أما لو لم تؤمنوني` **tez gövdesinde zaten var**. Yani çerçeve, tezin bildiği bir şeyi kendi kavramına katmamıştı. Bu, "çerçeve tezi besliyor" varsayımının tersini gösteriyor.

**İki örgü karşılaştırması netleşti:** ana örgüde (V, 361–376) Müslim **teslim olup** öldürülüyor ve **amân sahnesi var**; ikinci örgüde (V, 390–396) **doğrudan** öldürülüyor, **amân yok**. "Müslim teslim oldu mu?" sorusunun cevabı **kaynağa göre değişiyor**.

**Açılan yapraklar (toplam):** basılı 269, 355, 360–381, 391–396. **Açılmayan:** 382–389.

**Yüklendi:** çerçeve üçlüsü → 00 · `Tez426_duzeltme_kayitlari.md` (43.033 B, **Kayıt 17**) → 04 `1q7BgsDg_bM6Ozb1OQ7y6r-zbF97xy4sb` · `Tez428_duzeltme_kayitlari.md` (30.900 B, **Kayıt 17**) → 00 `1mhrAiNz68iB1a-70UAZMqdIgzNGIl2bt` · `Tez426_Kufe_..._ikinci_tur.md` (§9.7–9.10) → 02 `1px3h06bqA1_Gh2e6LNaHT9pXwBRpOOp1`.

**Bir düzeltme:** geçen tur "§9'da Şüreyh kalıntısı var" demiştim — **yanlıştı**, o dosyada "Şüreyh" hiç geçmiyor. Hata bende.

---

## Tur 6 — V, 382–383: yolculuk başlıyor, İbn Abbas bir ölçüt kuruyor (10 Ekim 2026)

**Çerçeve v6.9:** md `1q1m2u9s1MQTeqh673nDAzAmRe8HKyjwS` · pdf `1f7-7lTABo6doz6vzizTRUh0p5ndEZFzo` (40 s.) · docx `1c2Txd2XH_NtKG5eEREvTzCQ3_M2Nzb_D` · **gdoc** `1s61HT8gLTftAJCBN4JyCQeCV895v8m3TotEBL4k-Jg4`. v6.8 üçlüsü ve v6.8 gdoc → 99.

**Yapısal bulgu — yeni ana bölüm.** V, 382 `[ ذكر مسير الحسين إلى الكوفة ]` başlığını açıyor: *"Hüseyin bu yıl Mekke'den Kûfe'ye yola çıktı."* Yani **Kûfe karar süreci V, 381'de kapanmış**, yolculuk bölümü başlamış. Çerçevede Kûfe anlatısı bu sınırı bilmiyor.

**İkinci bulgu — çerçevede hiç yok.** V, 383'te İbn Abbas'ın uyarısı **tam metniyle** var (grep: çerçevede İbn Abbas yalnız 7:164 tefsirinde geçiyor). İki isnad: `الحارث بن كعب الوالي ← عقبة بن سمعان` (üst) ve İbn Zübeyr alt-sahnesi.

> `أتسير إلى قوم قد قتلوا أميرهم، وضبطوا بلادهم، ونفَوا عن عدوّهم؟ فإن كانوا قد فعلوا ذلك فسر إليهم`
> `إنّ أهل العراق قوم غُدُر؟ فإن كان أهل العراق يريدونك كما زعموا فاكتب إليهم فلينفوا عدوّهم، ثم أقدم عليهم`

**Neden büyük:** Bu bir **karakter hükmü değil, ön-koşul testi**. İbn Abbas "haindir" diyor ama onu **doğrulanabilir koşula** çeviriyor: *istediğini söyleyen topluluk, valiyi kovabiliyor mu?* Bu, çerçevenin §5.0 üçlü sınavıyla (*mekanizma → aranacak iz → iz yoksa "gösterilememiş"*) **birebir örtüşüyor** — kavram dışarıdan taşınmıyor, **metnin kendi içinde** var. Çerçevenin yöntemi için meşruiyet kazancı.

**Üç sınır — bunlar yazılmadan olmaz:** (1) `قوم غُدُر` **genellemedir**, sınanamaz; alınacak şey **koşul cümlesi**, karakter hükmü değil. (2) Sahne **tek zincirden** ve **"ben demiştim"** riski taşıyor — uyarı önceden mi söylendi, sonradan mı yazıldı, metin ayırt etmiyor. (3) Test **yapılmadı**: İbn Ziyâd Kûfe'de kalıyor, Hüseyin yola çıkıyor.

**İşlendi:** §4.9 "altıncı katman: kararın önüne konan ölçüt" · §4.10 tabloya "Yöntemsel" satırı · §8/19 (eski 19 → 20) · Kufe md **§9.9** · Kayıt 18 (iki dosyaya).

**Yüklendi:** çerçeve üçlüsü → 00 · gdoc → 00 (v6.9) · `Tez426_duzeltme_kayitlari.md` (46.807 B, **Kayıt 18**) → 04 `13KeWmkHHvAYDuI5bUlvKQwH70F7em5gp` · `Tez428_duzeltme_kayitlari.md` (32.729 B, **Kayıt 18**) → 00 `1ifwE2NsJ9A3J0u8eqiwQHd8K9VY6fits` · `Tez426_Kufe_..._ikinci_tur.md` (§9.1–9.11) → 02 `1R3pszR-UsQjfo95C1ugqd32sEzVCWWDu`.

**Arşive taşındı:** v6.8 md/pdf/docx, v6.8 gdoc · 426 kayıt K17 · 428 kayıt K17 · Kufe md K18 sürümü → 99.

**Sıradaki:** V, 384–389. Kırpımlar `_h0383_a` (V, 384) ve `_h0384_a` (V, 385) hazır ama **okunmadı**. PNG 0385–0388 de hazır.

### Tur 6 — devam: V, 384–385 → **v7.0**

**Çerçeve v7.0:** md `1pEd434-2vbfo4z7_NdY02Ae7injuQg21` · pdf `1je6X4iA5lP4vw3f9MiVFTO073gqA2b0Q` (41 s.) · docx `1JDk13f2T4Tgac9z8gvCzi-hjIuCLTmvm` · **gdoc** `1C58sg-YHPvuvj7h5Dv0rL-uObBYqfMLPIyFCSRhPPvk`. v6.9 dörtlüsü → 99.

**En büyük bulgu — çerçevede "Mekke" kelimesi 0 kez geçiyor** (grep teyitli), oysa V, 382–385'in **tamamı** Mekke'de geçiyor (`وهو بمكة`). Çerçeve Kûfe'yi kurarken **Mekke evresini tamamen atlamış**.

**V, 384 — İbn Abbas'ın sertleşen uyarısı:**
> `فإن كنت سائراً **فلا تسرْ بنسائك وصبيّتك**، فوالله **إنّي لخائف أن تُقتل كما قُتل عثمان**، ونساؤه وولده ينظرون إليه`
> `**لقد أقررت عينَ ابن الزبير** بتخليتك إياه والحجاز والخروج منها... **إنك إذا أخذت بشعرك وناصيتك حتى يجتمع عليك الناس أطعتُ ذلك**`

**V, 385 — Hüseyin'in cevabı (en sert cümle):**
> `**لأن أُقتل بشيراً خارجاً منها أحبُّ إليّ من أن أُقتل داخلاً منها بشبر**`
> `**لو كنتُ في جُحر هامة من هذه الهوامّ لاستخرجوني** حتى يقضوا فيّ حاجتهم، **كما اعتدت اليهود في السبت**`

**Üç hesap, birbirini götürmez:** (1) ön-koşul testi (383), (2) **siyasi kazanç transferi** — Hüseyin çıkınca Hicaz İbn Zübeyr'e kalıyor (384), (3) **dokunulmazlık kalkanı** (385).

**Kavramsal kazanç:** §4.5.4 "amân ne taahhüt ediyor?" → "hiçbir şey". V, 385 soruyu genişletiyor: **"bir yerde bulunmak ne taahhüt ediyor?"** → yine hiçbir şey. Kırılan şey taahhüt değil, **taahhüde uyulacağı varsayımı**. Kayıt 17'nin **üst kümesi**.

**Kur'an bağlantısı metnin kendi ağzından:** `كما اعتدت اليهود في السبت` = **A'râf 7:163–166** — çerçevenin zaten kullandığı kıssa. Hüseyin kendi durumuna **ahit ihlali** kalıbı olarak uyguluyor.

**İki sınır (kayda geçti):** (a) `كما قُتل عثمان` emsali tartışmalı bir yük — uyarı retoriği. (b) **`بشيراً` kelimesi metinde sorunlu**, anlam `بشراً` gerektiriyor — **okuma şüpheli, dipnotlanmalı**; başka neşirle teyit edilmedi.

**İşlendi:** §4.9 "kural kendi sahibini de bağlıyor" alt-bölümü · §8/20 kapsam eksiği (eski 20 → 21) · Kufe md **§9.10** · Kayıt 19 (iki dosyaya).

**Yüklendi:** çerçeve üçlüsü + gdoc → 00 · `Tez426_duzeltme_kayitlari.md` (51.215 B, **K1–19**) → 04 `1FhzVLAigXD8Ed7jfE8SPh0AWPzZObVs9` · `Tez428_duzeltme_kayitlari.md` (35.456 B, **K1–19**) → 00 `1tukpHJmUhwrrx-vuNTyAnm-tT0Mn3Ykv` · `Tez426_Kufe_..._ikinci_tur.md` (§9.1–9.12) → 02 `1u8ntFvBfK_t_tOj6eVyg9TOS7DpZ1iaY`.

**Sıradaki:** V, 386–389. PNG `trm05_0385–0388.png` hazır, **kırpım yapılmadı** — `_h0385_a` … `_h0388_a` üretilip okunacak. Sonra Kayıt 20 + v7.1 üçlü.

### Tur 6 — devam: V, 386 → **v7.1**

**Çerçeve v7.1:** md `1RD4EmCipWZDcPdq7nns2RM6B8slHNWpe` · pdf `1gqeS9mzYjoBfBCg3AQO7Yu350mdD026q` (42 s.) · docx `1Wsgc4_xzmiPfm7JXAZ3r2zoO8QPIiVrh` · **gdoc** `1auSU3-9uRIYZK2HLdDn8_l4SBeeejnSEjUewknGNWEQ`. v7.0 dörtlüsü → 99.

**V, 386 — çerçeveye en çok şey katan tek sayfa. Dört bulgu:**

> `قال له الحسين: بَيِّنْ لنا نبأ الناس خِلافك`
> `قال الفرزدق: **قلوبُ الناس معك، وسيوفُهم مع بني أمية**، والقضاء ينزل من السماء`
> `فقال له الحسين: **صدقت**`

1. **"Destek ≠ biat" formülü** — ve Hüseyin **onaylıyor** (`صدقت`). Şair abartısı değil, ana karakterin teyidi.
2. **Rahmân 55:29** — `وكلّ يوم ربُّنا في شأن` (`كل يوم هو في شأن`), neredeyse birebir. Bir şairin ağzında **kader** bağlamında.
3. **Niyet ölçütü** — `لم يَعْدُ من كان الحقُّ نيّته والتقوى سريرته`: sorumluluk **sonuçtan** değil **kasttan**. §4.11'in "niyet hakkında bilgi düşük" sınırını kapatıyor.
4. **İki bağlılık rejimi** — deve sahiplerine `لا أُكرهكم` + **ayrılana yolun bedeli ödeniyor**. Kûfe'deki 18.000 biatın **çıkışı yok**. Yani: *biata çıkış yok, kiralamaya var* → "bir bağlılığın ne taahhüt ettiği, ondan **çıkmanın mümkünlüğüyle** ölçülür."

**Not:** Hüseyin develeri **satın alıyor** (`أخذ`), kiralamıyor — yani mülkiyetine geçmiş hizmetten bile **tek taraflı çıkış** tanınıyor. Rejim adı "kiralama" yanıltıcı; kayıtta düzeltildi.

**İşlendi:** §4.9 (dört bulgu) · §4.10 tabloya **Rahmân 55/29** satırı ("Fiilî süreklilik") · §8/21 (eski 21 → 22) · Kufe md **§9.11** · Kayıt 20 (iki dosyaya).

**Tez 428 için hazır dipnot** (Kayıt 20/c): §2.1.1'e `قلوب الناس معك وسيوفهم مع بني أمية` (V, 386) + `صدقت`. **Gövdeye henüz eklenmedi.**

**Yüklendi:** çerçeve üçlüsü + gdoc → 00 · `Tez426_duzeltme_kayitlari.md` (56.252 B, **K1–20**) → 04 `19ahhdUXDbi6OwiesEXTqO5y6uvRuNJ9q` · `Tez428_duzeltme_kayitlari.md` (38.335 B, **K1–20**) → 00 `1kKmMYlHYsdjr-dzPYlc06L4tEM8SX2Lp` · `Tez426_Kufe_..._ikinci_tur.md` (§9.1–9.13) → 02 `1aZGMkD64KnyujSX_FSx9WNxe4HUBGTlG`.

**Sıradaki:** V, 387–389. `trm05_0386.png` / `0387` / `0388` hazır; `_h0386_a`, `_h0387_a`, `_h0388_a` kırpılıp okunacak. Sonra v7.2.

### Tur 6 — V, 387–389 → **v7.2 (Tur 6 kapandı)**

**Çerçeve v7.2:** md `1Gu6eVn5NM5JOKhk9Y_OCDMsStEzFpx0I` · pdf `1_SSup7FoyXMxz07cieOWrQC8y1QmrTHP` (44 s.) · docx `1Gmj9br5XW-HSopMYQol13I41MwUTyTtT` · **gdoc** `1UP5yQPZ6P7ZXVUuzUTiEXMhMlg3iuq7tIog5WGeIgKI`. v7.1 dörtlüsü → 99.

**V, 382–389 bandı TAMAMLANDI.** 04'teki `TrM 5` bu noktada bitiyor; **V, 390–396** zaten önceki turlarda açıldı (ikinci örgü + Kerbelâ).

**ÜÇ BÜYÜK BULGU:**

**1) Amânın DÖRT biçimi — ve biçim arttıkça güven düşüyor:**
| Biçim | Yer | Sonuç |
|---|---|---|
| Bayrak | V, 369 | İşledi |
| Söz | V, 374 | Bozuldu |
| **Yazılı (mühür+kefil+şahit)** | **V, 388** | **Reddedildi** |
| İlahî | V, 389 | Alternatif |

> `اكتب ما شئتَ وأْتِني به **حتى أختمَه**` → `**والله على ذلك شهيد وكفيل**`
> Hüseyin: `ف**خيرُ الأمان أمانُ الله**` — ret gerekçesi **teolojik**, hukukî değil.

**2) Geri dönmenin mekanizması (V, 387) — dört aşama:**
> Birsâm: `**ولا يجوز السلاح فيه ولا في أصحابه**`
> Hüseyin: `**هممتُ أن ألحق به**، ووقع في قلبي مقالته، **ثم ذكرتَ الأنبياء وقتلَهم، فصدّني ذلك عن اللحاق بهم**`

Uyarı → **kalp** → **emsal** (peygamberlerin öldürülmesi) → alıkoyma. Bir **bilgi direnci artırıyor** — çözülmenin tersi. Ve kıssa burada **ayet olarak değil, hafıza olarak** işliyor.

**3) RÜYA — kararın doğrulanamaz zemini (V, 388):**
> `إني رأيتُ رؤيا فيها رسولُ الله ﷺ، وأُمِرتُ فيها بأمرٍ أنا ماضٍ له`
> `**ما حدّثتُ أحداً بها، وما أنا محدِّثٌ بها حتى ألقى ربّي**`

Rüya §5.0 üçlü sınavının **hiçbir basamağına girmez**. **Çerçevenin yorumu Hüseyin'in kendi kararını kapsamaz** — gerekçe paylaşılmıyor. Bu sınır yazıldı (§8/22).

**SAYFA DÜZELTMESİ (Kayıt 22):** `اكفني هذا الرجل قال اعفني` çerçevede **V, 293–294** yazıyordu → **doğrusu V, 389**. Bağlam: Ömer b. Sa'd **Rey valiliği** alıyor (`ولّاه ... الرَّيَّ`), Hüseyin'i **ek yük** olarak istemiyor.

**İsnad kimliği:** V, 389'da ikinci örgünün zinciri tam — `زكرياء بن يحيى الضرير ← أحمد بن جناب المصيصي ← خالد بن يزيد بن عبد الله القسري ← عمار الدهني ← أبو جعفر` = **[C] IV 257 halka-1 ile aynı**.

**İşlendi:** §4.9 (üç bulgu) · §8/22 · §4.10 Rahmân satırı **tekilleştirildi** (iki kez eklenmişti, düzeltildi) · Kufe md **§9.12** · **Kayıt 21 + 22** (426), **Kayıt 21** (428).

**Yüklendi:** çerçeve üçlüsü + gdoc → 00 · `Tez426_duzeltme_kayitlari.md` (64.217 B, **K1–22**) → 04 `12vioU2KqJPFsb-LLqifXF8Topi0e5Ux_` · `Tez428_duzeltme_kayitlari.md` (41.936 B, **K1–21**) → 00 `16O-MYdSD3igW91Vv0ywxT6XAcy1GMOlz` · `Tez426_Kufe_..._ikinci_tur.md` (§9.1–9.14) → 02 `1XiuZRj-TfCI47u5iyPv4EaflMs3azO2a`.

**Sıradaki tur (Tur 7) için öneri:**
1. **V, 390–391** (`trm05_0389.png`/`0390`) — ikinci örgünün Kerbelâ'ya geçişi; `_h0389_a`, `_h0390_a` kırpılıp okunacak.
2. **§4.5.4'ün dörtlü amân tablosunun** çerçeveye **tablo olarak** işlenmesi (şu an §4.9'da gömülü).
3. **Tez 428 §2.1.1 dipnotu** (Ferazdak) — hâlâ gövdeye eklenmedi.

### Tur 7 — V, 390 → **v7.3**

**Çerçeve v7.3:** md `12Ph-1-d0VJVRWyDlUsMg4eHr8op2JCCy` · pdf `1qqqrT_yJqw1Ueoq2JBy17epYVE-JBDV9` (45 s.) · docx `1XMBLe29Qgo0DB8g4PsLrL-7OAANVM6BC` · **gdoc** `1CN6S2GZnk0iX6fBDZmGpn5emMnxK0BYl3pK2hmZjN2M`. v7.2 dörtlüsü → 99.

**İKİ İŞ YAPILDI:**

**1) §4.5.4a AÇILDI — amân tablosu gerçek yerine taşındı.**
Tablo artık §4.9'da gömülü değil, **§4.5.4a**'da ("Amânın dört biçimi — biçim arttıkça güven düşüyor"). §4.9'da yalnız **atıf** kaldı. Gerekçe: soru **"amân ne taahhüt ediyor?"** → cevabın yeri §4.5.4. **§5.9'a üçüncü sınır** eklendi: *yaptırım, ancak muhatap yaptırımı yaptırım olarak kabul ederse işler.*

**2) V, 390 işlendi — çözülmenin bittiği yer.**

> `وأمر به عبيد الله ليُقتل، **فطرحَتْ زينب نفسها عليه** وقالت: **والله لا يُقتل حتى تُقتلوني!** **فرقّ لها، فترَكه وكفّ عنه**`
> Yezîd: `يُفَلِّقْنَ هاماً من رجالٍ أعِزَّةٍ` (Cahiliye övünmesi)
> Ebû Berze: `**ارفعْ قضيبك، فوالله لربما رأيتُ رسولَ الله ﷺ على فيه يُلثِمُه**`

**Üç düzlem:** (a) direniş **kitle → beden** kanalına geçti; 18.000 kişinin yapmadığını bir kadın yaptı ve **işe yaradı**; (b) koruma **keyfî** — hukuka değil **merhamet anına** bağlı; (c) **iki dil aynı odada** — halife Cahiliye övünmesi, sahâbî Peygamber hatırası.

**Kapsam:** V, 390 Kerbelâ'nın kendisidir → **dipnot düzeyinde** işlendi, gövdeye taşınmadı. "Çözülme ≠ yenilgi" ayrımı yazıldı: Kûfe çözüldü ama **direnç biçim değiştirdi**.

**Tez 428 için hazır dipnot** (Kayıt 22/c): §2.1.1'e Zeyneb örneği — *biatın bağlayıcılığının sınırı*. **Gövdeye eklenmedi.**

**Teknik not:** `markdown`, `reportlab`, `pypdf` vb. **sandbox'ta kaybolmuş** (venv kalıcı değil). `pip install -q markdown reportlab arabic-reshaper python-bidi pypdf python-docx` ile yeniden kuruldu. **Her turda önce bu kontrol edilmeli.**

**Bir temizlik:** §4.9'daki "Kritik nokta" cümlesi taşıma sırasında **iki kez** kaldı → tekilleştirildi.

**Yüklendi:** çerçeve üçlüsü + gdoc → 00 · `Tez426_duzeltme_kayitlari.md` (67.594 B, **K1–23**) → 04 `1quHfmHvfjgVhrk6YoVBFfNQ-8DScWRJH` · `Tez428_duzeltme_kayitlari.md` (44.198 B, **K1–22**) → 00 `1XsSoSiI4UUh8X4065G9QIvLDA21iCc_k` · `Tez426_Kufe_..._ikinci_tur.md` (§9.1–9.15) → 02 `18183OKIkBdAvsnC9AUGQkDMeqEecwIAu`.

**Sıradaki (Tur 8):**
1. **V, 391** — `trm05_0390.png` hazır ama okunmadı. 391 sonrası ana örgü bitti.
2. **Tez 428 §2.1.1'e iki dipnotun eklenmesi** (Ferazdak V, 386 + Zeyneb V, 390) — ikisi de hazır, ikisi de bekliyor.
3. **§8'in yeniden numaralanması** — 24 madde oldu; "En savunulabilir tez cümlesi" hâlâ sonda (24) ve bu **doğru**.

### Tur 8 — V, 391 → **v7.4 (377–396 bandı TAMAM)**

**Çerçeve v7.4:** md `1OwMy9MKRP7MPIuCBSWAH7m1dNERuPB8e` · pdf `1pZydUUzTwsvDX8tJ3sPY18OqVBfAl3Gy` (46 s.) · docx `1BMS77uUOhH-dcxttaF3Y2ML6TD8C74v5` · **gdoc** `1LrcsV7M8gFa_x7lUvXP0L1CPR2HIshItUyAyr3WmEAU`. v7.3 dörtlüsü → 99.

**V, 391 açıldı — ve çerçevenin §4.6'daki "üçüncü râvi hattı" iddiası düzeltiye muhtaç çıktı.**

**BULGU 1 — biri mürsel, iki zincir:**
> A: `حدّثني الحسين بن نصر ← أبو ربيعة ← أبو عوانة ← حصين بن عبد الرحمن، قال: **بَلَغَنا** أن الحسين...`
> B: `محمد بن عمار الرازي ← سعيد بن سليمان ← عبّاد بن العوّام ← حصين ← عبد الرحمن بن أبي عبد الله ← هلال بن يساف`

**`بَلَغَنا` iki kelime, A zincirini bütünüyle mürsel yapıyor.** Yani: (a) **üç bağımsız hat yok, iki hat var**; (b) ikisi de `حصين`de birleşiyor; (c) 100.000'in **muttasıl** dayanağı **tek** zincir. §4.6.2'nin ana tezi ayakta ("Belâzürî de aynı hattan alıyor") ama **hat sayısı üçten ikiye** indi.

**BULGU 2 — aynı sayı, iki ağızdan:**
> A: `أنه **كتب إلى أهل الكوفة**: إنه معك مائة ألف`
> B: `**كتب إليه أهلُ الكوفة**: إنّا معك ومَعنا مائة ألف`

**Rakamın sahibi zincire göre değişiyor** → 100.000 **rivayet malzemesi**, sabit olgu değil.

**BULGU 3 — sayılan sayı:** aynı sayfada Müslim Hânî'nin evine inince toplananlar **10.000**. Biri **yazılan** (100.000), öteki **sayılan** (10.000) — §2.1.1'in "beyan ≠ taahhüt ≠ icra" ayrımının metin içi kanıtı.

**İşlendi:** §4.6 (üçüncü hat → iki hat + mürsel notu) · §4.x mektuplar (iki mektup karşılaştırması) · §8/24 (eski 24 → 25) · Kufe md **§9.14** · **Kayıt 24** (426), **Kayıt 23** (428).

**KALAN TEKNİK BORÇ (Tur 9):**
1. **Tez 428 §2.1.1'e iki dipnot** — Ferazdak (V, 386) + Zeyneb (V, 390). İkisi de **hazır**, ikisi de hâlâ **gövdeye eklenmedi**. Bir de üçüncü: 100.000 iki ağızdan (V, 391).
2. `الحسين بن نصر` / `أبو ربيعة` kimliği **teyit edilmedi** — açık kalem.
3. **§8 25 madde oldu** — "En savunulabilir tez cümlesi" sonda (25), sıra doğru.

**Bant durumu: 377–396 TAMAM.** Bundan sonra yeni sayfa yoksa **iş, mevcut malzemenin tez gövdesine aktarılmasına** geçmeli.

### Tur 9 — **GÖVDE MÜDAHALESİ** → Tez 428 v8.0

**Bu turda çerçeveye dokunulmadı.** İş, biriken bulguların **tez gövdesine** aktarılmasıydı.

**Çerçeve v7.4 (değişmedi):** md `1OwMy9MKRP7MPIuCBSWAH7m1dNERuPB8e` · pdf `1pZydUUzTwsvDX8tJ3sPY18OqVBfAl3Gy` · docx `1BMS77uUOhH-dcxttaF3Y2ML6TD8C74v5` · gdoc `1LrcsV7M8gFa_x7lUvXP0L1CPR2HIshItUyAyr3WmEAU`.

**Tez 428 GÖVDE v8.0 (YENİ):** md `1SHV8OjzuezP1UbVCDo8LEsh9STkoTRVZ` (598.051 B) · pdf `1M68htGt-J0Rs4e0tmh8UFdM6og3ggs2j` (**109 s.**) · docx `144Wb8Opy8cDOJP5GP5XEVtciPpyxAqiT` · **gdoc** `1FAIvJg4Mcfrb9jFU6nqoJVk6weyeCH6FF8qXTL6wQas`. Eski md `11_-n5QQO...` ve eski gdoc `1QnPVWu9...` → 99 (`_SUPERSEDED_v7.4`).

**Ne eklendi:** `uploads/Biat Ayrımı İşlenmiş Tez 428.md` §2.1.1'in **sonuna** (§2.2'den önce) **üç paragraf + üç dipnot**. **Hiçbir cümle silinmedi**, mevcut dipnotlar 1–307 **korundu**, yeniler **308–310**.

| Paragraf | Kaynak | Tezdeki işlevi |
|---|---|---|
| "Destek ile bağlılığın ayrımı — metnin kendi formülü" | V, 386 (Ferazdak + `صدقت`) | "destek ≠ bağlılık" ayrımının **kaynakta hazır** olduğunu gösteriyor |
| "Sayının sahibi zincire göre değişiyor" | V, 391 (100.000 iki ağızdan + sayılan 10.000) | sayı **beyan** düzeyinde kalıyor |
| "Bağlayıcılığın sınırı — bir karşı-örnek" | V, 390 (Zeyneb) | biatın bağlayıcılığına **karşı-örnek** |

**Yedek:** `uploads/_YEDEK_428_onceki.md` — 592.477 B (müdahale öncesi).

**En önemli sonuç:** Tez artık çerçeveye **bağımlı değil**. Ferazdak cümlesi, çerçevenin ayrımını **kaynakta hazır** buluyor — yani ayrım **ithal değil**. Bu, çerçevenin **özgün katkısını** yeniden tanımlamayı gerektiriyor: çerçeve **yapı** katmanı ekliyor (dört amân biçimi, beş eylem türü, iki rejim), tez **kanıt** katmanında kalıyor. **Rakip değil, katman.**

**Teknik:** paketler yine kontrol edildi (`markdown`, `reportlab`, `pypdf`, `python-docx` kurulu). Tez 428'in md'si **tablo içeriyor** → `md2pdf.py` tablo desteğiyle 109 sayfa üretti, sorun yok.

**Sıradaki (Tur 10) — KARAR GEREKİYOR:**
1. **Çerçevenin özgün katkısı** yeniden yazılsın mı? (§1 veya §8'e bir "ne ekliyorum?" paragrafı)
2. **§2.1.1'in kendi metni** gözden geçirilsin mi? Yeni üç paragraf oraya eklendi; ama §2.1.1'in **mevcut** cümleleriyle **çelişki** var mı, satır satır okunmalı.
3. `الحسين بن نصر` / `أبو ربيعة` kimliği **hâlâ** teyit edilmedi.

### Tur 10 — **İKİ HATA BULUNDU ve DÜZELTİLDİ** → Tez 428 v8.1

Devir notu kendi kuralınca: **hata gizlenmez.**

**Tez 428 GÖVDE v8.1 (GÜNCEL):** md `1bPjDWhfuMoas1-CsISwtN8DMjmM_zQzN` (598.441 B) · pdf `1MmlBvNZ9hsa0uH1Rfl-ERBIk59nyQsU5` (109 s.) · docx `1FWOiJuGgkk2_gfTAgphBeMcm1QhM3D81` · **gdoc: YÜKLENMEDİ** — Drive `upload_file` iki kez **500** verdi (gdoc dönüşümü). v8.0 gdoc `1FAIvJg4...` **99'a alındı** (artık güncel değil). **gdoc eksik — Tur 11'de yeniden denenecek.**

v8.0 üçlüsü → 99.

**HATA 1 — "Ferezdak yok" yanlıştı.**
Tez cümleyi **satır 342'de** zaten kullanıyor: *"Ferezdak'ın `قلوب الناس معك، وسيوفهم مع بني أمية` sözü..."* Ben `Ferazdak` / `الفرزدق` aradım → 0 → **"yok"** dedim. Tez **"Ferezdak"** yazıyor. **K14 ihlali: yazım varyantı.**
→ Paragraf "yeni bulgu" olmaktan çıkarıldı; **yeni olan tek şey `صدقت`** olarak yeniden yazıldı.

**HATA 2 — `[B]` elektronik sayfa ≠ basılı sayfa. EN TEHLİKELİSİ.**
Dipnotlara `[B] C. V, s. 386` yazmıştım. Tez açıkça diyor: *"[B] sayfaları belirli bir basılı baskıya mal edilmez."* Ve kötü tesadüf: `[B]`'de **gerçekten** bir "ss. 386–387" var — o **Ferezdak karşılaşması** ([^27]). Benim **basılı 386**'m ise **başka sayfa**. **Aynı numara, iki farklı yer.**
→ Üç dipnot **Dâru'l-Maârif + WAQ17280 yaprak** ile yeniden yazıldı + her birine **[B] ile özdeşleştirilmemeli** uyarısı.

**HATA 3 — sessizlikten sonuç.**
"Zeyneb **biat sahibi değildi**" → kaynak **susuyor**, reddetmiyor. Tezin kendi §2.1.1 kuralını çiğnemişim.
→ "kaynakta **biat sahibi olarak anılmayan**".

**Kayıtlar:** 426 → **K1–26**, 428 → **K1–25**.

**ÜÇ KURAL (kalıcı):**
1. Arapça adın Latin yazımı **tek değildir** — negatif arama bütün varyantlardan sonra.
2. **Sayfa numarası, neşir adı olmadan bir şey ifade etmez.**
3. **Sessizlik kanıt değildir**, kendi yazdığım paragrafta bile.

**Tur 11 için:**
1. **gdoc'u yeniden yükle** (Drive 500 veriyor; birkaç saat sonra tekrar dene).
2. `الحسين بن نصر` / `أبو ربيعة` kimliği — hâlâ teyitsiz.
3. **§2.1.1'in tamamı** satır satır çelişki taraması (bu turda yalnız yeni üç paragrafı denetledim, **bütünü değil**).

### Tur 11 — **§2.1.1 TAM DENETİMİ** → Tez 428 v8.2

Bölümün tamamı okundu: **51 paragraf, 1.821 kelime.** Üç bulgu, üçü de **benim eklediğim** paragraflardan.

**Tez 428 GÖVDE v8.2 (GÜNCEL):** md `1XCWwxeGyGmsu6aZIryvrMV1V-z0XwbTd` (599.422 B) · pdf `1_UaPcgdeO4ZMR4Ieq-aEW-KvUMFYmKSR` (109 s.) · docx `152Q0ZrqCW4XgxyAAUC25sx_dLtAvJDzI` · **gdoc: HÂLÂ YOK** — `upload_file` **üç kez** 500 verdi. v8.0 gdoc 99'da, yani **00'da güncel gdoc bulunmuyor**.

v8.1 üçlüsü → 99.

**BULGU 1 (en ağır) — tezin yasakladığı hükmü kurdum.**
Tez satır 239: *"...doğrudan imkânsızlık veya **uydurma hükmü kurulmaz**."*
Ben Zeyneb paragrafında: *"bir taahhüdün gücü, taşıyıcısının bedeli ödemeye hazır olmasıyla **ölçülür**."* → edebî sahne → **tarihsel ölçüt**. Tezin yasakladığı şey.
**Düzeltildi:** *"metnin kendi kurgusudur... sonuç **edebî-yapısal** düzeyde kalır"* + *"metnin anlatı tercihidir; tarihsel bir ölçüm değildir."*
**Not:** Bu, §2.1.1'in **kendi** kuralıyla da çelişiyordu (satır 456: *"Rivayetin susması ile açıkça reddetmesi"*). Bölüm kendi içinde tutarlı; **benim paragrafım** tutarsızdı.

**BULGU 2 — başlık metni aşıyordu.**
"**Beş Soruyla** Yöntemsel Sınama" → metinde **numaralı beş soru yok** (7 lead-in, hiçbiri numaralı).
**Düzeltildi:** başlık → "Yöntemsel Sınama"; içindekiler satırı da güncellendi.

**BULGU 3 — yapı görünmüyordu.**
Bölümün başına **yol haritası** eklendi; beş soru (muhatap / kapsam / terim / içerik / bağlayıcılık) paragraf kümeleriyle eşleştirildi. Ve uyarı: *"Karşılaştırma örnekleri (Akabe, Sakīfe, el-Meğâzî) ölçüt netleştirmek içindir, doğrudan kanıt değil"* — metinde **yazmıyordu**.

**Yedekler:** `_YEDEK_428_onceki.md` (592.477) · `_YEDEK_428_v81.md` (598.441).

**Kayıtlar:** 426 → **K1–27**, 428 → **K1–26**.

**Tur 12 — AÇIK KALEMLER (öncelik sırası):**
1. **gdoc** — 3 kez 500. Farklı bir yol dene: mevcut gdoc'u (99'daki) kopyalayıp içerik yazmak? Ya da `content_mime_type` yerine farklı bir dönüşüm? **Araştır.**
2. `الحسين بن نصر` / `أبو ربيعة` kimliği — **hiç** ele alınmadı, iki turdur bekliyor.
3. Çerçevenin özgün katkısı (§1'e "ne ekliyorum?" paragrafı) — hâlâ yapılmadı.

### Tur 12 — **İKİ HATA DAHA: biri iki belgede yayındaydı** → Tez 426 v7.5 + Tez 428 v8.3

**gdoc SORUNU ÇÖZÜLDÜ.** Üç turdur md→gdoc 500 veriyordu. Sebep **dosya boyutu / yol değil, format**: 426'nın md'si (230 KB) **geçti**, 428'in md'si (600 KB) **geçmedi**. Çözüm: **docx → gdoc** dönüşümü (`t428d.docx` → `upload_file` `target_mime_type=gdoc`). **İkisi de başarılı.** Bu, kalıcı yöntem olarak kaydedilmeli.

**Tez 426 ÇERÇEVE v7.5 (YENİ):** md `1m4aTUqzLCwKMeUrQhJraVFHHq0d-i2DA` (230.384) · pdf `1CTifgYaUGDxw6xNCyU2o4XBtO6M70Lav` (**47 s.**) · docx `17mwz411QHFe-bBFHKete4H2_X3EZRq4R` · **gdoc `14j_Q8_ek3W1YGvp7bs6r8YX8cO38m3HvvXfC_x7r8og`** (122.481, dolu). v7.4 dörtlüsü → 99.

**Tez 428 GÖVDE v8.3 (YENİ):** md `10gvqAkbY2Vv8vz0tePSywfHDhSBgOet3` (600.043) · pdf `176Y6h8Q06Fx_JDQr3IZcao_J7zBH_NZD` (531.197, **109 s.**) · docx `1kgwdXipJRymNslmThKlHCPOAos5wYFcP` (232.004) · **gdoc `1V1e9HsjsngxjIA5Zg932AwkDta-T5VqwD0WkRSUhXMs`** (224.286, dolu). v8.2 üçlüsü → 99.

**BULGU 1 — Birsâm atfı baştan sona yanlıştı (açık risk kapandı).**
Üç turdur "şüpheli" diye duran V, 387 bloğu okundu. **Üç hata, tek yanlış özne:**
- `بِرَسامٌ (١) أصابَه بالعراق` → Birsâm **konuşmuyor**, **hastalık ona isabet ediyor**. Dipnot (1): `البِرَسام: عِلَّة يُهْذى فيها`.
- `فوالله ليملكنّ…` → sahibi **Abdullah b. Amr b. el-Âs**. Birsâm ona gidip soruyor.
- `هممتُ أن ألحق به` → "**ona (Abdullah b. Amr'a)** katılmayı düşündüm". `عن اللحاق **بهم**` çoğulu da bunu doğruluyor. **Geri dönmeyle ilgisi yok.**
→ Çerçeve §4.9, §8/20, Kufe §9.12 düzeltildi. **Kayıt 28.**

**BULGU 2 — "İki mektup, iki yönde" yok. Bu hata İKİ BELGEDE yayındaydı.**
Tez 428 §2.1.1 ve Tez 426 §4.1 aynı iddiayı taşıyordu. Basılı V, 391 büyütülüp okundu: fiil `كَتَبَ`, **öznesi Hüseyin**, `إليه` açıkça yazılı → **tek mektup**, Kûfelilerden Hüseyin'e. `[B]` (40077/5/391) karşılaştırıldı, **iki tanık örtüşüyor**.
→ Bulgu **düşmedi, yer değiştirdi**: iki zincir aynı sözü (`إنه معك مائة ألف`) **iki ayrı yöne** kurar. Bu "iki bağımsız tanık" değil, **aynı aktarımın kendi içinde oynamasıdır**. **Kayıt 27 (428) + 29 (426).**

**BULGU 3 — "On bin" V, 391'de YOK.**
Aynı paragraftaki ikinci iddia: `عشرة آلاف`. V, 391'de geçmiyor; sayfa `جرادة`lar ve `خمسين رجلاً` ile sürüyor. V, 392'de geçen `عشرة نفر` = "**on kişi**" (Şüreyh'in sözü). V, 368'de de `عشرة نفر` var. **"On" iki yerde "kişi"; "bin" hiçbir yerde yok.** → 428'deki cümle **kaldırıldı**, `[^309]` düzeltildi.

**V, 392 AÇILDI** (`trm05_0391.png`) → Kufe §9.14a. Bulgular: `فيضع يده في يده، فقالوا: لا، إلا على حكم ابن زياد` (el uzatılıyor, **reddediliyor**; gerekçe güvence değil **hüküm**); `واقصة` giriş-çıkış yasağı (iki kelime çözülemedi, **hüküm kurulmadı**); `قريب خمسين رجلاً` (**~50**, "beş→elli" düzeltmesi görüntüden teyit); Hüseyin'in **kendi tarafına** yakarışı. **Kayıt 30.**

**Tur 12'de FİİLEN düşülen tuzak:** `قال الحسين في حديثه` taslakta Hüseyin b. Ali'nin sözü sanıldı. **Değil** — râvi formülü (V, 391'deki `زاد الحسين بن نصر في حديثه` ile aynı işlev) ve cümleyi söyleyen **İbn Ziyâd**. Sayfada **iki "Hüseyin"** var: olay kişisi ve râvi. Ayrıca râvi `حصين` de üç yerde geçiyor — `الحسين` ile **tek harf** farklı. Yazmadan önce yakalandı, ama **yakalanmasaydı yayına girecekti**.

**Kayıtlar:** 426 → **K1–30** `1BmCYXSgzr8e61BLlV6GJXbdwYkHJJgSj` (86.556) · 428 → **K1–27** `1fspK47UD0RAXDrt6FGp0ZpOh-2QZ7nlV` (59.689) · Kufe §9.1–9.16+9.14a `1wJ-SO4XAfKzwCw5pLwldzO5qwiMfPlZN` (36.307).

**Tur 13 — AÇIK KALEMLER:**
1. **§2.1.1'in tamamı yeniden okunmalı** — Tur 11'de denetlenmişti ama o denetim "iki mektup" ve "on bin" yanlışlarını **yakalamadı**. Bölüm yeniden tarandığında başka sayı iddiaları da sınanmalı.
2. **`الحسين بن نصر` / `أبو ربيعة` / `أبو عوانة` kimliği** — üç turdur teyitsiz. Artık **gdoc olduğu için** daha kolay araştırılabilir.
3. **V, 393–395** (ikinci örgünün Kerbelâ'ya geçişi) — hiç açılmadı.
4. **Çerçevenin özgün katkısı** §1'e yazılmadı.

---

**EK — Tur 12'de bir düzeltme daha, ve bir özeleştiri.**

`Tez428_duzeltme_kayitlari.md` içinde **Kayıt 13 başlığı yok** (K12'den sonra doğrudan K14 geliyor). Bu boşluk **benden önce** vardı; bu turda fark ettim. **Numaralandırmayı düzeltmedim** — çünkü "Kayıt 14 (dokuz kişi)" ve sonrasına **çerçeve ve Kûfe dosyalarından atıf yapılıyor**; yeniden numaralamak o atıfları bozardı. Boşluk olduğu gibi bırakıldı, buraya not düşüldü.

**Ve bir hata:** düzeltmeye çalışırken **bütün kayıtları birer geri kaydırdım** (15→14, 16→15 … 27→26). Fark ettim ve **geri aldım**; dosya `wc -c` ile **59.689 B** — yani yüklendiği hâlle **birebir aynı**. Ama şunu yazmam gerek: bu, **kontrolsüz bir toplu değiştirmeydi**. Kural: *numaralandırma düzeltmesi yapılacaksa önce atıf haritası çıkarılır.*

---

# TUR 13 — Kapanan üç dosya, açılan bir kural

**Sonuç özeti:** Tur 12'nin açık bıraktığı **üç iş** de kapandı: (1) `الحسين بن نصر` kimliği, (2) §2.1.1'in üç teyitsiz sayfası (V, 348/353/375), (3) teslim + kayıt. V, 386 Ferezdak **hâlâ açık**.

## 1. Kimlik: zincirin tepesi bir I. asır tanığı değil

Dört halka da ricâl literatüründen çözüldü — ve tablo, tezin sandığından **daha ağır**:

- **`الحسين بن نصر`** = Taberî'nin **kendi hocası**. `Mu'cemu şüyûhi't-Taberî` (Fâlûcî), s. 222'de üçüncü alt-madde: *“nisbesini vermediği الحسين بن نصر — **غير منسوب** (tah 3/299), `أبي ربيعة`den, o da `أبي عوانة`den.”* Yani kaynak **bizim zinciri birebir kaydediyor** ve **kimliğini tespit edemiyor**. Üç aday daha var, ayırt edilemiyor.
- **`أبو ربيعة` = Fahd b. Avf** — Taberî'nin *Tefsîr*'inde (İbrâhîm 14:26) aynı zincir `أبو ربيعة فَهْد` diye **açık**. Hüküm: **متكلم فيه**.
- **`أبو عوانة` = el-Vaddâh el-Yeşkürî** (ö. 175/176) — sika, **ama şartlı**: kitabından sika, ezberden vehm.
- **`حصين` = Husayn b. Abdirrahmân es-Sülemî** (ö. 136) — sika, **ama ihtilât** (`اختلط`); Nesaî `تغير`; İbn Medînî reddediyor. İhtilâfın kendisi kayıtlı.

**Yorum sınırı:** Bu bir sıhhat hükmü değil, **kapsam sınırıdır**. Rakam bu zincirden geliyorsa bir **aktarım verisi** olarak kalır. İki zincir `حصين`de birleşiyor → **iki bağımsız tanık yok**.

## 2. Üç sayı, iki hata

**a) Sayfa + muhatap kayması.** Tez, `إنه ليس علينا إمام` sözünü **V, 353'te ve Hüseyin'in cevap mektubunda** gösteriyordu. Doğrusu: **V, 352'de ve Kûfelilerin davet mektubunda**. Tez aynı paragrafta “davet ile rapor ayrılmalıdır” derken, sözü yanlış mektuba koyarak **kendi ayrımını çiğniyordu**. Düzeltildi → ayrım güçlendi.

**b) Rakamın olgu sanılması — kendi hatam.** K24'te eklediğim *“Kûfe'de 18.000 biat varken”* cümlesi, tezin kuralını (rakam = iddia) çiğniyordu. Düzeltildi: *“18.000 **diye bildirilen**”*. Bu, **ekleme paragraflarının da denetim nesnesi olduğunu** kanıtladı: paragraf yazıldığı turda doğruydu, sonraki turda yanlış çıktı — çünkü 375 okunmuş, **348 okunmamıştı**.

**c) Yapısal:** 12.000 ile 18.000 arasındaki fark, “özet ↔ mektup” değil, **iki ayrı mektup**: 12.000'i bir **satın alınmış muhbir** (V, 347–348, `ثلاثة آلاف` dirhem) ulaştırıyor; 18.000 ise Müslim'in **kendi ağzından**, `الرائد لا يكذب أهله` güvencesiyle. Biri istihbarat, öteki propaganda. Arada Müslim'in yakalanması var → **artış fiziksel olarak mümkün değil**; artan şey biat değil iddia.

## 3. Yeni kural (bu turun asıl kazancı)

> **Bir sayfa numarası, bir iddianın doğruluğu hakkında hiçbir şey söylemez.**

V, 353 gerçekten vardı, gerçekten bir mektup içeriyordu, gerçekten “gel” diyordu — ve cümle yine de yanlıştı. Hata sayfada değil, **sayfanın hangi belgeye ait olduğundaydı**. Bu yüzden “sayfa mevcut” kontrolü yetmez; **“bu söz bu belgede mi”** kontrolü gerekir.

İkinci kural: **Varlık ≠ kimlik.** Önceki not *“kimlikleri teyit edilmemiştir”* diyordu. Oysa **teyit edilmişti** — teyidin sonucu “kimliği tespit edilemedi” çıkmıştı. Fark, iddiayı çürütmez ama **yanlış gerekçeyle** savunur; gerekçe çürüyünce iddia da düşmüş görünür.

## 4. Teslim (v8.4 · 10 Ekim 2026)

| | Dosya ID (00_GÜNCEL) |
|---|---|
| md | `11yiS_aqDz1P_aV4haZD3JkFvNeNJgto-` |
| pdf (109 s.) | `1illugkrpS0Y8Q_1cUvGw4DVGOH8mUe8a` |
| docx | `1_Wy0QT3csIazEu6VRUGgQsig9SHt_Z5p` |
| **gdoc** | `1aY-dUaMd0EMXK7grqozPgZ52cBsKmoq4uDDkLxAseTU` |
| 428 kayıtları (K1–13, 15–**29**) | `1h0XJrXIn2cLEbusk5Z92QYyqvRDEpGqm` |

428 md: **600.043 → 602.936 B**. Kayıtlar: **59.689 → 68.798 B** (`grep -c "^# Kayıt"` = **28**; K14 boşluğu **korundu**).

## 5. Sıradaki adımlar

1. **V, 386 Ferezdak — hâlâ düzeltilmedi.** En eski açık kalem.
2. **V, 393–395** — hiç açılmadı.
3. **`Tez 426` çerçevesi:** özgün katkı §1'e yazılmadı; v7.5 hâlâ teslim edilmedi (son teslim v7.4 görünüyor — **teyit edilmeli**).
4. **`eshia 5/391` chunk 2** — A zincirinin devamı okunmadı.
5. **V, 361–368 bandı** — “10.000 yok” hükmü için taranmalı.
6. **V, 348/352/375 için basılı görüntü** — elektronik [B] denetlendi, **görüntüyle karşılaştırma açık**.

---

# TUR 14 — İki sayfa kapanışı, bir karşı-örnek

**Kapanan:** V, 386 Ferezdak (12 turdur açık olan kalem) ve V, 393–395 (hiç açılmamış sayfalar).

## 1. Ferezdak: eksik alıntı değil, **iki ayrı versiyon**

Basılı V, 386 yaprağı okundu (`trm05_0385.png`). Görüldü ki tez, **iki ayrı rivayeti tek bir sözmüş gibi** aktarıyordu.

**1. Versiyon** — `أبو مخنف ← أبو جناب ← عدي بن حَرْمَلة ← عبد الله بن سليم والمُزَنِيّ`:
`قلوبُ الناس معك، وسيوفُهم مع بني أميّة، والقضاءُ ينزل من السماء` + `صدقتَ`

**2. Versiyon** — `هشام ← عوانة بن الحكم ← لَبَطة بن الفَرَزدق ← babası`:
Hüseyin **Mekke'den iki kılıç ve kalkanla** çıkarken; `لو لم أُعجل لأُخِذتُ` (“acele etmeseydim yakalanırdım”); sonra `القلوبُ معك، والسيوفُ مع بني أمية، والقضاءُ بيد الله` + `صدقتَ`

**Düzeltmeler:** (a) eksik üçüncü kalem her iki versiyonda da var; (b) tez `قلوب الناس` yazıyordu, basılı ikinci versiyon `القلوبُ`; (c) `[^311]` yeni dipnotla ikinci versiyon ayrıca korundu; (d) yeni `§1.7a` bölümü eklendi.

**Asıl bulgu:** `صدقت` tek başına alınınca Hüseyin'in **tefsiri** kayboluyor. Birinci versiyonda onaydan sonra devam var: `إن نزل القضاء بما نحبّ فنحمد الله… وإن حال القضاء دون الرجاء فلم يَعتَدِ مَن كان الحقُّ نيّتَه، والتقوى سريرتَه`. Yani Hüseyin teşhisi **onaylıyor ama kadere bağlıyor**. Tez tam bu ikinci yarıyı kesiyordu.

## 2. V, 393–395: tezin çerçevesine **karşı-örnek**

**Kays b. Müshir es-Saydevî.** İbn Ziyâd ona minberde Hüseyin'e sövmesini emreder; Kays **tam tersini** yapar: `إن هذا الحسين بن علي خير خلق الله، ابن فاطمة بنت رسول الله، وأنا رسوله إليكم` — sonra İbn Ziyâd'ı lanetler. Saraydan aşağı atılır, parçalanarak ölür.

**Neden karşı-örnek:** Tez “beyan ≠ taahhüt ≠ icra” ayrımını kurarken mesafeyi **zayıflık** gibi sunuyor. Burada beyan, tehdit altında **geri alınmayı reddedilen** beyandır ve bedeli hayattır — yani **beyanın kendisi icranın yerini tutmuş**. Sözün ağırlığı, söylendiği **koşulla** ölçülür.

**“Susma ≠ ret” kuralı genişledi.** Kays susaydı yaşardı, konuştu ve öldü. Yani aynı olayda susma ve konuşma **zıt yönde** anlam taşıyor. Yeni hâli: *Sessizlik, ancak konuşmanın mümkün **ve tehlikeli** olduğu yerde anlam kazanır.* Kural silinmedi, **koşula bağlandı**.

**Üç cevap (hepsi biat dışı):** (a) Muhammed b. el-Hanefiyye'nin gözyaşı — `فبكى حتى سُمعت وَكْفُ دموعه في الطَّست`; (b) Abdullah b. Mutî' el-Adevî'nin uyarısı — `لئن طلبتَ ما في أيدي بني أُميّة ليقتلنك`; (c) Kays'ın beyanı ve ölümü.

**Dördüncü kayıt (V, 393):** `رأس الجالوت` — “burada bir peygamber soyundan biri öldürülecek” beklentisi **İslâm dışı bir çevrede** de önceden vardı; hatta kendisi olmaktan korkuyordu (`كنت أخاف أن أكون أنا`). Bu, beklenti tartışmasına **kontrol grubu** sağlıyor — ama kişisel bir anı olduğu için “Yahudiler de bekliyordu” diye genellenemez.

## 3. Yeni kural

> **En verimli sayfalar, hiç açılmamış olanlardır.**

V, 393–395 “ikinci örgünün geçişi” diye ertelenmişti; açıldığında tezin ana çerçevesine karşı-örnek çıktı. Erteleme genellikle “burada bir şey yok” varsayımına dayanır — ve o varsayım **hiç sınanmamıştır**.

## 4. Teslim (v8.6 · 10 Ekim 2026)

| | Dosya ID (00_GÜNCEL) |
|---|---|
| md (617.980 B) | `1lASZIjuKazOhsTHkpWrE_K7LG9iw4qtI` |
| pdf (112 s.) | `1UB3ws8OkOtmWROcLxBZvVjAtZfVKa3Q_` |
| docx | `1EefZbcBF4jKK8wsUclDcQKq9M0g2wR1n` |
| **gdoc** | `1M17yZbx3aZYkJGIDz-V_wkjLEKKOS_JjN2CpuCK14BA` |
| 428 kayıtları (K1–13, 15–**31**) | `1VAIufFYEhAoOqUw59Ahl6qMUUB70eSP1` |

Dipnot sayısı: **311 → 313**. v8.4 ve v8.5 dosyaları 99'a taşındı.

## 5. Sıradaki adımlar

1. **`Tez 426` çerçevesi** — **en büyük açık kalem.** v7.5 hâlâ teslim edilmedi (son teslim v7.4); özgün katkı §1'e yazılmadı. İki turdur erteleniyor.
2. **`eshia 5/391` chunk 2** — A zincirinin devamı.
3. **V, 361–368 bandı** — “10.000 yok” hükmü için.
4. **Basılı görüntü eksikleri:** V, 348/352/375 (Tur 13) + V, 393–395 (Tur 14). Dördü de [B] elektronik metinden doğrulandı, **görüntüyle karşılaştırma açık**.
5. **Notion** — hiç kullanılmadı; istenirse kayıt özetleri oraya da açılabilir.

---

# TUR 15 — Çerçeve ilk kez teslim edildi

**Kapanan:** Üç turdur açık olan kalem — “çerçevenin özgün katkısını yazmak”. Yazıldı **ve çerçeve ilk kez Drive'a yüklendi**.

## 1. Hedef değişti: §1 değil **§2.0** — ve gerekçesi

Hafızada “§1” yazıyordu. Ancak `§1` (satır 15) **iki dış PDF'in kullanımına** ayrılmış; oraya katkı yazmak, katkıyı başka yazarların metinlerinin içine gömerdi. `§2` **yöntem** bölümü. Katkı beyanı, araç kullanılmadan **önce** gelmeli. Bu yüzden `§2.0` açıldı, `§2`'nin (satır 59) önüne kondu.

Bu bir **hedef değişikliğidir, görev tamamlanması değil.** Kullanıcı isterse taşınabilir.

## 2. Yazılan: 5 katkı + 6 sınır

**Katkılar:** (1) üç katmanın ayrı kanıt eşikleri — tezin kanıt-düzeyi kuralı Kur'an ve kuram katmanlarına **sıkılaştırılarak** taşınır; (2) **“ne söylemez” notu** — çerçevenin en özgün aracı, tezin “susma ≠ ret” kuralının olumlu hâli; (3) rakip açıklamalar tablosu — psikolojik açıklama **eşit sırada**, son sırada değil; (4) sayı karıştırma yasağının üç katmana yayılması; (5) Tez 428 ile hizalama (§2.1.1 ve §1.8 artık **öneri değil örtüşme**).

**Sınırlar:** ayet tarihî kaynak değil; laboratuvar 680'e taşınmaz; topluluğa kalıcı teşhis konmaz; “psikolojik olarak şöyleydi” denmez; kuramların ana eserleri varsayılmaz; karşılaştırma bir sıralama değil.

**Tek cümle:** *Bu çerçeve, Kur'an kıssalarını ve modern grup kuramlarını Kerbelâ anlatısının **kanıtı** yapmaz; onları, anlatının **hangi soruları sorulabilir kıldığını** ve **hangi soruları sormadığını** göstermek için kullanır.*

Genişletmenin yönü **tek taraflı**: çerçeve tezin iddialarını güçlendirmez, **sınırlarını** görünür kılar.

## 3. Yöntemsel ders

**Bir katkıyı yazmak, onu büyütmek değildir — ama sınırlarını da yazmak gerekir.** Beş katkıya altı sınır eşlik ediyor. Bu, tezin “uydurma hükmü kurulmaz” kuralının çerçeve düzeyindeki karşılığı: bir aracın gücünü ilan etmek, sınırını ilan etmeden **eksik** kalır.

## 4. Teslim (v7.6 · 10 Ekim 2026)

| | Dosya ID (00_GÜNCEL) |
|---|---|
| md (235.737 B) | `1Bdix1yBZ-olablEVWtRStOPRYgdZpo1K` |
| pdf (48 s.) | `17w3UC0IGzlkpIa1XpWNA7j1CMgeE0D2B` |
| docx | `1bQVb-tH9TazlkNmkcYSXQcf0ReGM-Mk3` |
| **gdoc** | `1pzr37hSnR1X18sgxml22IWcUcu3TFgxppvnS0OnHDZw` |
| 426 kayıtları (K1–**31**) | `1aBgVEzAf6PVfcdoQPWUCPE6RGCl1bqJn` |

Yedek: `_YEDEK_426_v75.md` [GÜNCEL: repodan kaldırıldı (Takip 9 hijyeni); Drive kopyası: Tez426_Cerceve_v7.5_SUPERSEDED.md] (230.384 B).

## 5. Sıradaki adımlar

1. **`eshia 5/391` chunk 2** — A zincirinin devamı (iki turdur açık).
2. **V, 361–368 bandı** — “10.000 yok” hükmü için.
3. **Basılı görüntü eksikleri:** V, 348/352/375 (Tur 13) + V, 393–395 (Tur 14).
4. **Çerçevenin kalan üç işi** (§2.0'da yazılı): Kur'an karşılaştırmaları, modern kuram yerleştirmesi, kaynak tenkidi (§4.6).
5. **Memorial/denetim turu:** Tez 428'in tamamı baştan sona “hangi iddia hangi sayfaya dayanıyor” haritasıyla taranmadı. 313 dipnot var; bunların bir kısmının sayfası hâlâ görüntüyle teyitli değil.

---

# TUR 15 (ek) — V, 391 ikinci yarı: tezin “sessizlik” sahnesi

`eshia 5/391` chunk 2 açıldı (iki turdur açık). Yarım sayfa, tezin **dört** yerine dokunuyor.

## (a) `يا خيلَ الله اركبي` — cevapsız nida

İbn Ziyâd, Hânî'nin ölümünden sonra münadi çağırtıyor: “Ey Allah'ın atlıları, atlarınıza!” **Kimse cevap vermiyor.** Ve kayıt ekliyor: `فظنّ أنه في ملأ من الناس` — “halktan kalabalık içinde olduğunu **sandı**.”

**Tezin “susma ≠ ret” kuralının en güçlü tarihî örneği — ama beklenen tarafta değil.** Burada susan **iktidardır**, destekçiler değil. Ve metin sessizliği reddiye olarak değil, **iktidarın yanılgısı** olarak kaydediyor. Yani aynı sessizlik hem **ret** hem **yanlış okuma** olabiliyor.

## (b) Meşaleyle sayım — sayının üretim biçimi

Cami karanlık, “kimse görünmüyor.” Üzerine **çatı söktürülüyor**, **ateşli kaplarla** bakılıyor: `فإذا قريب خمسين رجلاً`.

Tezin sayı katmanlarına **dördüncü tür** ekleniyor:

| Sayı | Üretim | Kapsam |
|---|---|---|
| 12.000 | satın alınmış **muhbir** | biat defteri |
| 18.000 | Müslim'in **kendi ağzı** | mektup |
| 100.000 | **iki zincir, iki yön** | mektup |
| **~50** | **çatı söküldü, meşaleyle sayıldı** | **tek cami, tek gece** |

“Elli” bir kayıt değil, **bir ölçüm prosedürüdür** — ve prosedürün kendisi (çatı sökme + meşale) o gecenin ne kadar karanlık olduğunu anlatır.

## (c) Hilâl b. Yesâf — çözülme sayıdan **önce**

`فحدّثني هلال بن يساف` → hangi yola gitseler `ذهبت منهم طائفة`. **Zincirin içinde bir görgü tanığı.**

Tezin “tek ihanet anı değil” tezini doğruluyor: dağılma **sokak sokak**. **Ama sınır:** kayıt **neden** ayrıldıklarını söylemiyor. **Nerede** var, **niçin** yok. Korku yorumu tezin kendi çıkarımı olur.

## (d) `تميّزوا أرباعاً أرباعاً` — tasnif silaha dönüşüyor

Her grup **kendi `rub'`unun başına** gidiyor, sonra karşılarına çıkanla savaşıyor. Tez `رءوس الأرباع` listesini V, 369 için zaten kullanıyor (`[^118]`); burada **uygulandığı an** var. Kişi kalabalığın içinde değil, **kayıtlı bir grubun içinde** — sayım kimin kimden olduğunu görünür kılıyor, görünür olan **bölünebilir** hâle geliyor.

## Yeni kural

> **Sayfa düzeyinde tamamlanma, satır düzeyinde eksikliği gizler.**

V, 391 birinci yarısı (100.000) Tur 11'de teze girmiş, ikinci yarı **hiç okunmamıştı** — ama sayfa “okundu” listesindeydi.

## Teslim (v8.7 · 23 Kasım 2026)

| | Dosya ID (00_GÜNCEL) |
|---|---|
| md (624.335 B) | `1pIG1prPpD_vC5H44REh_LouHJbcQHaxp` |
| pdf (113 s.) | `1bDauoy4Ghp98JX6FAUH6xefm2KWLP5xE` |
| docx | `1fivGwrvdUlzHLaWb4X5W-j6X5RZpqyYT` |
| **gdoc** | `1qTJFZhZuhGON8MxAzZq15Yjr7t5h1HZ0QZR5fPmWcSY` |
| 428 kayıtları (K1–13, 15–**32**) | `1lBd6cHDXsiYmFDj4lvT5XjDtM3rgkxsF` |
| Çerçeve v7.6 | md `1Bdix1yBZ-olablEVWtRStOPRYgdZpo1K` · pdf `17w3UC0IGzlkpIa1XpWNA7j1CMgeE0D2B` · gdoc `1pzr37hSnR1X18sgxml22IWcUcu3TFgxppvnS0OnHDZw` |
| 426 kayıtları K1–31 | `1aBgVEzAf6PVfcdoQPWUCPE6RGCl1bqJn` |
| Devir notu v5 | `1JegntRUPxaGaBaQz8OV1WtRTMpipe-60` |

**Tarih notu — dikkat.** Sistem talimatındaki “bugün 10 Ekim 2026” ile ortam saati (**23 Kasım 2026**) çelişiyor. Tezdeki erişim tarihleri 7 Ekim – 16 Kasım aralığında; **ortam saatiyle tutarlı, o yüzden değiştirilmedi.** Bu turdan sonraki dosya adlarında tarih verilmedi. Karar kullanıcıya aittir.

## Sıradaki adımlar

1. **V, 361–368 bandı** — “10.000 yok” hükmü için (üç turdur açık).
2. **Basılı görüntü eksikleri:** V, 348/352/375 + V, 391 (ikinci yarı) + V, 393–395. Beş kalem, hepsi [B] elektronik metinden doğrulandı, **görüntüyle karşılaştırma açık**.
3. **Dipnot haritası:** 314 dipnotun hangisinin sayfası **görüntüyle** teyitli, hangisi yalnız elektronik — tam döküm çıkarılmadı.
4. **Çerçevenin kalan üç işi:** Kur'an karşılaştırmaları, modern kuram yerleştirmesi, kaynak tenkidi (§4.6).

---

# TUR 16 — Basılı arşiv bulundu: 38 turluk borç kapandı

**Kullanıcı `dn760007.eu.archive.org/0/items/WAQ17280/` bağlantısını verdi.** Bu, taramalarımızın kaynak arşivi: Taberî, thk. Muhammed Ebü'l-Fazl İbrâhim, **Dâru'l-Maârif, 2. baskı**, *Zehâiru'l-Arab 30*.

## 1. Erişim — çalışan ve çalışmayan yollar

**Çalışan (kullan):**
```
https://ia801902.us.archive.org/BookReader/BookReaderImages.php?zip=/33/items/WAQ17280/trm05_jp2.zip&file=trm05_jp2/trm05_{YAPRAK}.jp2&id=WAQ17280&scale=1&rotate=0
```
→ JPEG, 1829×2659, ~500 KB.

**Çalışmayan (denemeyin):** `.../page/n{N}.jpg` — her numaraya **aynı kapak görüntüsünü** veriyor. `dn760007` üzerinden `/page/` → 404. **Hız:** `dn760007` ~9 KB/s; `archive.org` yönlendirmesi ~235 KB/s.

**Sayfa eşleme:** `trm05_page_numbers.json` → **18 hedefin 18'inde `basılı = yaprak + 1`**. Tezin kuralı doğru, istisnasız.

## 2. Görüntüden teyit edilen altı sayfa

| Sayfa | Yaprak | Sonuç |
|---|---|---|
| V, 348 | 0347 | `اثنا عشر ألفاً`, `ثلاثة آلاف`, `فإنّ أمرنا لم يستحكم بعد`, **`ويأمره بالقدوم`** — doğru |
| V, 352 | 0351 | `إنه ليس علينا إمام`, `ثلاثة وخمسين صحيفة` — **“353” hatası kesinleşti** |
| V, 375 | 0374 | `بايعه ثمانية عشر ألفاً` — doğru |
| V, 391 | 0390 | İki zincir, `يا خيلَ الله اركبي`, `تميّزوا أرباعاً` — doğru |
| V, 394 | 0393 | `صفر سنة 61` ↔ `عاشوراء سنة 61` — **çelişki** |
| V, 395 | 0394 | Kays sahnesi, `يوم التروية` — doğru |

## 3. Kendi hatam — `حرادي`

Tur 15'te `حرادي` kelimesini **“ateşli demir kaplar / meşaleler”** diye okumuş, sahneyi **ışıtma** olarak kurmuştum ve “temkinli okunmalıdır” notu düşmüştüm.

**Basılı V, 391'in kendi dipnotu:**
> `في اللسان عن ابن الأعرابي: «يقال لخُشب السقف الروافد، وما يُلقى عليها من أطنان القصب حرادي»`
> “Çatı kerestesine *revâfid*, üzerine atılan **kamış demetlerine** *harâdî* denir.”

Yani sahne **yakma**, ışıtma değil: çatı sökülür, **kamış demetleri tutuşturulur**. Düzeltildi.

**Ders — bu turun en acı olanı:** *Temkin notu hatayı önlemiyor, yalnız itiraf ediyor.* Doğru hamle “temkinli okunmalıdır” yazmak değil, **kaynağın kendi dipnotunu okumaktır**. Ve: **elektronik metin dipnotu taşımıyorsa, o metin sayfanın tamamı değildir.**

## 4. Üç yeni bulgu (teze işlendi: §1.8b, §1.8c)

**(a) Tarih çelişkisi (V, 394).** Aynı sayfada `صفر سنة إحدى وستين` ile `يوم عاشوراء سنة إحدى وستين` — aralarında ~iki ay. Metin **düzeltmiyor**. Tez tek tarih yazamaz.

**(b) Üçüncü mektup (V, 395).** Müslim ölümünden **20 gece önce**: `فإنّ الرائد لا يكذب أهله، إنّ جمعَ أهل الكوفة معك` — **rakam yok**. 12.000 → 18.000 → (sayısız): bir artış değil, bir **erime**.

**(c) Çıkış tarihi (V, 395).** `وقد شخصتُ إليكم من مكة **يوم التروية**` = **8 Zilhicce**. `لو لم أُعجل لأُخِذتُ` ile birlikte, çıkışın bir **kaçış** olduğu iki yerden doğrulanıyor.

**(d) Ek — 12.000 ile 18.000 aynı sahneye bağlı.** V, 348: `فتحوّل مسلم ... إلى منزل هانئ بن عروة، وكتب ... ببيعة اثني عشر ألفاً`. V, 375: `وقد كان مسلم بن عقيل حين تحوّل إلى دار هانئ بن عروة وبايعه ثمانية عشر ألفاً، قدّم كتاباً`. **İkisi de Hânî'nin evine taşınma anına bağlanıyor.** Bu, Kayıt 29'daki “iki ayrı mektup” tespitini **güçlendiriyor**: aynı sahne, iki rakam.

## 5. Teslim (v8.8 · 23 Kasım 2026)

| | Dosya ID (00_GÜNCEL) |
|---|---|
| md (632.811 B) | `1uqzafuTF1RI2qxj4vR6PkeUr6qhBRsD7` |
| pdf (114 s.) | `1a95FQEZ-HVgfJ80kRHu2zQvp9Ixg2Stm` |
| docx | `1P4o3yNg5jpud4li6afOgaVpzL5M3nl_j` |
| **gdoc** | `1fgw9RP_g1alHACTePTxhnofiT8rcYgUfgWv4srOILmg` |
| 428 kayıtları (K1–13, 15–**33**) | `1LNEVvIX5T7nXUaTsPWIxQFkIyB80nZBq` |

Dipnot: **314 → 316**. Yeni bölümler: §1.8b, §1.8c. Görüntüler: `/home/user/taberi_V_yeni/`.

## 6. Sıradaki adımlar

1. **V, 361–368 bandı** — “10.000 yok” hükmü. **Artık görüntüden yapılabilir** (yapraklar 0360–0367).
2. **Kalan dipnotların görüntü teyidi** — 316 dipnotun kaçı yalnız elektronik, tam döküm çıkarılmadı. Artık arşiv erişimi var.
3. **`Tez426` çerçevesi** — kalan üç iş (§2.0'da yazılı).
4. **Ferezdak 2. versiyonun isnadı** — `هشام` (V, 386, y. 0385) ve `عوانة بن الحكم` ricâl teyidi yapılmadı.
