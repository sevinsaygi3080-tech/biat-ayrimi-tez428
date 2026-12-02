#!/usr/bin/env python3
"""Tez 428 — dipnot bütünlük denetimi.

Kullanım:
    python3 tools/check_footnotes.py "teslim/Biat Ayrımı İşlenmiş Tez 428.md"

Kontroller:
  1. Dipnot tanımları 1..N sıralı mı?
  2. Yetim dipnot var mı (tanımlı ama atıf yok)?
  3. Tanımsız atıf var mı (atıf var ama tanım yok)?
  4. Yalnız tanımda geçen numara var mı (çift tanım)?

Çıkış kodu: 0 = temiz, 1 = sorun var.
"""
import io
import re
import sys


def denetle(yol):
    s = io.open(yol, encoding="utf-8").read()

    tanimlar = [int(x) for x in re.findall(r'^\[\^(\d+)\]:', s, re.M)]
    tanim_kumesi = set(map(str, tanimlar))
    atiflar = re.findall(r'\[\^(\d+)\](?!:)', s)
    atif_kumesi = set(atiflar)

    print(f"dosya      : {yol}")
    print(f"boyut      : {len(s.encode('utf-8')):,} B")
    print(f"dipnot     : {len(tanimlar)}")
    print(f"atıf       : {len(atiflar)} (benzersiz {len(atif_kumesi)})")

    hata = []

    # 1) sıralılık
    beklenen = list(range(1, len(tanimlar) + 1))
    if tanimlar != beklenen:
        eksik = sorted(set(beklenen) - set(tanimlar))
        fazla = sorted(set(tanimlar) - set(beklenen))
        hata.append(f"sıralı değil — eksik: {eksik}, fazla: {fazla}")
        print(f"sıralı     : HAYIR  eksik={eksik} fazla={fazla}")
    else:
        print(f"sıralı     : evet (1..{len(tanimlar)})")

    # 2) yetim
    yetim = sorted(tanim_kumesi - atif_kumesi, key=int)
    if yetim:
        hata.append(f"yetim dipnot: {yetim}")
        print(f"yetim      : {yetim}")
    else:
        print("yetim      : yok")

    # 3) tanımsız
    tanimsiz = sorted(atif_kumesi - tanim_kumesi, key=int)
    if tanimsiz:
        hata.append(f"tanımsız atıf: {tanimsiz}")
        print(f"tanımsız   : {tanimsiz}")
    else:
        print("tanımsız   : yok")

    # 4) çift tanım
    from collections import Counter
    cift = [k for k, v in Counter(tanimlar).items() if v > 1]
    if cift:
        hata.append(f"çift tanım: {cift}")
        print(f"çift tanım : {cift}")
    else:
        print("çift tanım : yok")

    print()
    if hata:
        print("SONUÇ: HATA")
        for h in hata:
            print("  -", h)
        return 1
    print("SONUÇ: TEMİZ")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(denetle(sys.argv[1]))
