import random
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

W, H = 1536, 864

def droplet(d, a):
    return f'''<path d="M50 8 C50 8 78 46 78 66 C78 84 65 96 50 96 C35 96 22 84 22 66 C22 46 50 8 50 8 Z" fill="{d}"/>
<path d="M36 64 C36 74 42 80 50 80" stroke="{a}" stroke-width="6" fill="none" stroke-linecap="round"/>'''

def flame(d, a):
    return f'''<path d="M50 6 C58 24 72 30 72 50 C72 72 60 94 40 94 C20 94 10 76 10 60 C10 46 20 40 24 30 C26 40 32 42 34 36 C30 24 36 12 50 6 Z" fill="{d}"/>
<path d="M44 56 C44 66 50 72 50 80 C58 74 60 64 54 56 C50 60 48 58 44 56 Z" fill="{a}"/>'''

def air_mover(d, a):
    return f'''<rect x="12" y="46" width="76" height="40" rx="8" fill="{d}"/>
<circle cx="50" cy="40" r="26" fill="{a}" stroke="{d}" stroke-width="6"/>
<path d="M50 24 Q58 32 50 40 Q42 48 50 56 Q58 48 50 40 Q42 32 50 24" fill="{d}"/>
<path d="M14 92 Q20 84 26 92" stroke="{a}" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M30 96 Q36 86 42 96" stroke="{a}" stroke-width="5" fill="none" stroke-linecap="round"/>'''

def badge(svg, left, top, rot, z):
    return f'''<div class="badge" style="left:{left}px;top:{top}px;transform:rotate({rot}deg);z-index:{z}">
<svg viewBox="0 0 100 100">{svg}</svg></div>'''

def page(bg1, bg2, blob, icons, confetti_colors, seed):
    random.seed(seed)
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

d = dict(
    bg1="#0C4A6E", bg2="#164E63", blob="rgba(255,255,255,.14)",
    icons=[droplet("#0C4A6E", "#7DD3FC"), flame("#7C2D12", "#FDBA74"), air_mover("#0C4A6E", "#BAE6FD")],
    conf=["#FFFFFF", "#7DD3FC", "#FDBA74"], seed=74)

name = "restoration-seo-featured"
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    html = page(d["bg1"], d["bg2"], d["blob"], d["icons"], d["conf"], d["seed"])
    open(name + ".html", "w").write(html)
    pg.set_content(html)
    pg.screenshot(path=name + ".png")
    br.close()

im = Image.open(name + ".png").convert("RGB")
im.save(name + ".jpg", quality=90)
im.save(name + ".webp", quality=90)
arr = np.array(im)
near_white = np.all(arr > 240, axis=-1).mean()
print("near-white pixel share:", round(near_white, 4))
assert near_white >= 0.12, "visual weight check failed"
print("ok")
