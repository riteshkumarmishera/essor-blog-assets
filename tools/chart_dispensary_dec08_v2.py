import math
from playwright.sync_api import sync_playwright
from PIL import Image
FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"

NAVY = "#1E2E7A"
BLUE1 = "#8CA0F2"
BLUE2 = "#4C6FFF"
BLUE3 = "#3450C7"
AMBER = "#F59E0B"
GRAY = "#6B7280"
LIGHT = "#EEF1FF"

def content_ideas_log_bars():
    """Log-scale horizontal bar chart — distinct from the two linear bar charts
    already used in this post (suppression-gap, near-me-demand). A linear scale
    here would make every bar except 'indica vs sativa' invisible, since the
    range spans 10 to 165,000."""
    W, H = 1500, 760
    data = [
        ("first time at a dispensary", 10, BLUE1),
        ("how to dose edibles", 50, BLUE1),
        ("best strains for anxiety", 320, BLUE2),
        ("best strains for pain", 590, BLUE2),
        ("indica vs sativa", 165000, NAVY),
    ]
    dom_min, dom_max = 0.85, 5.3  # log10(10) .. log10(~200,000)
    x0, y0 = 420, 210
    bar_h = 66
    gap = 32
    max_bar_w = 900
    plot_right = x0 + max_bar_w

    # gridlines at powers of ten
    grid = ""
    ticks = [10, 100, 1000, 10000, 100000]
    for t in ticks:
        lx = x0 + max_bar_w * (math.log10(t) - dom_min) / (dom_max - dom_min)
        grid += f'<line x1="{lx:.1f}" y1="{y0-20}" x2="{lx:.1f}" y2="{y0 + len(data)*(bar_h+gap)}" stroke="#E5E7EB" stroke-width="2"/>'
        label = f"{t:,}" if t < 1000 else (f"{t//1000}k" if t < 100000 else f"{t//1000}k")
        grid += f'<text x="{lx:.1f}" y="{y0-8}" text-anchor="middle" font-size="18" fill="{GRAY}">{label}</text>'

    out = ""
    for i, (label, vol, color) in enumerate(data):
        y = y0 + i * (bar_h + gap)
        w = max_bar_w * (math.log10(vol) - dom_min) / (dom_max - dom_min)
        out += f'<text x="{x0-20}" y="{y+bar_h/2+8}" text-anchor="end" font-size="23" font-weight="700" fill="#1F2937">{label}</text>'
        out += f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="{bar_h}" rx="8" fill="{color}"/>'
        out += f'<text x="{x0+w+16:.1f}" y="{y+bar_h/2+8}" font-size="23" font-weight="800" fill="{NAVY}">{vol:,}/mo</text>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="33" font-weight="800" fill="{NAVY}">Where the real search volume is</text>
<text x="40" y="100" font-size="21" fill="{GRAY}">US monthly search volume for dispensary-customer content topics (log scale — the range runs from 10 to 165,000)</text>
<rect x="40" y="122" width="760" height="36" rx="8" fill="{LIGHT}"/>
<text x="58" y="146" font-size="19" font-weight="700" fill="{NAVY}">"Indica vs sativa" alone outsearches the other four topics combined by close to 200x.</text>
{grid}
{out}
<text x="40" y="{H-26}" font-size="18" fill="{GRAY}">Source: Ubersuggest, US monthly search volume, December 2026. Axis is logarithmic.</text></svg>'''
    return svg, W, H


def storefront_decision_flow():
    """Branching decision diagram (not a bar chart) — the 'navigation image'
    style: walks the reader through the one setup choice this section covers,
    rather than just asserting the rule in prose."""
    W, H = 1500, 790

    def box(x, y, w, h, fill, stroke, text_lines, text_color="#FFFFFF", title_size=24, body_size=19):
        r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
        ty = y + 42
        for i, (txt, bold, size) in enumerate(text_lines):
            weight = 800 if bold else 500
            fs = size
            r += f'<text x="{x + w/2}" y="{ty}" text-anchor="middle" font-size="{fs}" font-weight="{weight}" fill="{text_color}">{txt}</text>'
            ty += fs + 12
        return r

    out = ""
    # Start node
    out += box(560, 140, 380, 90, NAVY, NAVY, [("Do customers walk into a", True, 21), ("physical location to buy?", True, 21)])

    # Arrows
    out += f'<line x1="640" y1="230" x2="300" y2="330" stroke="{GRAY}" stroke-width="3" marker-end="url(#arrow)"/>'
    out += f'<line x1="860" y1="230" x2="1200" y2="330" stroke="{GRAY}" stroke-width="3" marker-end="url(#arrow)"/>'
    out += '<text x="420" y="290" text-anchor="middle" font-size="22" font-weight="800" fill="#1F2937">Yes</text>'
    out += '<text x="1080" y="290" text-anchor="middle" font-size="22" font-weight="800" fill="#1F2937">No</text>'

    # Left branch: storefront
    out += box(100, 330, 400, 150, "#FFFFFF", BLUE3, [
        ("Storefront business", True, 24),
        ("Keep the address visible.", False, 19),
        ("Real, permanent signage.", False, 19),
        ("Delivery is still fine alongside it.", False, 19),
    ], text_color="#1F2937")

    # Right branch: service-area
    out += box(1000, 330, 400, 150, "#FFFFFF", BLUE3, [
        ("Service-area business", True, 24),
        ("Hide the street address.", False, 19),
        ("Set areas by city or postal", False, 19),
        ("code — never a radius.", False, 19),
    ], text_color="#1F2937")

    # Down arrows to the 2024-rule note
    out += f'<line x1="1200" y1="480" x2="1200" y2="570" stroke="{GRAY}" stroke-width="3" marker-end="url(#arrow)"/>'

    # Warning box under service-area
    out += box(950, 570, 500, 140, "#FFF7E6", AMBER, [
        ("2024 policy check", True, 22),
        ("Delivery-only, age-restricted businesses", False, 18),
        ("need a genuine storefront to run as", False, 18),
        ("service-area at all. See the section below.", False, 18),
    ], text_color="#7C4A03")

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<defs>
<marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">
<path d="M0,0 L10,5 L0,10 Z" fill="{GRAY}"/>
</marker>
</defs>
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="30" font-weight="800" fill="{NAVY}">Storefront or service-area: which one is your dispensary?</text>
<text x="40" y="86" font-size="20" fill="{GRAY}">The one Google Business Profile setup choice that trips up the most dispensaries</text>
{out}
<text x="40" y="{H-26}" font-size="18" fill="{GRAY}">Based on Google's own Business Profile guidelines for service-area and storefront businesses.</text></svg>'''
    return svg, W, H


with sync_playwright() as p:
    br = p.chromium.launch()

    svg, W, H = content_ideas_log_bars()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="dispensary-seo-content-ideas-volume.png")
    Image.open("dispensary-seo-content-ideas-volume.png").convert("RGB").save("dispensary-seo-content-ideas-volume.jpg", quality=92)

    svg2, W2, H2 = storefront_decision_flow()
    pg2 = br.new_page(viewport={"width": W2, "height": H2}, device_scale_factor=1.5)
    pg2.set_content(f'<html><body style="margin:0">{svg2}</body></html>')
    pg2.screenshot(path="dispensary-seo-storefront-decision.png")
    Image.open("dispensary-seo-storefront-decision.png").convert("RGB").save("dispensary-seo-storefront-decision.jpg", quality=92)

    br.close()
print("ok")
