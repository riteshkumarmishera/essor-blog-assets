from playwright.sync_api import sync_playwright
from PIL import Image

FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"
NAVY = "#431407"
ORANGE = "#D97706"
LIGHT = "#FDE68A"
GRAY = "#6B7280"

def commercial_vs_residential_columns():
    W, H = 1500, 700
    data = [
        ("Residential \"near me\"\nsearches (see our\nsister guides)", 269100, LIGHT, NAVY),
        ("Commercial + bid-research\nsearches (this guide)", 9710, ORANGE, "#FFFFFF"),
    ]
    max_v = 269100
    x0, y0 = 220, 540
    col_w = 320
    gap = 220
    max_col_h = 400
    out = ""
    for i, (label, vol, color, text_color) in enumerate(data):
        x = x0 + i * (col_w + gap)
        h = max(max_col_h * (vol / max_v), 10)
        y = y0 - h
        out += f'<rect x="{x}" y="{y}" width="{col_w}" height="{h}" rx="10" fill="{color}"/>'
        out += f'<text x="{x+col_w/2}" y="{y-16}" text-anchor="middle" font-size="26" font-weight="800" fill="{NAVY}">{vol:,}/mo</text>'
        lines = label.split("\n")
        ly = y0 + 34
        for ln in lines:
            out += f'<text x="{x+col_w/2}" y="{ly}" text-anchor="middle" font-size="18" font-weight="700" fill="{NAVY}">{ln}</text>'
            ly += 24
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="60" font-size="32" font-weight="800" fill="{NAVY}">Most demand is residential. This guide covers what is left.</text>
<text x="40" y="96" font-size="20" fill="{GRAY}">US monthly search volume, real customer-facing phrases (not agency-shopping terms)</text>
<line x1="60" y1="{y0}" x2="{W-60}" y2="{y0}" stroke="#E5E7EB" stroke-width="2"/>
{out}
<text x="40" y="{H-26}" font-size="17" fill="{GRAY}">Source: Ubersuggest, US search volume, December 2026</text>
</svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()
    svg, W, H = commercial_vs_residential_columns()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="construction-commercial-keyword-columns.png")
    Image.open("construction-commercial-keyword-columns.png").convert("RGB").save("construction-commercial-keyword-columns.jpg", quality=92)
    br.close()
print("ok")
