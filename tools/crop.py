"""Crop one region of one photo and enlarge it, for close reading by eye.
usage: python3 -I tools/crop.py <in.jpg> <out.jpg> x0 y0 x1 y1 [scale]"""
import sys
from PIL import Image, ImageOps
a = sys.argv
im = Image.open(a[1]).convert("RGB")
x0, y0, x1, y1 = map(int, a[3:7]); s = float(a[7]) if len(a) > 7 else 3
c = im.crop((x0, y0, x1, y1))
c = ImageOps.autocontrast(c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS), cutoff=1)
c.save(a[2], quality=92)
