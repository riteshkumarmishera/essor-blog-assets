from playwright.sync_api import sync_playwright
from PIL import Image
import math

FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"
NAVY = "#0C4A6E"
TEAL = "#0E7490"
ORANGE = "#C2410C"
GRAY = "#6B7280"
LIGHTBG = "#F0F9FF"

def demand_bubble_chart():
    W, H = 1500, 950
    import math as _m
    max_r = 150
    min_r = 38
    max_vol = 165000

    def radius(vol):
        return min_r + (max_r - min_r) * _m.sqrt(vol / max_vol)

    # (label, volume, kd, type, cx, cy, label_pos) - hand-placed to avoid any overlap
    data = [
        ("water damage restoration\nnear me", 165000, 21, "customer", 620, 350, "above"),
        ("mold removal\nnear me", 18100, 16, "customer", 470, 680, "below"),
        ("water damage\ninsurance claim", 480, 48, "customer", 1230, 320, "below"),
        ("restoration seo", 390, 8, "agency", 300, 680, "below"),
    ]
    x0, x1 = 120, W - 120
    y_axis = 860
    kd_min, kd_max = 0, 55

    def xpos(kd):
        return x0 + (kd - kd_min) / (kd_max - kd_min) * (x1 - x0)

    out = ""
    out += f'<line x1="{x0}" y1="{y_axis}" x2="{x1}" y2="{y_axis}" stroke="#CBD5E1" stroke-width="2"/>'
    out += f'<text x="{(x0+x1)/2}" y="{y_axis+56}" text-anchor="middle" font-size="20" fill="{GRAY}">SEO difficulty (KD), 0 (easy) to 55 (hard) &#8594;</text>'
    for kd_tick in [0, 10, 20, 30, 40, 50]:
        tx = xpos(kd_tick)
        out += f'<line x1="{tx}" y1="{y_axis}" x2="{tx}" y2="{y_axis+8}" stroke="#CBD5E1" stroke-width="2"/>'
        out += f'<text x="{tx}" y="{y_axis+32}" text-anchor="middle" font-size="16" fill="{GRAY}">{kd_tick}</text>'
        out += f'<line x1="{tx}" y1="140" x2="{tx}" y2="{y_axis}" stroke="#F1F5F9" stroke-width="1"/>'

    for label, vol, kd, kind, cx, cy, pos in data:
        r = radius(vol)
        color = TEAL if kind == "customer" else ORANGE
        out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" fill-opacity="0.88"/>'
        out += f'<text x="{cx}" y="{cy+7}" text-anchor="middle" font-size="19" font-weight="800" fill="#FFFFFF">{vol:,}/mo</text>'
        lines = label.split("\n")
        if pos == "below":
            ly = cy + r + 30
            step = 24
        else:
            ly = cy - r - 14 - (len(lines) - 1) * 24
            step = 24
        for ln in lines:
            out += f'<text x="{cx}" y="{ly}" text-anchor="middle" font-size="18" font-weight="700" fill="{NAVY}">{ln}</text>'
            ly += step

    legend_y = 56
    out += f'<circle cx="60" cy="{legend_y}" r="10" fill="{TEAL}"/><text x="80" y="{legend_y+6}" font-size="18" fill="{NAVY}">Real customer searches</text>'
    out += f'<circle cx="400" cy="{legend_y}" r="10" fill="{ORANGE}"/><text x="420" y="{legend_y+6}" font-size="18" fill="{NAVY}">Agency-shopping term</text>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="36" font-size="30" font-weight="800" fill="{NAVY}">Real demand vs. difficulty: restoration search terms</text>
<text x="40" y="106" font-size="19" fill="{GRAY}">Bubble size = monthly US search volume (Ubersuggest)</text>
{out}
<text x="40" y="{H-16}" font-size="16" fill="{GRAY}">Source: Ubersuggest, US search volume, December 2026</text>
</svg>'''
    return svg, W, H

def tpa_timeline():
    W, H = 1500, 460
    steps = [
        ("Apply", "Direct, via adjuster,\nor trade association"),
        ("Verification", "IICRC certs, insurance,\nlicensing, Xactimate"),
        ("Approval", "Added to the\nnetwork roster"),
        ("First assigned job", "Often several months\nafter applying"),
    ]
    x0, x1 = 100, W - 100
    y = H * 0.42
    n = len(steps)
    spacing = (x1 - x0) / (n - 1)
    out = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{TEAL}" stroke-width="6" stroke-linecap="round"/>'
    for i, (title, sub) in enumerate(steps):
        cx = x0 + i * spacing
        out += f'<circle cx="{cx}" cy="{y}" r="22" fill="{NAVY}"/>'
        out += f'<text x="{cx}" y="{y+8}" text-anchor="middle" font-size="22" font-weight="800" fill="#FFFFFF">{i+1}</text>'
        out += f'<text x="{cx}" y="{y-46}" text-anchor="middle" font-size="22" font-weight="800" fill="{NAVY}">{title}</text>'
        ly = y + 56
        for ln in sub.split("\n"):
            out += f'<text x="{cx}" y="{ly}" text-anchor="middle" font-size="17" fill="{GRAY}">{ln}</text>'
            ly += 22
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="44" font-size="28" font-weight="800" fill="{NAVY}">Getting onto a TPA/DRP insurance network</text>
<text x="40" y="76" font-size="18" fill="{GRAY}">A parallel revenue track to organic SEO, not a substitute for it</text>
{out}
</svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()

    svg, W, H = demand_bubble_chart()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="restoration-seo-demand-bubble-chart.png")
    im = Image.open("restoration-seo-demand-bubble-chart.png").convert("RGB")
    im.save("restoration-seo-demand-bubble-chart.jpg", quality=92)
    im.save("restoration-seo-demand-bubble-chart.webp", quality=92)

    svg2, W2, H2 = tpa_timeline()
    pg2 = br.new_page(viewport={"width": W2, "height": H2}, device_scale_factor=1.5)
    pg2.set_content(f'<html><body style="margin:0">{svg2}</body></html>')
    pg2.screenshot(path="restoration-seo-tpa-timeline.png")
    im2 = Image.open("restoration-seo-tpa-timeline.png").convert("RGB")
    im2.save("restoration-seo-tpa-timeline.jpg", quality=92)
    im2.save("restoration-seo-tpa-timeline.webp", quality=92)

    br.close()
print("ok")
