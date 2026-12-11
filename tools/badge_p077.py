import random
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

W, H = 1536, 864

def house(d, a):
    return f'''<polygon points="50,8 94,46 84,46 84,92 16,92 16,46 6,46" fill="{d}"/>
<rect x="40" y="58" width="20" height="34" rx="3" fill="{a}"/><rect x="22" y="54" width="12" height="12" rx="2" fill="{a}"/><rect x="66" y="54" width="12" height="12" rx="2" fill="{a}"/>
<rect x="66" y="14" width="10" height="20" fill="{d}"/>'''

def clipboard_chart(d, a):
    return f'''<rect x="18" y="12" width="64" height="80" rx="10" fill="{d}"/>
<rect x="34" y="6" width="32" height="14" rx="6" fill="{a}"/>
<rect x="28" y="34" width="44" height="42" rx="6" fill="#FFFFFF" opacity=".9"/>
<polyline points="34,62 44,50 52,58 64,42" fill="none" stroke="{a}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'''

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
    bg1="#6D28D9", bg2="#4C1D95", blob="rgba(255,255,255,.14)",
    icons=[house("#3B0764", "#FBBF24"), clipboard_chart("#3B0764", "#FBBF24"), magnifier("#3B0764", "#C4B5FD")],
    conf=["#FFFFFF", "#FBBF24", "#C4B5FD"], seed=77)

name = "seo-for-home-inspectors-featured"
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
