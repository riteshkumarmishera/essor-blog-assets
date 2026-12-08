from playwright.sync_api import sync_playwright
from PIL import Image
FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"

def suppression_gap_bars():
    W, H = 1500, 640
    data = [
        ("cannabis seo", 0, "#D1D5DB"),
        ("dispensary seo", 90, "#2D4FDE"),
        ("dispensary marketing agency", 210, "#2D4FDE"),
        ("dispensary marketing", 260, "#1E2E7A"),
    ]
    max_v = 260
    x0, y0 = 420, 170
    bar_h = 68
    gap = 34
    max_bar_w = 820
    out = ""
    for i, (label, vol, color) in enumerate(data):
        y = y0 + i * (bar_h + gap)
        w = max(max_bar_w * (vol / max_v), 6)
        out += f'<text x="{x0-20}" y="{y+bar_h/2+8}" text-anchor="end" font-size="23" font-weight="700" fill="#1F2937">{label}</text>'
        out += f'<rect x="{x0}" y="{y}" width="{w}" height="{bar_h}" rx="8" fill="{color}"/>'
        label_v = f"{vol}/mo" if vol > 0 else "0/mo (suppressed)"
        out += f'<text x="{x0+w+16}" y="{y+bar_h/2+8}" font-size="23" font-weight="800" fill="#1E2E7A">{label_v}</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="33" font-weight="800" fill="#1E2E7A">The suppression gap, in real numbers</text>
<text x="40" y="100" font-size="21" fill="#4B5563">US monthly search volume for near-identical business-side phrases, pulled from Ubersuggest</text>
<rect x="40" y="122" width="900" height="36" rx="8" fill="#EEF1FF"/>
<text x="58" y="146" font-size="19" font-weight="700" fill="#1E2E7A">Same search intent. One phrase contains "cannabis." That's the only real difference.</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg, W, H

def near_me_demand_bars():
    W, H = 1500, 640
    data = [
        ("24 hour dispensary near me", 14800, "#8CA0F2"),
        ("dispensary near me deliver", 60500, "#4C6FFF"),
        ("open dispensary near me", 90500, "#3450C7"),
        ("dispensary near me open now", 110000, "#1E2E7A"),
    ]
    max_v = 110000
    x0, y0 = 420, 170
    bar_h = 68
    gap = 34
    max_bar_w = 820
    out = ""
    for i, (label, vol, color) in enumerate(data):
        y = y0 + i * (bar_h + gap)
        w = max(max_bar_w * (vol / max_v), 6)
        out += f'<text x="{x0-20}" y="{y+bar_h/2+8}" text-anchor="end" font-size="23" font-weight="700" fill="#1F2937">{label}</text>'
        out += f'<rect x="{x0}" y="{y}" width="{w}" height="{bar_h}" rx="8" fill="{color}"/>'
        out += f'<text x="{x0+w+16}" y="{y+bar_h/2+8}" font-size="23" font-weight="800" fill="#1E2E7A">{vol:,}/mo</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="33" font-weight="800" fill="#1E2E7A">The demand the tools don't show you</text>
<text x="40" y="100" font-size="21" fill="#4B5563">Real consumer "dispensary near me" search volume, US, monthly</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026. "Dispensary" alone isn't a suppressed phrase.</text></svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()

    svg, W, H = suppression_gap_bars()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="dispensary-seo-volume-suppression.png")
    Image.open("dispensary-seo-volume-suppression.png").convert("RGB").save("dispensary-seo-volume-suppression.jpg", quality=92)

    svg2, W2, H2 = near_me_demand_bars()
    pg2 = br.new_page(viewport={"width": W2, "height": H2}, device_scale_factor=1.5)
    pg2.set_content(f'<html><body style="margin:0">{svg2}</body></html>')
    pg2.screenshot(path="dispensary-seo-near-me-demand.png")
    Image.open("dispensary-seo-near-me-demand.png").convert("RGB").save("dispensary-seo-near-me-demand.jpg", quality=92)

    br.close()
print("ok")
