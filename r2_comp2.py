# -*- coding: utf-8 -*-
"""comp: baslik (2+3), kafa 362-367, ve yeni kafalarin 2x rakam-zoomu (576,578,582,586)."""
from PIL import Image, ImageDraw

BASE = "/home/user/scratch_iiif"

def comp(name, items, top, scale=1, sep=8, box=None):
    strips = []
    for label, f in items:
        im = Image.open(f"{BASE}/{f}")
        if box:
            im = im.crop(box)
        if scale != 1:
            im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)
        strips.append((label, im.convert("RGB")))
    W = max(st.size[0] for _, st in strips)
    H = sum(st.size[1] + 30 for _, st in strips) + sep * (len(strips) - 1)
    canvas = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(canvas)
    y = 0
    for label, st in strips:
        d.rectangle([0, y, W, y + 26], fill=(20, 20, 20))
        d.text((8, y + 5), label, fill="white")
        canvas.paste(st, (0, y + 30))
        y += 30 + st.size[1] + sep
    canvas.save(f"{BASE}/{name}.jpg", quality=92)
    print(name, canvas.size)

# 1) baslik sayfalari ust bolum
comp("comp_title", [("TARAMA_002 ust1300", "k2.jpg"), ("TARAMA_003 ust1300", "k3.jpg")], 1300, 1, box=(0, 0, 2050, 1300))
# 2) kayit-28 kafalari
comp("compC362_365", [("TARAMA_0362", "k362.jpg"), ("TARAMA_0363", "k363.jpg"), ("TARAMA_0365", "k365.jpg")], 340)
comp("compD366_367", [("TARAMA_0366", "k366.jpg"), ("TARAMA_0367", "k367.jpg")], 340)
# 3) yeni kafalarin 2x zoomu (yil+sayfa bolgesi)
comp("comp_zoom", [("TARAMA_0576 2x", "k576.jpg"), ("TARAMA_0578 2x", "k578.jpg"),
                   ("TARAMA_0582 2x", "k582.jpg"), ("TARAMA_0586 2x", "k586.jpg")], 0, 2, box=(150, 130, 1000, 330))
