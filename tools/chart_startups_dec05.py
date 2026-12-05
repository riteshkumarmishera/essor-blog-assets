from playwright.sync_api import sync_playwright
from PIL import Image
FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"

def keyword_volume_bars():
    W, H = 1500, 686
    data = [
        ("seo for startups", 390, "#0B4F2E"),
        ("startup seo", 390, "#0B4F2E"),
        ("startup seo services", 260, "#3DA883"),
        ("startup seo company", 110, "#3DA883"),
        ("startup seo consultant", 70, "#3DA883"),
    ]
    max_v = 390
    x0, y0 = 360, 186
    bar_h = 64
    gap = 32
    max_bar_w = 980
    out = ""
    for i, (label, vol, color) in enumerate(data):
        y = y0 + i * (bar_h + gap)
        w = max_bar_w * (vol / max_v)
        out += f'<text x="{x0-20}" y="{y+bar_h/2+8}" text-anchor="end" font-size="23" font-weight="700" fill="#1F2937">{label}</text>'
        out += f'<rect x="{x0}" y="{y}" width="{w}" height="{bar_h}" rx="8" fill="{color}"/>'
        out += f'<text x="{x0+w+16}" y="{y+bar_h/2+8}" font-size="24" font-weight="800" fill="#0B4F2E">{vol}/mo</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="33" font-weight="800" fill="#0B4F2E">Where the real search volume sits</text>
<text x="40" y="100" font-size="21" fill="#4B5563">US monthly searches for this keyword cluster, pulled from Ubersuggest</text>
<rect x="40" y="122" width="760" height="40" rx="8" fill="#EAF6EF"/>
<text x="58" y="148" font-size="19" font-weight="700" fill="#0B4F2E">Worked example — run this same check on your own core keyword</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg, W, H

def cost_comparison_bars():
    W, H = 1600, 620
    data = [
        ("DIY (free/cheap tools)", "$0-$150/mo", 0, 150, "#A7D9C6"),
        ("Freelancer (hourly)", "$40-$150/hr", 40, 150, "#3DA883"),
        ("SEO consultant (retainer)", "$1.5k-$5k/mo", 1500, 5000, "#0B4F2E"),
        ("Full-service agency", "$2.5k-$10k+/mo", 2500, 10000, "#0B4F2E"),
    ]
    x0, y0 = 420, 150
    bar_h = 70
    gap = 36
    max_bar_w = 800
    max_scale = 10000
    out = ""
    for i, (label, display, lo, hi, color) in enumerate(data):
        y = y0 + i * (bar_h + gap)
        w = max_bar_w * (hi / max_scale)
        w = max(w, 60)
        out += f'<text x="{x0-20}" y="{y+bar_h/2-2}" text-anchor="end" font-size="22" font-weight="700" fill="#1F2937">{label}</text>'
        out += f'<rect x="{x0}" y="{y}" width="{w}" height="{bar_h}" rx="8" fill="{color}"/>'
        out += f'<text x="{x0+w+16}" y="{y+bar_h/2+8}" font-size="23" font-weight="800" fill="#0B4F2E">{display}</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="33" font-weight="800" fill="#0B4F2E">What each option actually costs</text>
<text x="40" y="100" font-size="21" fill="#4B5563">Typical US market ranges by engagement type, not a quote for any one vendor</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Illustrative ranges based on typical market rates. Get written quotes before committing.</text></svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()

    svg, W, H = keyword_volume_bars()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="seo-for-startups-keyword-volumes.png")
    Image.open("seo-for-startups-keyword-volumes.png").convert("RGB").save("seo-for-startups-keyword-volumes.jpg", quality=92)

    svg2, W2, H2 = cost_comparison_bars()
    pg2 = br.new_page(viewport={"width": W2, "height": H2}, device_scale_factor=1.5)
    pg2.set_content(f'<html><body style="margin:0">{svg2}</body></html>')
    pg2.screenshot(path="seo-for-startups-cost-comparison.png")
    Image.open("seo-for-startups-cost-comparison.png").convert("RGB").save("seo-for-startups-cost-comparison.jpg", quality=92)

    br.close()
print("ok")
