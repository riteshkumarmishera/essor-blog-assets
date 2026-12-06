from playwright.sync_api import sync_playwright
from PIL import Image
FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"

def keyword_horizontal_bars():
    W, H = 1500, 980
    data = [
        ("best serum for dark spots and pigmentation", 2400, "#B91C1C"),
        ("best wireless earbuds for running", 1600, "#1D4ED8"),
        ("best serum for dark spots on face", 880, "#B91C1C"),
        ("vitamin c serum vs retinol", 390, "#B91C1C"),
        ("best serum for dark spots and wrinkles", 210, "#B91C1C"),
        ("drip coffee maker vs pour over", 210, "#92400E"),
        ("best wireless earbuds for running, small ears", 40, "#1D4ED8"),
        ("best coffee maker for small kitchen", 20, "#92400E"),
        ("drip coffee maker vs pour over coffee maker", 10, "#92400E"),
    ]
    max_v = 2400
    x0, y0 = 30, 170
    bar_h = 40
    row_h = 92
    max_bar_w = 760
    out = ""
    for i, (label, vol, color) in enumerate(data):
        row_top = y0 + i * row_h
        label_y = row_top
        bar_y = row_top + 14
        w = max(max_bar_w * (vol / max_v), 14)
        out += f'<text x="{x0}" y="{label_y}" font-size="19" font-weight="700" fill="#1F2937">{label}</text>'
        out += f'<rect x="{x0}" y="{bar_y}" width="{w}" height="{bar_h}" rx="8" fill="{color}"/>'
        out += f'<text x="{x0+w+14}" y="{bar_y+bar_h/2+7}" font-size="21" font-weight="800" fill="#111827">{vol:,}/mo</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="30" y="56" font-size="33" font-weight="800" fill="#111827">Real buyer demand, by product category</text>
<text x="30" y="92" font-size="21" fill="#4B5563">US monthly searches for nine buyer-intent phrases across three unrelated categories</text>
<rect x="1180" y="112" width="18" height="18" fill="#B91C1C" rx="4"/><text x="1204" y="126" font-size="17" fill="#374151">Skincare</text>
<rect x="1180" y="138" width="18" height="18" fill="#1D4ED8" rx="4"/><text x="1204" y="152" font-size="17" fill="#374151">Electronics</text>
<rect x="1180" y="164" width="18" height="18" fill="#92400E" rx="4"/><text x="1204" y="178" font-size="17" fill="#374151">Home goods</text>
{out}
<text x="30" y="{H-24}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026.</text></svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()
    svg, W, H = keyword_horizontal_bars()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="b2c-seo-keyword-demand.png")
    Image.open("b2c-seo-keyword-demand.png").convert("RGB").save("b2c-seo-keyword-demand.jpg", quality=92)
    br.close()
print("ok")
