from playwright.sync_api import sync_playwright
from PIL import Image
import math

TEAL = "#0F766E"
ORANGE = "#C2410C"
INK = "#1E293B"
SUB = "#64748B"

def lollipop_chart():
    W, H = 1536, 960
    items = [
        ("travel agency near me", 33100, TEAL),
        ("things to do in [destination]", 8100, TEAL),
        ("family vacation packages", 4400, TEAL),
        ("all inclusive honeymoon packages", 3600, TEAL),
        ("honeymoon packages", 2900, TEAL),
        ("best travel agency", 2400, TEAL),
        ("corporate travel agency", 1300, TEAL),
        ("travel seo agency", 110, ORANGE),
    ]
    maxlen = 760
    maxroot = math.sqrt(items[0][1])
    k = maxlen / maxroot

    rows = ""
    top = 110
    row_h = 92
    axis_x = 560
    for i, (label, vol, color) in enumerate(items):
        y = top + i * row_h
        length = k * math.sqrt(vol)
        cx = axis_x + length
        rows += f'''
<text x="{axis_x - 24}" y="{y+6}" text-anchor="end" font-size="27" fill="{INK}" font-family="Arial, sans-serif" font-weight="600">{label}</text>
<line x1="{axis_x}" y1="{y}" x2="{cx}" y2="{y}" stroke="{color}" stroke-width="6" stroke-linecap="round"/>
<circle cx="{cx}" cy="{y}" r="15" fill="{color}"/>
<text x="{cx + 26}" y="{y+8}" font-size="26" fill="{INK}" font-family="Arial, sans-serif" font-weight="700">{vol:,}/mo</text>
'''

    svg = f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="60" font-size="34" font-family="Arial, sans-serif" font-weight="700" fill="{INK}">Real traveler demand vs. agency-shopping terms</text>
<text x="60" y="94" font-size="22" font-family="Arial, sans-serif" fill="{SUB}">U.S. monthly search volume, Ubersuggest</text>
<line x1="{axis_x}" y1="{top - 50}" x2="{axis_x}" y2="{top + (len(items)-1)*row_h + 40}" stroke="#CBD5E1" stroke-width="2"/>
{rows}
<circle cx="90" cy="{H-40}" r="11" fill="{TEAL}"/>
<text x="112" y="{H-33}" font-size="22" font-family="Arial, sans-serif" fill="{INK}">Real traveler search terms</text>
<circle cx="430" cy="{H-40}" r="11" fill="{ORANGE}"/>
<text x="452" y="{H-33}" font-size="22" font-family="Arial, sans-serif" fill="{INK}">What travel businesses search for each other</text>
</svg>'''
    return svg, W, H

def waffle_chart():
    W, H = 1200, 820
    cell = 44
    gap = 8
    cols = 10
    rows = 10
    ox, oy = 90, 160
    shaded = 20  # 20% OTA commission example

    cells = ""
    count = 0
    for r in range(rows):
        for c in range(cols):
            count += 1
            x = ox + c * (cell + gap)
            y = oy + r * (cell + gap)
            fill = ORANGE if count <= shaded else TEAL
            cells += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="6" fill="{fill}"/>'

    total_w = cols * cell + (cols - 1) * gap
    svg = f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="58" font-size="32" font-family="Arial, sans-serif" font-weight="700" fill="{INK}">A $2,000 package, booked through an OTA at 20% commission</text>
<text x="60" y="92" font-size="22" font-family="Arial, sans-serif" fill="{SUB}">Each square = 1% of the booking value</text>
{cells}
<rect x="{ox}" y="{oy + rows*(cell+gap) + 20}" width="34" height="34" rx="6" fill="{ORANGE}"/>
<text x="{ox + 46}" y="{oy + rows*(cell+gap) + 46}" font-size="25" font-family="Arial, sans-serif" fill="{INK}">$400 — OTA commission (20%)</text>
<rect x="{ox}" y="{oy + rows*(cell+gap) + 66}" width="34" height="34" rx="6" fill="{TEAL}"/>
<text x="{ox + 46}" y="{oy + rows*(cell+gap) + 92}" font-size="25" font-family="Arial, sans-serif" fill="{INK}">$1,600 — kept in full on a direct booking</text>
</svg>'''
    return svg, W, H

def render(svg, W, H, name):
    html = f'<!doctype html><html><body style="margin:0">{svg}</body></html>'
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": W, "height": H})
        pg.set_content(html)
        pg.screenshot(path=name + ".png")
        br.close()
    im = Image.open(name + ".png").convert("RGB")
    im.save(name + ".jpg", quality=92)
    im.save(name + ".webp", quality=92)
    print("saved", name)

svg1, w1, h1 = lollipop_chart()
render(svg1, w1, h1, "travel-seo-demand-ladder")

svg2, w2, h2 = waffle_chart()
render(svg2, w2, h2, "travel-seo-ota-split")
