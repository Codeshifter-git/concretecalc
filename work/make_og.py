#!/usr/bin/env python3
"""Generate og.png (1200x630) in concretecalc. brand style.
Run: python3 work/make_og.py  (needs Pillow + Montserrat static fonts)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = Path.home() / "workspace" / "fonts" / "brand"
INK = (17, 17, 17)
ACCENT = (59, 0, 201)
BODY = (85, 85, 85)
LAV = (217, 222, 255)

img = Image.new("RGB", (1200, 630), (255, 255, 255))
d = ImageDraw.Draw(img)

# dashed concentric rings, right side bleeding off edge
cx, cy = 1020, 315
for r in (170, 280, 400, 530):
    for a in range(0, 360, 4):
        import math
        x1 = cx + r * math.cos(math.radians(a)); y1 = cy + r * math.sin(math.radians(a))
        x2 = cx + r * math.cos(math.radians(a + 2)); y2 = cy + r * math.sin(math.radians(a + 2))
        d.line([x1, y1, x2, y2], fill=LAV, width=3)
d.ellipse([cx - 8, cy - 288, cx + 8, cy - 272], fill=ACCENT)
d.ellipse([cx + 392, cy - 8, cx + 408, cy + 8], fill=ACCENT)

# brand mark
d.rounded_rectangle([90, 84, 162, 156], radius=20, fill=INK)
f_mark = ImageFont.truetype(str(FONTS / "Montserrat-Static-600.ttf"), 34)
d.text((126, 120), "cc", font=f_mark, fill=(255, 255, 255), anchor="mm")
f_brand = ImageFont.truetype(str(FONTS / "Montserrat-Static-800.ttf"), 44)
d.text((182, 120), "concretecalc", font=f_brand, fill=INK, anchor="lm")
w = d.textlength("concretecalc", font=f_brand)
d.text((182 + w, 120), ".", font=f_brand, fill=ACCENT, anchor="lm")

f_h = ImageFont.truetype(str(FONTS / "Montserrat-Static-800.ttf"), 84)
d.text((90, 240), "Concrete Calculator.", font=f_h, fill=INK)
d.text((90, 340), "How much do you need?", font=f_h, fill=ACCENT)

f_sub = ImageFont.truetype(str(FONTS / "Montserrat-Static-400.ttf"), 34)
d.text((90, 472), "Cubic yards, bags, weight and cost.", font=f_sub, fill=BODY)
d.text((90, 522), "Free. No sign-up. A product of Hastle.", font=f_sub, fill=BODY)

img.save(ROOT / "og.png")
print("wrote", ROOT / "og.png")
