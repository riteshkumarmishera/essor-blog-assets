from playwright.sync_api import sync_playwright
from PIL import Image
FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"

def review_checklist():
    W, H = 1500, 640
    good = [
        "Rating and review count come from real, on-site customer reviews",
        "Every review has an author, a date, and a rating value",
        "Incentivized reviews are clearly disclosed, not hidden",
    ]
    bad = [
        "Reviews copied in from a different retailer or review aggregator",
        "Ratings invented or averaged without real customer reviews behind them",
        "Paid or incentivized reviews shown with no disclosure at all",
    ]
    out = ""
    y = 150
    out += f'<circle cx="52" cy="{y-14}" r="18" fill="#15803D"/><path d="M43 {y-14} L50 {y-7} L63 {y-24}" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    out += f'<text x="86" y="{y}" font-size="24" font-weight="800" fill="#065F46">What keeps Review markup compliant</text>'
    y += 56
    for line in good:
        out += f'<circle cx="52" cy="{y-8}" r="13" fill="#DCFCE7" stroke="#15803D" stroke-width="3"/><path d="M46 {y-8} L50 {y-3} L59 {y-15}" fill="none" stroke="#15803D" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        out += f'<text x="86" y="{y}" font-size="21" fill="#1F2937">{line}</text>'
        y += 54
    y += 36
    out += f'<circle cx="52" cy="{y-14}" r="18" fill="#B91C1C"/><path d="M44 {y-22} L60 {y-6} M60 {y-22} L44 {y-6}" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>'
    out += f'<text x="86" y="{y}" font-size="24" font-weight="800" fill="#7F1D1D">What breaks Google&#39;s review-snippet rules</text>'
    y += 56
    for line in bad:
        out += f'<circle cx="52" cy="{y-8}" r="13" fill="#FEE2E2" stroke="#B91C1C" stroke-width="3"/><path d="M46 {y-16} L58 {y-4} M58 {y-16} L46 {y-4}" fill="none" stroke="#B91C1C" stroke-width="4" stroke-linecap="round"/>'
        out += f'<text x="86" y="{y}" font-size="21" fill="#1F2937">{line}</text>'
        y += 54

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="30" y="56" font-size="33" font-weight="800" fill="#111827">Review schema: compliant versus risky</text>
<text x="30" y="92" font-size="21" fill="#4B5563">Based on Google's own Review and AggregateRating structured data guidelines</text>
{out}
<text x="30" y="{H-24}" font-size="18" fill="#6B7280">Source: Google Search Central structured data documentation.</text></svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()
    svg, W, H = review_checklist()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="b2c-seo-review-checklist.png")
    Image.open("b2c-seo-review-checklist.png").convert("RGB").save("b2c-seo-review-checklist.jpg", quality=92)
    br.close()
print("ok")
