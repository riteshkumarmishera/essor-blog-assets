from playwright.sync_api import sync_playwright
from PIL import Image

FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"

def stat_tile_row():
    W, H = 1500, 560
    tiles = [
        ("cbd oil", "49,500", "/mo"),
        ("cbd oil for dogs", "9,900", "/mo"),
        ("cbd oil benefits", "2,900", "/mo"),
        ("cbd topical cream", "480", "/mo"),
    ]
    colors = ["#1C6B41", "#2F8F5B", "#2F8F5B", "#7C8A80"]
    tile_w, tile_h, gap = 330, 300, 30
    x0, y0 = 40, 150
    out = ""
    for i, (label, num, unit) in enumerate(tiles):
        x = x0 + i * (tile_w + gap)
        out += f'<rect x="{x}" y="{y0}" width="{tile_w}" height="{tile_h}" rx="20" fill="#F4F7F5" stroke="{colors[i]}" stroke-width="3"/>'
        out += f'<text x="{x+tile_w/2}" y="{y0+130}" text-anchor="middle" font-size="54" font-weight="800" fill="{colors[i]}">{num}</text>'
        out += f'<text x="{x+tile_w/2}" y="{y0+168}" text-anchor="middle" font-size="22" font-weight="700" fill="#4B5563">searches{unit}</text>'
        out += f'<text x="{x+tile_w/2}" y="{y0+225}" text-anchor="middle" font-size="24" font-weight="700" fill="#1F2937">"{label}"</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="33" font-weight="800" fill="#1C6B41">What your customers actually search</text>
<text x="40" y="100" font-size="21" fill="#4B5563">Real buyer terms, US monthly search volume. Ubersuggest, December 2026</text>
{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026. "cbd seo" itself is excluded: that volume belongs to agency shoppers, not product buyers.</text></svg>'''
    return svg, W, H

def compliance_comparison_bars():
    W, H = 1500, 620
    data = [
        ("Organic SEO (this guide)", 100, "#1C6B41", "Every product, every claim framed honestly"),
        ("Meta Ads", 35, "#2D4FDE", "Topical only, certified, US/Canada/Mexico"),
        ("Google Ads", 30, "#F5A524", "Topical only, certified, no ingestibles"),
    ]
    max_v = 100
    x0, y0 = 460, 150
    bar_h = 86
    gap = 46
    max_bar_w = 760
    out = ""
    for i, (label, pct, color, note) in enumerate(data):
        y = y0 + i * (bar_h + gap)
        w = max(max_bar_w * (pct / max_v), 10)
        out += f'<text x="{x0-20}" y="{y+bar_h/2-6}" text-anchor="end" font-size="24" font-weight="800" fill="#1F2937">{label}</text>'
        out += f'<text x="{x0-20}" y="{y+bar_h/2+22}" text-anchor="end" font-size="17" fill="#6B7280">{note}</text>'
        out += f'<rect x="{x0}" y="{y}" width="{w}" height="{bar_h}" rx="10" fill="{color}"/>'
        out += f'<text x="{x0+w+16}" y="{y+bar_h/2+8}" font-size="23" font-weight="800" fill="#1F2937">{"Full reach" if pct==100 else "Restricted"}</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="33" font-weight="800" fill="#1C6B41">Where you can actually reach CBD customers</text>
<text x="40" y="100" font-size="21" fill="#4B5563">Google Ads and Meta both restrict CBD advertising heavily. Organic search has no such ceiling.</text>
{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Google Ads and Meta advertising policies, verified December 2026</text></svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()
    for name, fn in [("cbd-seo-keyword-stats", stat_tile_row), ("cbd-seo-compliance-comparison", compliance_comparison_bars)]:
        svg, W, H = fn()
        pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
        pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
        pg.screenshot(path=name + ".png")
        Image.open(name + ".png").convert("RGB").save(name + ".jpg", quality=92)
        pg.close()
    br.close()
print("ok")
