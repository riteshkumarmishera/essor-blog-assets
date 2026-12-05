import random
from playwright.sync_api import sync_playwright

W, H = 1536, 864
OUT = "./"

def magnifier(d, a):
    return f'''<circle cx="42" cy="42" r="24" fill="none" stroke="{d}" stroke-width="10"/>
<circle cx="42" cy="42" r="14" fill="{a}" opacity=".35"/>
<rect x="60" y="56" width="14" height="34" rx="7" fill="{d}" transform="rotate(-45 67 73)"/>'''

def rocket(d, a):
    return f'''<path d="M50 6 C66 18 72 42 68 62 L58 62 L58 78 L42 78 L42 62 L32 62 C28 42 34 18 50 6 Z" fill="{d}"/>
<circle cx="50" cy="38" r="10" fill="{a}"/>
<path d="M32 62 L18 82 L38 72 Z" fill="{a}"/>
<path d="M68 62 L82 82 L62 72 Z" fill="{a}"/>
<path d="M44 78 L40 94 L50 86 L60 94 L56 78 Z" fill="{a}" opacity=".85"/>'''

def dollar_coin(d, a):
    return f'''<circle cx="50" cy="50" r="42" fill="{d}"/>
<circle cx="50" cy="50" r="34" fill="none" stroke="{a}" stroke-width="5" stroke-dasharray="6 6"/>
<text x="50" y="66" font-size="50" font-weight="800" fill="{a}" text-anchor="middle" font-family="Arial">$</text>'''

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

designs = {
    "seo-for-startups-featured": dict(
        bg1="#6D5DF5", bg2="#3F2FB0", blob="rgba(255,255,255,.13)",
        icons=[rocket("#241B6B", "#F5A524"), magnifier("#241B6B", "#241B6B"), dollar_coin("#241B6B", "#F5A524")],
        conf=["#FFFFFF", "#FFD27A", "#241B6B"], seed=67),
}

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    for name, d in designs.items():
        html = page(d["bg1"], d["bg2"], d["blob"], d["icons"], d["conf"], d["seed"])
        open(OUT + name + ".html", "w").write(html)
        pg.set_content(html)
        pg.screenshot(path=OUT + name + ".png")
    br.close()
print("ok")
