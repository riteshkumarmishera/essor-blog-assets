import math
from playwright.sync_api import sync_playwright
from PIL import Image
import os

W, H = 1536, 864
OUT = "./out_proof/"
os.makedirs(OUT, exist_ok=True)
INK = "#2A2A2A"
SUB = "#6B6B6B"
PINK = "#C2185B"

def lollipop_chart():
    items = [
        ("gluten free bakery near me", 74000),
        ("birthday cake near me", 40500),
        ("best bakery near me", 33100),
        ("wedding cakes bakery near me", 18100),
        ("custom cake near me", 9900),
    ]
    maxroot = math.sqrt(items[0][1])
    maxlen = 760
    k = maxlen / maxroot
    rows = ""
    top, row_h, axis_x = 150, 130, 620
    for i, (label, vol) in enumerate(items):
        y = top + i * row_h
        length = k * math.sqrt(vol)
        cx = axis_x + length
        rows += f'''
<text x="{axis_x - 24}" y="{y+6}" text-anchor="end" font-size="25" fill="{INK}" font-family="Arial, sans-serif" font-weight="600">{label}</text>
<line x1="{axis_x}" y1="{y}" x2="{cx}" y2="{y}" stroke="{PINK}" stroke-width="6" stroke-linecap="round"/>
<circle cx="{cx}" cy="{y}" r="14" fill="{PINK}"/>
<text x="{cx + 24}" y="{y+8}" font-size="25" fill="{INK}" font-family="Arial, sans-serif" font-weight="700">{vol:,}/mo</text>
'''
    return f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="60" font-size="34" font-family="Arial, sans-serif" font-weight="700" fill="{INK}">The real searches behind every order</text>
<text x="60" y="94" font-size="22" font-family="Arial, sans-serif" fill="{SUB}">U.S. monthly search volume, Ubersuggest, December 2026</text>
<line x1="{axis_x}" y1="{top-60}" x2="{axis_x}" y2="{top+(len(items)-1)*row_h+50}" stroke="#F3DCE4" stroke-width="2"/>
{rows}
</svg>'''

svg = lollipop_chart()
html = f'<!doctype html><html><body style="margin:0">{svg}</body></html>'
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    open(OUT + "bakery-seo-demand-chart.html", "w").write(html)
    pg.set_content(html)
    pg.screenshot(path=OUT + "bakery-seo-demand-chart.png")
    br.close()

im = Image.open(OUT + "bakery-seo-demand-chart.png").convert("RGB")
im.save(OUT + "bakery-seo-demand-chart.webp", quality=92)
print("ok")
