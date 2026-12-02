# -*- coding: utf-8 -*-
# Tez419_R2_uygulanmis_taslak.md — Madde 1–7 uygulaması (özgün dosya dokunulmaz)
import os
src = os.path.join(os.path.dirname(__file__), 'uploads', 'Biat Ayrımı İşlenmiş Tez 419.md')
dst = os.path.join(os.path.dirname(__file__), 'Tez419_R2_uygulanmis_taslak.md')
s = open(src, encoding='utf-8').read()

def rep(old, new, expected, label):
    global s
    n = s.count(old)
    if n < expected:
        print(f'!! {label}: {n} vuruş, beklenen {expected} — ATLANDI')
        return
    s = s.replace(old, new, expected)
    print(f'ok {label} ({n} vuruş, {expected} değişiklik)')

rep('Bu kaydın kendi yayıncı ve baskı tarihi doğrulanmamıştır.',
    "Bu kaydın kendi yayıncı ve baskı tarihi doğrulanmamıştır. 10 Kasım 2026'da platformun künye (شناسنامه) sayfası okunmuştur; kaydın arkasındaki baskı Beyrut, el-A'lâmî Müessesesi neşri olarak beyan edilir ve Brill-1879 karşılaştırma ibaresi bu baskının unvan beyanıdır; beyanın sahibi platform değil baskının kendisidir ve ibare bağımsız olarak doğrulanmamıştır.",
    1, 'E1-Madde1')

rep('Cilt ve sayfa numaraları birbirine taşınmaz; kısa ifade farkları da korunur.',
    "Cilt ve sayfa numaraları birbirine taşınmaz; kısa ifade farkları da korunur. Bu sayfaların basılı karşılığı 10 Kasım 2026'da saptanmıştır: pasaj Brill neşrinin Secunda Series I, ss. 347–348'indedir (s. 347'nin sayfa kafasında hicrî yıl 60 başı ve 'ما تنظرون بسلمى' cümlesi görüntüden okunmuştur); [C]'nin numaralandırması el-A'lâmî baskısına aittir.",
    1, 'E2-Madde2')

rep('biçimindedir. Bu karşılaştırma bütün metnin harf düzeyinde özdeşliğini veya',
    "biçimindedir. Bu lafz basılı Brill metninde de 'ما تنظرون' biçimindedir; neşrin apparatus'ı O nüshasının 'تنظرون' okunuşunu ayrıca işler ve AM (Gotha f. 14r + Berlin f. 17v) nüshaları 'لمسلمى' kelimesini üç Basiṭ mısrasıyla tasdikler; [G]'deki تنتظرون farkı bu pasajın apparatus'ında karşılıksızdır (10 Kasım 2026 görüntü okuması). Bu karşılaştırma bütün metnin harf düzeyinde özdeşliğini veya",
    1, 'E3-Madde3')

rep('\\[C: basılı neşir kimliği kesinleşmemiştir\\]',
    "\\[C: basılı neşir kimliği 10.11.2026'da platform künyesinden Beyrut, el-A'lâmî Müessesesi baskısı olarak okunmuştur; bu beyan bağımsız doğrulama değildir ve cilt/sayfa numaraları bu baskının kendi numaralandırmasıdır; pasajın basılı karşılığı Secunda Series I 347–348'tür\\]",
    1, 'E4-Madde4')

rep('Basılı neşir kimliği kesinleşmemiştir; \\[B\\] kaydının künyesi ve sayfalaması bu metne taşınmamıştır.',
    "Basılı neşir kimliği platform künyesine göre el-A'lâmî (Beyrut) baskısıdır (10.11.2026 künye okuması; bağımsız doğrulama yapılmamıştır); \\[B\\] kaydının künyesi ve sayfalaması bu metne taşınmamıştır.",
    2, 'E5-Madde5')

rep("basılı sayfa görüntüsü denetimi yapılmış sayılmaz. 3 Kasım 2026’da kitabın künye kartı",
    "basılı sayfa görüntüsü denetimi yapılmış sayılmaz. 10 Kasım 2026’da [C] pasajının basılı Brill karşılığı Secunda Series I ss. 347–348 olarak saptanmış ve s. 347–348 görüntüleri bu sınırlı pasaj için okunmuştur; bu denetim [C] e-metninin bütününe veya el-A’lâmî baskısının Brill ile özdeşliğine genellenmez. 3 Kasım 2026’da kitabın künye kartı",
    1, 'E6-Madde6')

rep('Neşir bilgisi platform kaydından alınmıştır.',
    "Neşir bilgisi platform kaydından alınmıştır. Neşrin mukaddimesinde (2. baskı, iç ss. 23–24) redaktörlerin sekiz kaynaklı temel beyanı bulunur: Wüstenfeld'in Göttingen 1276 H/1862 baskısı (Suhaylî yazmasına dayanır), Bûlâk 1259 H baskısı, Teymûriyye Kütüphanesi yazması (I. cüz, eksik), Ravḍu'l-Unf kenarına basılmış 1332 H/1914 metni, Dārü'l-Kütüb'teki üç el yazması (al-Qāsim b. Zayd, 1144 H; Muḥammad b. Ibrâhîm el-Şâfiʿî, ö. 749 H; anonim iki cüz) ve Khayriyya Matbaası 1329 H baskısı; karşılaştırma esası 'Mısır nüshası'dır. Bu beyan 10 Kasım 2026'da neşrin elektronik mukaddimesinden okunmuştur; beyan, nüshaların bağımsız denetimi değildir.",
    1, 'E7-Madde7')

header = ('<!-- UYGULAMA NOTU (10.11.2026): Bu dosya, Tez419_R2_duzeltme_listesi.md\'deki Madde 1–7 '
          'önerilerinin uygulanmış ÇALIŞMA KOPYASIDIR; özgün tez dosyası (uploads/) dokunulmadan bırakılmıştır. '
          'Yapılan: 5 ekleme ([C] kaynak kaydı üç adet; [G] kaydı; İbn Hişâm kaynakçası) + 2 yer-değişikliği '
          '(kaynakça [C] etiketi; dipnot ^98/^99). Madde 8 gereği Belâzürî/Zekkâr/Halîfe bölümlerine dokunulmadı. -->\n\n')
open(dst, 'w', encoding='utf-8').write(header + s)
print('kaydedildi:', dst)
