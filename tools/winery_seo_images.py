import math
from playwright.sync_api import sync_playwright
from PIL import Image

W, H = 1536, 864
OUT = "./out_winery/"
import os
os.makedirs(OUT, exist_ok=True)

INK = "#2A1A12"
SUB = "#8A6D5B"
WINE = "#6E1E3A"
GOLD = "#C9A227"

def grape_cluster(d, a):
    return f'''<circle cx="50" cy="30" r="11" fill="{d}"/>
<circle cx="38" cy="44" r="11" fill="{d}"/>
<circle cx="62" cy="44" r="11" fill="{d}"/>
<circle cx="30" cy="58" r="11" fill="{d}"/>
<circle cx="50" cy="58" r="11" fill="{d}"/>
<circle cx="70" cy="58" r="11" fill="{d}"/>
<circle cx="40" cy="72" r="11" fill="{d}"/>
<circle cx="60" cy="72" r="11" fill="{d}"/>
<path d="M50 30 L50 12" stroke="{a}" stroke-width="5" stroke-linecap="round"/>
<path d="M50 14 Q62 8 66 16" stroke="{a}" stroke-width="5" fill="none" stroke-linecap="round"/>'''

def wine_glass(d, a):
    return f'''<path d="M30 10 H70 C70 34 62 46 50 50 C38 46 30 34 30 10 Z" fill="{d}"/>
<path d="M33 16 H67 C66 32 59 42 50 46 C41 42 34 32 33 16 Z" fill="{a}"/>
<rect x="47" y="50" width="6" height="28" fill="{d}"/>
<rect x="34" y="78" width="32" height="8" rx="4" fill="{d}"/>'''

def barrel(d, a):
    return f'''<rect x="22" y="22" width="56" height="60" rx="18" fill="{d}"/>
<rect x="22" y="38" width="56" height="8" fill="{a}"/>
<rect x="22" y="60" width="56" height="8" fill="{a}"/>
<ellipse cx="50" cy="22" rx="28" ry="8" fill="{a}" opacity=".5"/>'''

def badge(svg, left, top, rot, z):
    return f'''<div class="badge" style="left:{left}px;top:{top}px;transform:rotate({rot}deg);z-index:{z}">
<svg viewBox="0 0 100 100">{svg}</svg></div>'''

def featured_page():
    import random
    random.seed(87)
    bg1, bg2, blob = "#5C1530", "#2E0A1A", "rgba(255,255,255,.12)"
    confetti_colors = ["#FFFFFF", "#C9A227", "#8A2846"]
    d_ic, a_ic = "#2E0A1A", "#C9A227"
    icons = [grape_cluster(d_ic, a_ic), wine_glass(d_ic, a_ic), barrel(d_ic, a_ic)]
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

def lollipop_chart():
    # Real customer-facing demand data (Ubersuggest, US monthly volume, Dec 2026)
    items = [
        ("wine tasting near me", 60500),
        ("wedding venue winery", 2900),
        ("wine club membership", 1900),
        ("winery events near me", 1600),
        ("vineyard tours near me", 480),
    ]
    maxroot = math.sqrt(items[0][1])
    maxlen = 760
    k = maxlen / maxroot

    rows = ""
    top = 130
    row_h = 110
    axis_x = 560
    for i, (label, vol) in enumerate(items):
        y = top + i * row_h
        length = k * math.sqrt(vol)
        cx = axis_x + length
        rows += f'''
<text x="{axis_x - 24}" y="{y+6}" text-anchor="end" font-size="27" fill="{INK}" font-family="Arial, sans-serif" font-weight="600">{label}</text>
<line x1="{axis_x}" y1="{y}" x2="{cx}" y2="{y}" stroke="{WINE}" stroke-width="6" stroke-linecap="round"/>
<circle cx="{cx}" cy="{y}" r="15" fill="{WINE}"/>
<text x="{cx + 26}" y="{y+8}" font-size="26" fill="{INK}" font-family="Arial, sans-serif" font-weight="700">{vol:,}/mo</text>
'''

    svg = f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="60" font-size="34" font-family="Arial, sans-serif" font-weight="700" fill="{INK}">Where wine buyers actually search</text>
<text x="60" y="94" font-size="22" font-family="Arial, sans-serif" fill="{SUB}">U.S. monthly search volume, Ubersuggest, December 2026</text>
<line x1="{axis_x}" y1="{top - 60}" x2="{axis_x}" y2="{top + (len(items)-1)*row_h + 50}" stroke="#E5D9CE" stroke-width="2"/>
{rows}
</svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    html1 = featured_page()
    open(OUT + "winery-seo-featured.html", "w").write(html1)
    pg.set_content(html1)
    pg.screenshot(path=OUT + "winery-seo-featured.png")
    br.close()

svg2, w2, h2 = lollipop_chart()
html2 = f'<!doctype html><html><body style="margin:0">{svg2}</body></html>'
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": w2, "height": h2})
    open(OUT + "winery-seo-demand-chart.html", "w").write(html2)
    pg.set_content(html2)
    pg.screenshot(path=OUT + "winery-seo-demand-chart.png")
    br.close()

im1 = Image.open(OUT + "winery-seo-featured.png").convert("RGB")
im1.save(OUT + "winery-seo-featured.webp", quality=90)
im2 = Image.open(OUT + "winery-seo-demand-chart.png").convert("RGB")
im2.save(OUT + "winery-seo-demand-chart.webp", quality=92)
print("ok")
