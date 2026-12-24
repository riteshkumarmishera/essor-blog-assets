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
    return f'''<rect x="18" y="62" width="64" height="18" rx="4" fill="{d}"/>
<rect x="28" y="42" width="44" height="18" rx="4" fill="{a}"/>
<rect x="38" y="24" width="24" height="16" rx="4" fill="{d}"/>
<rect x="47" y="12" width="6" height="12" fill="{a}"/>
<circle cx="50" cy="10" r="4" fill="{a}"/>
<circle cx="30" cy="51" r="3" fill="{d}"/>
<circle cx="70" cy="51" r="3" fill="{d}"/>'''

def bread_loaf(d, a):
    # oblong domed loaf with 3 diagonal slash marks, on a cutting board line
    return f'''<rect x="10" y="68" width="80" height="8" rx="4" fill="{a}"/>
<path d="M18 68 C18 36 34 20 50 20 C66 20 82 36 82 68 Z" fill="{d}"/>
<path d="M32 52 L42 32" stroke="{a}" stroke-width="5" stroke-linecap="round"/>
<path d="M48 50 L56 28" stroke="{a}" stroke-width="5" stroke-linecap="round"/>
<path d="M64 52 L72 34" stroke="{a}" stroke-width="5" stroke-linecap="round"/>'''

def badge(svg, left, top, rot, z):
    return f'''<div class="badge" style="left:{left}px;top:{top}px;transform:rotate({rot}deg);z-index:{z}">
<svg viewBox="0 0 100 100">{svg}</svg></div>'''

def featured_page():
    random.seed(89)
    bg1, bg2, blob = "#B23A6B", "#6B1A3E", "rgba(255,255,255,.14)"
    confetti_colors = ["#FFFFFF", "#F8C8DC", "#E8A6C2"]
    d_ic, a_ic = "#6B1A3E", "#F8C8DC"
    icons = [cupcake(d_ic, a_ic), tiered_cake(d_ic, a_ic), bread_loaf(d_ic, a_ic)]
    dots = ""
    for _ in range(26):
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 300 < x < 1240 and 140 < y < 720:
            continue
        s = random.choice([7, 9, 11, 13])
        c = random.choice(confetti_colors)
        dots += f'<div class="dot" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{c}"></div>'
    b = (badge(icons[0], 230, 360, -10, 2) +
         badge(icons[1], 610, 140, 5, 1) +
         badge(icons[2], 1000, 350, 9, 3))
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
    open(OUT + "bakery-seo-featured-v2.html", "w").write(html)
    pg.set_content(html)
    pg.screenshot(path=OUT + "bakery-seo-featured-v2.png")
    br.close()

im = Image.open(OUT + "bakery-seo-featured-v2.png").convert("RGB")
im.save(OUT + "bakery-seo-featured-v2.webp", quality=90)

near_white = sum(1 for px in im.getdata() if all(c > 240 for c in px))
print("near_white_share:", round(near_white / (im.width * im.height), 3), "(target >= 0.12)")
print("ok")
