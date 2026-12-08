from playwright.sync_api import sync_playwright
from PIL import Image

FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"
NAVY = "#431407"
ORANGE = "#D97706"
LIGHT = "#FDE68A"
GRAY = "#6B7280"

def bid_process_flowchart():
    W, H = 1620, 440
    steps = [
        ("Find the opportunity", "SAM.gov or local portal"),
        ("Prequalify", "Financials, safety record"),
        ("Submit bid + bid bond", "~5% of bid amount"),
        ("Contract awarded", "Developer picks winner"),
        ("Post performance bond", "Required over $100K"),
        ("Execute and get paid", "Work, inspect, paid"),
    ]
    box_w, box_h = 220, 150
    gap = 26
    x0, y = 40, 200
    out = ""
    defs = '''<defs><marker id="arrow2" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">
<path d="M0,0 L10,5 L0,10 Z" fill="#9CA3AF"/></marker></defs>'''
    for i, (title, sub) in enumerate(steps):
        x = x0 + i * (box_w + gap)
        fill = ORANGE if i % 2 == 0 else NAVY
        text_fill = "#FFFFFF"
        out += f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="14" fill="{fill}"/>'
        # wrap title into up to 2 lines manually
        words = title.split()
        line1, line2 = [], []
        cur = line1
        count = 0
        for w in words:
            cur.append(w)
            count += 1
            if count == (len(words)+1)//2 and cur is line1:
                cur = line2
        l1 = " ".join(line1)
        l2 = " ".join(line2)
        title_y = y + 70
        out += f'<text x="{x+box_w/2}" y="{title_y}" text-anchor="middle" font-size="18" font-weight="800" fill="{text_fill}">{l1}</text>'
        if l2:
            out += f'<text x="{x+box_w/2}" y="{title_y+24}" text-anchor="middle" font-size="18" font-weight="800" fill="{text_fill}">{l2}</text>'
        out += f'<text x="{x+box_w/2}" y="{y+box_h-20}" text-anchor="middle" font-size="14" fill="{LIGHT if i%2==0 else "#FDBA74"}">{sub}</text>'
        out += f'<circle cx="{x+24}" cy="{y+24}" r="15" fill="#FFFFFF"/>'
        out += f'<text x="{x+24}" y="{y+30}" text-anchor="middle" font-size="16" font-weight="800" fill="{fill}">{i+1}</text>'
        if i < len(steps) - 1:
            ax = x + box_w
            out += f'<line x1="{ax}" y1="{y+box_h/2}" x2="{ax+gap-6}" y2="{y+box_h/2}" stroke="#9CA3AF" stroke-width="3" marker-end="url(#arrow2)"/>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
{defs}
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="60" font-size="32" font-weight="800" fill="{NAVY}">The construction bid-response process</text>
<text x="40" y="96" font-size="20" fill="{GRAY}">Six steps between finding an opportunity and getting paid for it</text>
{out}
<text x="40" y="{H-26}" font-size="17" fill="{GRAY}">Source: SAM.gov, GSA, and FAR Part 28 (federal bonding rules), December 2026</text>
</svg>'''
    return svg, W, H

def gbp_category_donut():
    W, H = 900, 640
    paired_pct = 93
    cx, cy, r, stroke = 300, 300, 150, 56
    import math
    circumference = 2 * math.pi * r
    paired_len = circumference * (paired_pct / 100)
    rest_len = circumference - paired_len
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="58" font-size="30" font-weight="800" fill="{NAVY}">How home builders set up GBP</text>
<text x="40" y="92" font-size="19" fill="{GRAY}">Share of home builder profiles pairing categories a given way</text>
<g transform="rotate(-90 {cx} {cy})">
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#FDE68A" stroke-width="{stroke}"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ORANGE}" stroke-width="{stroke}"
  stroke-dasharray="{paired_len} {rest_len}" stroke-linecap="butt"/>
</g>
<text x="{cx}" y="{cy-6}" text-anchor="middle" font-size="46" font-weight="800" fill="{NAVY}">93%</text>
<text x="{cx}" y="{cy+28}" text-anchor="middle" font-size="16" fill="{GRAY}">pair "General contractor"</text>
<text x="{cx}" y="{cy+48}" text-anchor="middle" font-size="16" fill="{GRAY}">as a secondary category</text>
<rect x="40" y="560" width="22" height="22" fill="{ORANGE}"/>
<text x="70" y="577" font-size="17" fill="{NAVY}">Primary "Home builder" + secondary "General contractor"</text>
<rect x="40" y="590" width="22" height="22" fill="#FDE68A"/>
<text x="70" y="607" font-size="17" fill="{NAVY}">Primary "Home builder" + a different secondary pairing</text>
<text x="40" y="{H-16}" font-size="15" fill="{GRAY}">Source: GMB Everywhere profile audits, 2026</text>
</svg>'''
    return svg, W, H

