import random
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

W, H = 1536, 864

def plane(d, a):
    return f'''<path d="M50 4 L58 34 L86 46 L86 54 L58 48 L54 76 L68 86 L68 92 L50 86 L32 92 L32 86 L46 76 L42 48 L14 54 L14 46 L42 34 Z" fill="{d}"/>
<circle cx="50" cy="50" r="4" fill="{a}"/>'''

def suitcase(d, a):
    return f'''<rect x="16" y="34" width="68" height="54" rx="8" fill="{d}"/>
<rect x="36" y="18" width="28" height="18" rx="4" fill="none" stroke="{d}" stroke-width="6"/>
<rect x="16" y="52" width="68" height="10" fill="{a}"/>
<rect x="46" y="34" width="8" height="54" fill="{a}"/>'''

def palm(d, a):
    return f'''<path d="M50 94 L50 44" stroke="{d}" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M50 46 C30 36 14 40 6 30 C22 26 38 34 50 46" fill="{d}"/>
<path d="M50 46 C70 36 86 40 94 30 C78 26 62 34 50 46" fill="{d}"/>
<path d="M50 44 C38 30 24 28 14 16 C32 16 46 26 50 44" fill="{a}"/>
<path d="M50 44 C62 30 76 28 86 16 C68 16 54 26 50 44" fill="{a}"/>
<path d="M50 44 C50 26 56 16 56 6 C44 12 42 28 50 44" fill="{a}"/>'''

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
    bg1="#9A3412", bg2="#7C2D12", blob="rgba(255,255,255,.14)",
    icons=[plane("#9A3412", "#FDBA74"), suitcase("#78350F", "#FDE68A"), palm("#166534", "#86EFAC")],
    conf=["#FFFFFF", "#FDE68A", "#FB923C"], seed=75)

name = "travel-seo-featured"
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
