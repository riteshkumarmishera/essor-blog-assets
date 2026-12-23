import random
from playwright.sync_api import sync_playwright

W, H = 1536, 864
OUT = "./out_insurance/"
import os
os.makedirs(OUT, exist_ok=True)

def shield_check(d, a):
    return f'''<path d="M50 6 L86 20 L86 48 C86 72 68 86 50 94 C32 86 14 72 14 48 L14 20 Z" fill="{d}"/>
<path d="M33 50 L46 63 L68 36" fill="none" stroke="{a}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'''

def clipboard_chart(d, a):
    return f'''<rect x="18" y="12" width="64" height="80" rx="10" fill="{d}"/>
<rect x="34" y="6" width="32" height="14" rx="6" fill="{a}"/>
<rect x="28" y="34" width="44" height="42" rx="6" fill="#FFFFFF" opacity=".9"/>
<polyline points="34,62 44,50 52,58 64,42" fill="none" stroke="{a}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'''

def briefcase(d, a):
    return f'''<rect x="36" y="14" width="28" height="16" rx="5" fill="{d}"/>
<rect x="10" y="30" width="80" height="56" rx="12" fill="{a}"/>
<rect x="10" y="30" width="80" height="18" fill="{d}"/>
<rect x="42" y="42" width="16" height="12" rx="3" fill="#FFFFFF"/>'''

def badge(svg, left, top, rot, z):
    return f'''<div class="badge" style="left:{left}px;top:{top}px;transform:rotate({rot}deg);z-index:{z}">
<svg viewBox="0 0 100 100">{svg}</svg></div>'''

def featured_page():
    random.seed(86)
    bg1, bg2, blob = "#2E5E8C", "#1C3F63", "rgba(255,255,255,.13)"
    confetti_colors = ["#FFFFFF", "#F5A524", "#13304E"]
    d_ic, a_ic = "#13304E", "#F5A524"
    icons = [briefcase(d_ic, a_ic), shield_check(d_ic, a_ic), clipboard_chart(d_ic, a_ic)]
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

def donut_page():
    # Real customer-facing demand data (Ubersuggest, US monthly volume, Dec 2026)
    data = [
        ("General liability business\ninsurance quotes", 2900, "#F5A524"),
        ("Business insurance quotes", 2400, "#3A9BE0"),
        ("Small business\ninsurance quotes", 1900, "#38D17A"),
        ("Commercial insurance broker\nnear me", 1300, "#E25C5C"),
    ]
    total = sum(v for _, v, _ in data)
    cx, cy, r, r_inner = W/2, H/2 + 10, 230, 125
    import math
    start = -90
    segs = ""
    labels = ""
    for name, val, color in data:
        frac = val / total
        angle = frac * 360
        end = start + angle
        def pt(a, rad):
            rad_a = math.radians(a)
            return cx + rad * math.sin(rad_a), cy - rad * math.cos(rad_a)
        x1, y1 = pt(start, r)
        x2, y2 = pt(end, r)
        large = 1 if angle > 180 else 0
        segs += f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {large} 1 {x2:.1f},{y2:.1f} Z" fill="{color}"/>'
        mid = (start + end) / 2
        lx, ly = pt(mid, r + 95)
        pct = round(frac * 100)
        lines = name.split("\n")
        tspan = "".join(f'<tspan x="{lx:.1f}" dy="{"0" if i==0 else "26"}">{line}</tspan>' for i, line in enumerate(lines))
        labels += f'''<text x="{lx:.1f}" y="{ly-14:.1f}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="22" font-weight="700" fill="#1C3F63">{tspan}</text>
<text x="{lx:.1f}" y="{ly+34+ (len(lines)-1)*26:.1f}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="30" font-weight="800" fill="{color}">{val:,}/mo</text>'''
        start = end
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;background:#FFFFFF}}
.c{{width:{W}px;height:{H}px;position:relative}}
</style></head><body><div class="c">
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
{segs}
<circle cx="{cx}" cy="{cy}" r="{r_inner}" fill="#FFFFFF"/>
<text x="{cx}" y="{cy-10}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="26" font-weight="700" fill="#1C3F63">Real commercial</text>
<text x="{cx}" y="{cy+24}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="26" font-weight="700" fill="#1C3F63">search demand</text>
{labels}
</svg>
</div></body></html>'''

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    html1 = featured_page()
    open(OUT + "seo-for-insurance-brokers-featured.html", "w").write(html1)
    pg.set_content(html1)
    pg.screenshot(path=OUT + "seo-for-insurance-brokers-featured.png")

    html2 = donut_page()
    open(OUT + "seo-for-insurance-brokers-demand-chart.html", "w").write(html2)
    pg.set_content(html2)
    pg.screenshot(path=OUT + "seo-for-insurance-brokers-demand-chart.png")
    br.close()
print("ok")
