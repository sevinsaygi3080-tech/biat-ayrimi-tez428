# -*- coding: utf-8 -*-
"""Yaprak-okuma hazirlik: vol7 XML peek (148-152, 276-278) + kompozitler + blank-testi."""
import os
import xml.etree.ElementTree as ET
from PIL import Image

D = "/home/user/degoje_txt"
S = "/home/user/scratch_iiif"

# 1) vol7 XML peek (silmeden once amaclarini gormek icin)
try:
    tree = ET.parse(os.path.join(D, "vol7_djvu.xml"))
    objs = list(tree.getroot().iter("OBJECT"))
    for i in [148, 149, 150, 151, 152, 276, 277, 278]:
        ws = [w.text or "" for w in objs[i - 1].iter("WORD")]
        print("OBJ %d:" % i, " ".join(ws[:18]))
except Exception as e:
    print("XML peek hatasi:", e)

# 2) baladhuri_leaf5 blank-testi (24 KB -> muhtemelen bos)
im = Image.open(os.path.join(D, "baladhuri_leaf5.jpg")).convert("L")
small = im.resize((60, 100))
px = list(small.getdata())
mean = sum(px) / len(px)
var = sum((p - mean) ** 2 for p in px) / len(px)
print("baladhuri_leaf5 size=%s var=%.1f (dusuk var=bos)" % (im.size, var))

# 3) comp_vol4: on-madde sayfalari (ust %55), genislik 1000
def strips(name, files, crop_frac, target_w):
    parts = []
    for f in files:
        im = Image.open(os.path.join(D, f)).convert("RGB")
        w, h = im.size
        c = im.crop((0, 0, w, int(h * crop_frac)))
        if c.width > target_w:
            c = c.resize((target_w, int(c.height * target_w / c.width)), Image.LANCZOS)
        parts.append((f, c))
    W = max(c.size[0] for _, c in parts)
    H = sum(c.size[1] + 26 for _, c in parts) + 8 * (len(parts) - 1)
    canvas = Image.new("RGB", (W, H), "white")
    from PIL import ImageDraw
    d = ImageDraw.Draw(canvas)
    y = 0
    for f, c in parts:
        d.rectangle([0, y, W, y + 22], fill=(20, 20, 20))
        d.text((8, y + 4), f, fill="white")
        canvas.paste(c, (0, y + 26))
        y += 26 + c.size[1] + 8
    out = os.path.join(S, name)
    canvas.save(out, quality=92)
    print(out, canvas.size)

for f in ["vol4_leaf8.jpg", "vol4_leaf9.jpg", "vol4_leaf11.jpg", "vol4_leaf12.jpg"]:
    print(f, Image.open(os.path.join(D, f)).size)

strips("comp_vol4.jpg", ["vol4_leaf9.jpg", "vol4_leaf11.jpg", "vol4_leaf12.jpg"], 0.55, 1000)

# 4) hisham p11+p12 (tam sayfa, w 950) ve p13 (w 950)
strips("comp_hisham_a.jpg", ["hisham01_p11.png", "hisham01_p12.png"], 1.0, 950)
strips("comp_hisham_b.jpg", ["hisham01_p13.png"], 1.0, 950)

# 5) vol7 leaf150-151 ust yarilar (kafa-yonetimi icin)
strips("comp_v7_150151.jpg", ["vol7_leaf150.jpg", "vol7_leaf151.jpg"], 0.35, 1100)
