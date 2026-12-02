# -*- coding: utf-8 -*-
"""vol7 kafa-kompozitleri: her taramanin ust seridi (yil-kafasi + sayfa rakami).
Yeni pencere: tarama 576-586. Iki grup kompozit (okunabilirlik icin kucuk gruplar)."""
from PIL import Image, ImageDraw

BASE = "/home/user/scratch_iiif"
groups = {
    "compA": [576, 578, 579, 581],
    "compB": [582, 583, 586],
}
TOP = 340
LABEL_H = 30
SEP = 8

for name, ks in groups.items():
    strips = []
    for k in ks:
        im = Image.open(f"{BASE}/k{k}.jpg")
        w, h = im.size
        st = im.crop((0, 0, w, TOP)).convert("RGB")
        strips.append((k, st))
    W = max(st.size[0] for _, st in strips)
    H = sum(st.size[1] + LABEL_H for _, st in strips) + SEP * (len(strips) - 1)
    canvas = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(canvas)
    y = 0
    for k, st in strips:
        d.rectangle([0, y, W, y + LABEL_H - 4], fill=(20, 20, 20))
        d.text((8, y + 6), f"TARAMA _0{k}  (top {TOP}px, 1x)", fill="white")
        canvas.paste(st, (0, y + LABEL_H))
        y += LABEL_H + st.size[1] + SEP
    out = f"{BASE}/{name}.jpg"
    canvas.save(out, quality=92)
    print(out, canvas.size)
