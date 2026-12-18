import random
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

W, H = 1536, 864

def newspaper(d, a):
    return f'''<rect x="8" y="14" width="84" height="72" rx="4" fill="{d}"/>
<rect x="14" y="20" width="72" height="16" rx="2" fill="{a}"/>
<rect x="14" y="42" width="30" height="24" rx="2" fill="{a}" opacity=".9"/>
<rect x="48" y="42" width="38" height="5" rx="2.5" fill="{a}"/>
<rect x="48" y="51" width="38" height="5" rx="2.5" fill="{a}"/>
<rect x="48" y="60" width="28" height="5" rx="2.5" fill="{a}"/>
<rect x="14" y="70" width="72" height="5" rx="2.5" fill="{a}" opacity=".7"/>
<rect x="46" y="14" width="4" height="72" fill="{d}" opacity=".3"/>'''

def link_chain(d, a):
    return '''<path d="M40 60 L60 40" stroke="%s" stroke-width="12" stroke-linecap="round"/><rect x="6" y="48" width="44" height="28" rx="14" fill="none" stroke="%s" stroke-width="11" transform="rotate(-35 28 62)"/><rect x="50" y="24" width="44" height="28" rx="14" fill="none" stroke="%s" stroke-width="11" transform="rotate(-35 72 38)"/>''' % (d, d, a)

def house(d, a):
    return f'''<polygon points="50,8 94,46 84,46 84,92 16,92 16,46 6,46" fill="{d}"/>
<rect x="40" y="58" width="20" height="34" rx="3" fill="{a}"/><rect x="22" y="54" width="12" height="12" rx="2" fill="{a}"/><rect x="66" y="54" width="12" height="12" rx="2" fill="{a}"/>
<rect x="66" y="14" width="10" height="20" fill="{d}"/>'''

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

DARK = "#500724"
ACCENT = "#FBBF24"

d = dict(
    bg1="#BE185D", bg2="#831843", blob="rgba(255,255,255,.14)",
    icons=[newspaper(DARK, ACCENT), link_chain(DARK, ACCENT), house(DARK, "#F9A8D4")],
    conf=["#FFFFFF", "#FBBF24", "#F9A8D4"], seed=81)

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    html = page(d["bg1"], d["bg2"], d["blob"], d["icons"], d["conf"], d["seed"])
    open("real-estate-link-building-featured.html", "w").write(html)
    pg.set_content(html)
    pg.screenshot(path="real-estate-link-building-featured.png")
    br.close()

im = Image.open("real-estate-link-building-featured.png").convert("RGB")
arr = np.array(im)
near_white = np.all(arr > 240, axis=-1)
print("near-white ratio:", near_white.mean())
print("ok")
