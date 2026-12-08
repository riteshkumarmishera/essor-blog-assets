import random
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

W, H = 1536, 864

def map_pin(d, a):
    return f'''<path d="M50 8 C28 8 12 24 12 46 C12 68 50 92 50 92 C50 92 88 68 88 46 C88 24 72 8 50 8 Z" fill="{d}"/>
<circle cx="50" cy="46" r="18" fill="{a}"/>
<circle cx="50" cy="46" r="7" fill="#FFFFFF"/>'''

def shield_check(d, a):
    return f'''<path d="M50 6 L86 20 L86 48 C86 72 68 86 50 94 C32 86 14 72 14 48 L14 20 Z" fill="{d}"/>
<path d="M33 50 L46 63 L68 36" fill="none" stroke="{a}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'''

def magnifier(d, a):
    return f'''<circle cx="42" cy="42" r="24" fill="none" stroke="{d}" stroke-width="10"/>
<circle cx="42" cy="42" r="14" fill="{a}" opacity=".35"/>
<rect x="60" y="56" width="14" height="34" rx="7" fill="{d}" transform="rotate(-45 67 73)"/>'''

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
    bg1="#4C6FFF", bg2="#3450C7", blob="rgba(255,255,255,.14)",
    icons=[map_pin("#1E2E7A", "#F5A524"), shield_check("#1E2E7A", "#38D17A"), magnifier("#1E2E7A", "#1E2E7A")],
    conf=["#FFFFFF", "#FFD27A", "#1E2E7A"], seed=72)

name = "dispensary-seo-featured"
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
arr = np.array(im)
near_white = np.all(arr > 240, axis=-1).mean()
print("near-white pixel share:", round(near_white, 4))
assert near_white >= 0.12, "visual weight check failed"
print("ok")
