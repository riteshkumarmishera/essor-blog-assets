import math, textwrap
from playwright.sync_api import sync_playwright
from PIL import Image

FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"
NAVY = "#083344"
TEAL = "#0E7490"
LIGHT = "#CFFAFE"
AMBER = "#F5A524"
GRAY = "#6B7280"
RED = "#DC2626"


def demand_bar():
    W, H = 1250, 640
    data = [
        ("property manager near me", 40500, TEAL),
        ("property management company near me", 27100, "#0891B2"),
        ("how much does a property manager cost", 2400, AMBER),
    ]
    maxv = max(v for _, v, _ in data)
    chart_x, chart_w = 360, 620
    bar_h = 70
    gap = 50
    y0 = 140
    bars = ""
    for i, (label, val, color) in enumerate(data):
        y = y0 + i * (bar_h + gap)
        w = (val / maxv) * chart_w
        words = textwrap.wrap(label, width=26)
        ty = y + bar_h / 2 - (len(words) - 1) * 11 + 6
        label_svg = "".join(
            f'<text x="{chart_x - 20}" y="{ty + j*22}" text-anchor="end" font-size="19" font-weight="700" fill="{NAVY}">{w}</text>'
            for j, w in enumerate(words)
        )
        bars += f'<rect x="{chart_x}" y="{y}" width="{w:.0f}" height="{bar_h}" rx="10" fill="{color}"/>'
        bars += f'<text x="{chart_x + w + 16:.0f}" y="{y + bar_h/2 + 7:.0f}" font-size="22" font-weight="800" fill="{NAVY}">{val:,}/mo</text>'
        bars += label_svg

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="58" font-size="30" font-weight="800" fill="{NAVY}">Where buyer demand actually splits</text>
<text x="40" y="92" font-size="19" fill="{GRAY}">Real owner-facing search volume, US, monthly</text>
{bars}
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: Ubersuggest, US monthly search volume, December 2026.</text>
</svg>'''
    return svg, W, H


def listing_chain():
    W, H = 1200, 680
    cx, cy = 230, 340
    out = f'<circle cx="{cx}" cy="{cy}" r="78" fill="{TEAL}"/>'
    out += f'<text x="{cx}" y="{cy-6}" text-anchor="middle" font-size="19" font-weight="800" fill="#FFFFFF">Your</text>'
    out += f'<text x="{cx}" y="{cy+18}" text-anchor="middle" font-size="19" font-weight="800" fill="#FFFFFF">Company</text>'

    buildings = [
        ("Maple St\nApartments", 620, 120),
        ("Oak Ave\nBuilding", 620, 300),
        ("Lakeview\nDuplex", 620, 480),
        ("Eastport\nCondos", 620, 600),
    ]
    for label, bx, by in buildings:
        out += f'<line x1="{cx+78}" y1="{cy}" x2="{bx-60}" y2="{by}" stroke="{LIGHT}" stroke-width="5"/>'
        out += f'<rect x="{bx-60}" y="{by-38}" width="220" height="76" rx="14" fill="#FAFEFF" stroke="{TEAL}" stroke-width="2.5"/>'
        lines = label.split("\n")
        out += f'<text x="{bx+50}" y="{by-6}" text-anchor="middle" font-size="17" font-weight="700" fill="{NAVY}">{lines[0]}</text>'
        out += f'<text x="{bx+50}" y="{by+16}" text-anchor="middle" font-size="17" font-weight="700" fill="{NAVY}">{lines[1]}</text>'
        out += f'<circle cx="{bx+170}" cy="{by-30}" r="13" fill="{RED}"/>'
        out += f'<text x="{bx+170}" y="{by-25}" text-anchor="middle" font-size="15" font-weight="800" fill="#FFFFFF">!</text>'

    out += f'<text x="900" y="90" font-size="16" fill="{GRAY}">Each red mark = a separate GBP listing,</text>'
    out += f'<text x="900" y="112" font-size="16" fill="{GRAY}">splitting reviews across properties</text>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="58" font-size="30" font-weight="800" fill="{NAVY}">One company, scattered across listings</text>
<text x="40" y="92" font-size="19" fill="{GRAY}">The structural mistake behind misplaced reviews</text>
{out}
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: pattern documented at truereview.co, December 2026.</text>
</svg>'''
    return svg, W, H


def storefront_boxes():
    W, H = 1200, 620
    box_w, box_h = 520, 400
    y0 = 150
    left_x, right_x = 60, 620

    left_items = [
        "Crew travels to the customer",
        "Address hidden on the profile",
        "Service area set by city or zip",
        "Example: a plumber or landscaper",
    ]
    right_items = [
        "Owners and residents visit you",
        "Address stays visible, real signage",
        "No service-area setting needed",
        "Example: a property management office",
    ]

    def box(x, title, items, color, bad):
        out = f'<rect x="{x}" y="{y0}" width="{box_w}" height="{box_h}" rx="18" fill="#FAFEFF" stroke="{color}" stroke-width="3"/>'
        out += f'<rect x="{x}" y="{y0}" width="{box_w}" height="64" rx="18" fill="{color}"/>'
        out += f'<rect x="{x}" y="{y0+32}" width="{box_w}" height="32" fill="{color}"/>'
        out += f'<text x="{x+box_w/2:.0f}" y="{y0+41}" text-anchor="middle" font-size="23" font-weight="800" fill="#FFFFFF">{title}</text>'
        ty = y0 + 110
        for it in items:
            mark = "#DC2626" if bad else "#059669"
            sym = "✗" if bad else "✓"
            out += f'<circle cx="{x+40}" cy="{ty-6}" r="14" fill="{mark}"/>'
            out += f'<text x="{x+40}" y="{ty-1}" text-anchor="middle" font-size="16" font-weight="800" fill="#FFFFFF">{sym}</text>'
            lines = textwrap.wrap(it, width=28)
            for j, ln in enumerate(lines):
                out += f'<text x="{x+68}" y="{ty + j*22}" font-size="18" fill="{NAVY}">{ln}</text>'
            ty += 22 * max(len(lines), 1) + 28
        return out

    svg_body = box(left_x, "Service-Area Business", left_items, GRAY, True)
    svg_body += box(right_x, "Property Management (Storefront)", right_items, TEAL, False)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="58" font-size="30" font-weight="800" fill="{NAVY}">Storefront, not hidden service area</text>
<text x="40" y="92" font-size="19" fill="{GRAY}">Your GBP setup depends on which one actually fits</text>
{svg_body}
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: Google Business Profile guidelines, support.google.com, December 2026.</text>
</svg>'''
    return svg, W, H


with sync_playwright() as p:
    br = p.chromium.launch()
    for fn, name in [(demand_bar, "property-management-seo-demand-bar"),
                      (listing_chain, "property-management-seo-listing-chain"),
                      (storefront_boxes, "property-management-seo-storefront-boxes")]:
        svg, W, H = fn()
        pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
        pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
        path = f"/home/claude/essor-blog-assets/images/{name}.png"
        pg.screenshot(path=path)
        im = Image.open(path).convert("RGB")
        im.save(path.replace(".png", ".jpg"), quality=92)
        im.save(path.replace(".png", ".webp"), quality=88)
        print(name, "ok")
    br.close()
