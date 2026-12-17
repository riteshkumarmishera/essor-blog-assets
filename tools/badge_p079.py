import random
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

W, H = 1536, 864

def house(d, a):
    return f'''<polygon points="50,8 94,46 84,46 84,92 16,92 16,46 6,46" fill="{d}"/>
<rect x="40" y="58" width="20" height="34" rx="3" fill="{a}"/><rect x="22" y="54" width="12" height="12" rx="2" fill="{a}"/><rect x="66" y="54" width="12" height="12" rx="2" fill="{a}"/>
<rect x="66" y="14" width="10" height="20" fill="{d}"/>'''

def key(d, a):
    return f'''<circle cx="32" cy="36" r="24" fill="none" stroke="{d}" stroke-width="13"/>
<circle cx="32" cy="36" r="9" fill="{a}"/>
<rect x="54" y="30" width="38" height="13" rx="2" fill="{d}"/>
<rect x="80" y="43" width="9" height="16" fill="{d}"/>
<rect x="68" y="43" width="9" height="11" fill="{d}"/>'''

def sign(d, a):
    return f'''<rect x="44" y="42" width="9" height="52" fill="{d}"/>
<rect x="12" y="8" width="76" height="36" rx="5" fill="{a}"/>
<rect x="12" y="8" width="76" height="36" rx="5" fill="none" stroke="{d}" stroke-width="5"/>
<rect x="24" y="20" width="52" height="9" rx="4.5" fill="{d}" opacity=".55"/>'''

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
    bg1="#1D4ED8", bg2="#1E3A8A", blob="rgba(255,255,255,.14)",
    icons=[house("#172554", "#FBBF24"), sign("#172554", "#FBBF24"), key("#172554", "#93C5FD")],
    conf=["#FFFFFF", "#FBBF24", "#93C5FD"], seed=79)

name = "/home/claude/essor-blog-assets/images/seo-for-real-estate-agents-featured"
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
