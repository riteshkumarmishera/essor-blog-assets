import math
from playwright.sync_api import sync_playwright
from PIL import Image
import os

W, H = 1536, 864
OUT = "./out_cafe/"
os.makedirs(OUT, exist_ok=True)

INK = "#3A2418"
SUB = "#8A6D5B"
BROWN = "#6F4E37"
CREAM = "#E8C9A0"

def coffee_cup(d, a):
    return f'''<path d="M28 30 H68 L65 70 C65 80 58 86 48 86 C38 86 31 80 31 70 Z" fill="{d}"/>
<path d="M32 35 H64 L61.5 68 C61.5 75 56 80 48 80 C40 80 34.5 75 34.5 68 Z" fill="{a}"/>
<path d="M68 38 C80 38 80 58 68 58" stroke="{d}" stroke-width="6" fill="none"/>
<path d="M40 18 C38 24 44 26 42 32" stroke="{d}" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M52 18 C50 24 56 26 54 32" stroke="{d}" stroke-width="4" fill="none" stroke-linecap="round"/>'''

def coffee_bean(d, a):
    return f'''<ellipse cx="50" cy="50" rx="30" ry="40" fill="{d}" transform="rotate(20 50 50)"/>
<path d="M50 14 C44 30 44 70 50 86" stroke="{a}" stroke-width="6" fill="none" transform="rotate(20 50 50)"/>'''

def wifi_laptop(d, a):
    return f'''<rect x="22" y="40" width="56" height="34" rx="4" fill="{d}"/>
<rect x="27" y="45" width="46" height="24" fill="{a}"/>
<rect x="14" y="74" width="72" height="8" rx="4" fill="{d}"/>
<path d="M40 30 Q50 18 60 30" stroke="{d}" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M45 24 Q50 18 55 24" stroke="{d}" stroke-width="5" fill="none" stroke-linecap="round"/>
<circle cx="50" cy="35" r="3" fill="{d}"/>'''

def badge(svg, left, top, rot, z):
    return f'''<div class="badge" style="left:{left}px;top:{top}px;transform:rotate({rot}deg);z-index:{z}">
<svg viewBox="0 0 100 100">{svg}</svg></div>'''

def featured_page():
    import random
    random.seed(88)
    bg1, bg2, blob = "#8A5A3A", "#4A2E1C", "rgba(255,255,255,.14)"
    confetti_colors = ["#FFFFFF", "#E8C9A0", "#C98A4B"]
    d_ic, a_ic = "#4A2E1C", "#E8C9A0"
    icons = [coffee_cup(d_ic, a_ic), coffee_bean(d_ic, a_ic), wifi_laptop(d_ic, a_ic)]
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
        ("best coffee shop near me", 49500),
        ("coffee shop with wifi near me", 14800),
        ("dog friendly coffee shop near me", 12100),
        ("specialty coffee shop near me", 2900),
    ]
    maxroot = math.sqrt(items[0][1])
    maxlen = 760
    k = maxlen / maxroot

    rows = ""
    top = 150
    row_h = 130
    axis_x = 600
    for i, (label, vol) in enumerate(items):
        y = top + i * row_h
        length = k * math.sqrt(vol)
        cx = axis_x + length
        rows += f'''
<text x="{axis_x - 24}" y="{y+6}" text-anchor="end" font-size="27" fill="{INK}" font-family="Arial, sans-serif" font-weight="600">{label}</text>
<line x1="{axis_x}" y1="{y}" x2="{cx}" y2="{y}" stroke="{BROWN}" stroke-width="6" stroke-linecap="round"/>
<circle cx="{cx}" cy="{y}" r="15" fill="{BROWN}"/>
<text x="{cx + 26}" y="{y+8}" font-size="26" fill="{INK}" font-family="Arial, sans-serif" font-weight="700">{vol:,}/mo</text>
'''

    svg = f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="60" font-size="34" font-family="Arial, sans-serif" font-weight="700" fill="{INK}">Where coffee drinkers actually search</text>
<text x="60" y="94" font-size="22" font-family="Arial, sans-serif" fill="{SUB}">U.S. monthly search volume, Ubersuggest, December 2026</text>
<line x1="{axis_x}" y1="{top - 60}" x2="{axis_x}" y2="{top + (len(items)-1)*row_h + 50}" stroke="#E5D9CE" stroke-width="2"/>
{rows}
</svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    html1 = featured_page()
    open(OUT + "cafe-seo-featured.html", "w").write(html1)
    pg.set_content(html1)
    pg.screenshot(path=OUT + "cafe-seo-featured.png")
    br.close()

svg2, w2, h2 = lollipop_chart()
html2 = f'<!doctype html><html><body style="margin:0">{svg2}</body></html>'
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": w2, "height": h2})
    open(OUT + "cafe-seo-demand-chart.html", "w").write(html2)
    pg.set_content(html2)
    pg.screenshot(path=OUT + "cafe-seo-demand-chart.png")
    br.close()

im1 = Image.open(OUT + "cafe-seo-featured.png").convert("RGB")
im1.save(OUT + "cafe-seo-featured.webp", quality=90)
im2 = Image.open(OUT + "cafe-seo-demand-chart.png").convert("RGB")
im2.save(OUT + "cafe-seo-demand-chart.webp", quality=92)
print("ok")
