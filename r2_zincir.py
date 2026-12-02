# -*- coding: utf-8 -*-
"""n582-583 zincir-esleme: vol7_djvu.xml bas-yuruyusu.
Bilinen cerceve (kayit 28): yaprak 362-368 = basili 344-350 TERS-TERTIB;
n364=348, n365=347, n363=349, n362=350, n368=344.
Hedef: 575-595 penceresinde yil-kafalari («سنة» + rakam) ve sayfa rakamlari.
"""
import xml.etree.ElementTree as ET

path = "/home/user/degoje_txt/vol7_djvu.xml"
tree = ET.parse(path)
root = tree.getroot()
objs = root.findall("BODY/OBJECT") or list(root.iter("OBJECT"))
print("total OBJECTs:", len(objs))

# 0) anahtar-kelimeler tum kitapta hangi yapraklarda
KEYS = ["متعقل", "معقل", "الرياحي", "حجار", "ابجر", "الحجر"]
for i, obj in enumerate(objs):
    ws = " ".join(w.text or "" for w in obj.iter("WORD"))
    hits = [k for k in KEYS if k in ws]
    if hits:
        print("KEYHIT leaf %d (idx %d): %s" % (i + 1, i, ",".join(hits)))

# 1) bilinen cerceve 360-368 + hedef pencere 576-594: kafa (ilk 20 kelime)
for i, obj in enumerate(objs):
    leaf = i + 1
    if (360 <= leaf <= 368) or (576 <= leaf <= 594):
        ws = [w.text or "" for w in obj.iter("WORD")]
        print("--- leaf %d (idx %d) words=%d" % (leaf, i, len(ws)))
        print("HEAD:", " ".join(ws[:20]))

# 2) tam satirlar 580-586
print()
print("=== FULL LINES 580-586 ===")
for i, obj in enumerate(objs):
    leaf = i + 1
    if 580 <= leaf <= 586:
        print("===== leaf %d" % leaf)
        for line in obj.iter("LINE"):
            txt = " ".join(w.text or "" for w in line.findall("WORD"))
            if txt.strip():
                print(txt)
