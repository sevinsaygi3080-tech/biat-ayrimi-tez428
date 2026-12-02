# -*- coding: utf-8 -*-
"""vol7_djvu.xml: kafasinda rakam-kelime iceren taramalar (yil + sayfa adaylari)."""
import xml.etree.ElementTree as ET
import re

tree = ET.parse("/home/user/degoje_txt/vol7_djvu.xml")
objs = list(tree.getroot().iter("OBJECT"))

def dig(s):
    return bool(s) and any(ch in "٠١٢٣٤٥٦٧٨٩" for ch in s)

out = []
for i, obj in enumerate(objs):
    ws = [w.text or "" for w in obj.iter("WORD")]
    head = ws[:14]
    digwords = [(j, w) for j, w in enumerate(head) if dig(w)]
    if digwords:
        # rakam-kelimeyi ve bir onceki kelimeyi (yil-kelimesi adayi) goster
        ctx = []
        for j, w in digwords:
            prev = head[j - 1] if j > 0 else ""
            ctx.append("%s[%s]" % (prev, w))
        out.append((i + 1, " ".join(ctx)))

for i, c in out:
    print(i, c)
print("rakamli-kafa sayisi:", len(out), "/", len(objs))
