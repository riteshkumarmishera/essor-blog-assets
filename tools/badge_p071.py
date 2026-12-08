import random
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

W, H = 1536, 864

def hard_hat(d, a):
    return f'''<path d="M50 18 C74 18 90 38 90 60 L90 68 L10 68 L10 60 C10 38 26 18 50 18 Z" fill="{d}"/>
<rect x="6" y="66" width="88" height="11" rx="5.5" fill="{a}"/>
<path d="M50 18 L50 6" stroke="{a}" stroke-width="7" stroke-linecap="round"/>'''

def blueprint(d, a):
    return f'''<rect x="18" y="14" width="62" height="68" rx="5" fill="{d}"/>
<path d="M30 28 H68 M30 42 H68 M30 56 H54" stroke="{a}" stroke-width="5" stroke-linecap="round"/>
<rect x="58" y="60" width="11" height="36" rx="5.5" fill="{a}" transform="rotate(35 63.5 78)"/>'''

def crane(d, a):
    return f'''<rect x="18" y="42" width="20" height="46" fill="{d}"/>
<rect x="44" y="20" width="20" height="68" fill="{d}"/>
<rect x="70" y="54" width="16" height="34" fill="{d}"/>
<path d="M54 20 L54 6 L82 6" fill="none" stroke="{a}" stroke-width="6" stroke-linecap="round"/>
<circle cx="82" cy="6" r="5" fill="{a}"/>'''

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
    bg1="#D97706", bg2="#7C2D12", blob="rgba(255,255,255,.14)",
    icons=[hard_hat("#431407", "#FDE68A"), blueprint("#431407", "#FDBA74"), crane("#431407", "#FDE68A")],
    conf=["#FFFFFF", "#FDE68A", "#431407"], seed=71)

name = "seo-for-construction-companies-featured"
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
