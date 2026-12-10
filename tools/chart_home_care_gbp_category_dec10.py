from playwright.sync_api import sync_playwright
from PIL import Image

SAGE = "#2D6A4F"
ORANGE = "#C2410C"
INK = "#1E293B"
SUB = "#64748B"
GOLD = "#B45309"

def comparison_bar_chart():
    W = 1400
    left_x = 460
    right_edge = 1280
    maxval = 100
    bar_h = 64
    gap = 56
    top = 170

    items = [
        ("Home Health Care Service\n(the correct primary category)", 31, SAGE),
        ("Miscategorized under Health Care\nProvider, Medical Clinic, or Social\nServices Organization", 42, ORANGE),
    ]

    rows = ""
    y = top
    for label, pct, color in items:
        bar_w = (right_edge - left_x) * (pct / maxval)
        lines = label.split("\n")
        label_y = y + bar_h / 2 - (len(lines) - 1) * 13 + 7
        label_svg = ""
        for i, line in enumerate(lines):
            label_svg += f'<text x="{left_x - 24}" y="{label_y + i*26:.1f}" text-anchor="end" font-size="21" fill="{INK}" font-family="Arial, sans-serif" font-weight="600">{line}</text>\n'
        rows += f'''
{label_svg}
<rect x="{left_x}" y="{y}" width="{right_edge - left_x}" height="{bar_h}" rx="8" fill="#E2E8F0"/>
<rect x="{left_x}" y="{y}" width="{bar_w:.1f}" height="{bar_h}" rx="8" fill="{color}"/>
<text x="{left_x + bar_w + 18:.1f}" y="{y + bar_h/2 + 8:.1f}" font-size="30" font-family="Arial, sans-serif" font-weight="700" fill="{color}">{pct}%</text>
'''
        y += bar_h + gap + (len(lines) - 1) * 26

    H = y + 40

    svg = f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="56" font-size="32" font-family="Arial, sans-serif" font-weight="700" fill="{INK}">Google Business Profile category: right label vs. wrong label</text>
<text x="60" y="90" font-size="20" font-family="Arial, sans-serif" fill="{SUB}">Share of home care agency profiles studied, by primary category choice.</text>
<text x="60" y="118" font-size="20" font-family="Arial, sans-serif" fill="{SUB}">Source: third-party research on home care agency GBP listings, cited above.</text>
{rows}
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

svg1, w1, h1 = comparison_bar_chart()
render(svg1, w1, h1, "home-care-seo-gbp-category-gap")
