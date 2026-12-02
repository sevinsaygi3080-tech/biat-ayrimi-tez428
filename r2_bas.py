# -*- coding: utf-8 -*-
"""vol7_djvu.xml: OBJECT #1-8 (cilt basi/title) + #355-372 kafa-penceresi (kayit 28 yeniden-okuma icin) + #369-375 bas kelimeleri."""
import xml.etree.ElementTree as ET

tree = ET.parse("/home/user/degoje_txt/vol7_djvu.xml")
objs = list(tree.getroot().iter("OBJECT"))

def head(i, n=22):
    ws = [w.text or "" for w in objs[i - 1].iter("WORD")]
    return " ".join(ws[:n])

print("=== CILT BASI (tarama 1-6) ===")
for i in range(1, 7):
    print("-- tarama %d:" % i, head(i, 30))

print()
print("=== tarama 355-375 KAFALAR ===")
for i in range(355, 376):
    print("-- tarama %d:" % i, head(i))
