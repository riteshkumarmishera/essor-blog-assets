from playwright.sync_api import sync_playwright
from PIL import Image
import os, random

W, H = 1536, 864
OUT = "./out_bakery_featured/"
os.makedirs(OUT, exist_ok=True)

def cupcake(d, a):
    return f'''<path d="M30 48 L70 48 L64 86 C64 92 36 92 36 86 Z" fill="{d}"/>
<path d="M50 14 C30 14 24 34 32 44 C40 38 60 38 68 44 C76 34 70 14 50 14 Z" fill="{a}"/>
<circle cx="50" cy="10" r="5" fill="{a}"/>'''

def tiered_cake(d, a):
    return f'''<rect x="22" y="58" width="56" height="20" rx="4" fill="{d}"/>
<rect x="32" y="38" width="36" height="20" rx="4" fill="{a}"/>
<rect x="40" y="20" width="20" height="18" rx="4" fill="{d}"/>
<rect x="46" y="10" width="8" height="10" fill="{a}"/>
<circle cx="50" cy="8" r="4" fill="{a}"/>'''

def rolling_pin(d, a):
    return f'''<rect x="30" y="42" width="40" height="16" rx="8" fill="{d}"/>
<rect x="14" y="46" width="16" height="8" rx="4" fill="{a}"/>
<rect x="70" y="46" width="16" height="8" rx="4" fill="{a}"/>
<circle cx="14" cy="50" r="6" fill="{d}"/>
<circle cx="86" cy="50" r="6" fill="{d}"/>'''

def badge(svg, left, top, rot, z):
    return f'''<div class="badge" style="left:{left}px;top:{top}px;transform:rotate({rot}deg);z-index:{z}">
<svg viewBox="0 0 100 100">{svg}</svg></div>'''

def featured_page():
    random.seed(89)
    bg1, bg2, blob = "#B23A6B", "#6B1A3E", "rgba(255,255,255,.14)"
    confetti_colors = ["#FFFFFF", "#F8C8DC", "#E8A6C2"]
    d_ic, a_ic = "#6B1A3E", "#F8C8DC"
    icons = [cupcake(d_ic, a_ic), tiered_cake(d_ic, a_ic), rolling_pin(d_ic, a_ic)]
    dots = ""
    for _ in range(26):
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 300 < x < 1240 and 140 < y < 720:
            continue
        s = random.choice([7, 9, 11, 13])
        c = random.choice(confetti_colors)
        dots += f'<div class="dot" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{c}"></div>'
    b = (badge(icons[0], 250, 330, -9, 2) +
         badge(icons[1], 618, 150, 4, 1) +
         badge(icons[2], 980, 320, 8, 3))
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0}}
.c{{width:{W}px;height:{H}px;position:relative;overflow:hidden;background:linear-gradient(135deg,{bg1},{bg2})}}
.blob{{position:absolute;border-radius:50%;background:{blob}}}
.dot{{position:absolute;border-radius:50%}}
.badge{{position:absolute;width:310px;height:310px;border-radius:68px;background:#fff;
box-shadow:0 28px 60px rgba(0,0,0,.28);display:flex;align-items:center;justify-content:center}}
.badge svg{{width:200px;height:200px}}
</style></head><body><div class="c">
<div class="blob" style="width:620px;height:620px;left:-200px;top:-260px"></div>
<div class="blob" style="width:700px;height:700px;right:-220px;bottom:-330px"></div>
<div class="blob" style="width:220px;height:220px;left:760px;top:600px;opacity:.6"></div>
{dots}{b}</div></body></html>'''

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    html = featured_page()
    open(OUT + "bakery-seo-featured.html", "w").write(html)
    pg.set_content(html)
    pg.screenshot(path=OUT + "bakery-seo-featured.png")
    br.close()

im = Image.open(OUT + "bakery-seo-featured.png").convert("RGB")
im.save(OUT + "bakery-seo-featured.webp", quality=90)

near_white = sum(1 for px in im.getdata() if all(c > 240 for c in px))
print("near_white_share:", round(near_white / (im.width * im.height), 3), "(target >= 0.12)")
print("ok")