def customer_keyword_columns():
    W, H = 1500, 700
    data = [
        ("general contractor\nnear me", 135000, ORANGE),
        ("new home builder\nnear me", 60500, NAVY),
        ("home builder\nnear me", 40500, ORANGE),
        ("custom home builder\nnear me", 27100, NAVY),
        ("commercial construction\ncompany", 6600, ORANGE),
    ]
    max_v = 135000
    x0, y0 = 90, 540
    col_w = 190
    gap = 76
    max_col_h = 400
    out = ""
    for i, (label, vol, color) in enumerate(data):
        x = x0 + i * (col_w + gap)
        h = max(max_col_h * (vol / max_v), 8)
        y = y0 - h
        out += f'<rect x="{x}" y="{y}" width="{col_w}" height="{h}" rx="10" fill="{color}"/>'
        out += f'<text x="{x+col_w/2}" y="{y-16}" text-anchor="middle" font-size="22" font-weight="800" fill="{NAVY}">{vol:,}/mo</text>'
        lines = label.split("\n")
        ly = y0 + 34
        for ln in lines:
            out += f'<text x="{x+col_w/2}" y="{ly}" text-anchor="middle" font-size="18" font-weight="700" fill="{NAVY}">{ln}</text>'
            ly += 24
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="60" font-size="32" font-weight="800" fill="{NAVY}">What construction customers actually search</text>
<text x="40" y="96" font-size="20" fill="{GRAY}">US monthly search volume, real customer-facing phrases (not agency-shopping terms)</text>
<line x1="60" y1="{y0}" x2="{W-60}" y2="{y0}" stroke="#E5E7EB" stroke-width="2"/>
{out}
<text x="40" y="{H-26}" font-size="17" fill="{GRAY}">Source: Ubersuggest, US search volume, December 2026</text>
</svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()

    svg, W, H = bid_process_flowchart()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="construction-bid-process-flow.png")
    Image.open("construction-bid-process-flow.png").convert("RGB").save("construction-bid-process-flow.jpg", quality=92)

    svg2, W2, H2 = gbp_category_donut()
    pg2 = br.new_page(viewport={"width": W2, "height": H2}, device_scale_factor=1.5)
    pg2.set_content(f'<html><body style="margin:0">{svg2}</body></html>')
    pg2.screenshot(path="construction-gbp-category-donut.png")
    Image.open("construction-gbp-category-donut.png").convert("RGB").save("construction-gbp-category-donut.jpg", quality=92)

    svg3, W3, H3 = customer_keyword_columns()
    pg3 = br.new_page(viewport={"width": W3, "height": H3}, device_scale_factor=1.5)
    pg3.set_content(f'<html><body style="margin:0">{svg3}</body></html>')
    pg3.screenshot(path="construction-keyword-demand-columns.png")
    Image.open("construction-keyword-demand-columns.png").convert("RGB").save("construction-keyword-demand-columns.jpg", quality=92)

    br.close()
print("ok")
