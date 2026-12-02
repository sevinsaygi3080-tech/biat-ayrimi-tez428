# -*- coding: utf-8 -*-
"""vol7_djvu.xml: tum taramalarin yil-kafasi haritasi.
Her taramanin ilk 12 kelimesinde 'سنة' varsa ardindaki rakam-kelimeyi yaz."""
import xml.etree.ElementTree as ET
import re

tree = ET.parse("/home/user/degoje_txt/vol7_djvu.xml")
objs = list(tree.getroot().iter("OBJECT"))
print("total", len(objs))

def digits_only(s):
    # sadece Arap-Hinti rakamlar ve nokta
    m = re.fullmatch(r"[٠-٩.,ءۀ]+", s or "")
    return bool(m) and any(ch in "٠١٢٣٤٥٦٧٨٩" for ch in s)

rows = []
for i, obj in enumerate(objs):
    ws = [w.text or "" for w in obj.iter("WORD")]
    head = ws[:14]
    yr = None
    for j, w in enumerate(head):
        if w and "سنة" in w:
            # ardindaki ilk rakamli kelime (0-3 kelime ileride)
            for k in range(j, min(j + 4, len(head))):
                if head[k] and any(ch in "٠١٢٣٤٥٦٧٨٩" for ch in head[k]) and len(head[k]) <= 8:
                    yr = head[k]
                    break
            break
    if yr:
        rows.append((i + 1, yr))

for i, yr in rows:
    print(i, yr)
print("yil-kafali tarama sayisi:", len(rows))
