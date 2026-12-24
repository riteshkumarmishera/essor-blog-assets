from playwright.sync_api import sync_playwright
from PIL import Image
import os

W, H = 1536, 864
OUT = "./out_proof/"
os.makedirs(OUT, exist_ok=True)

INK = "#2A2A2A"
SUB = "#6B6B6B"
PINK = "#C2185B"
CREAM = "#FBE9EE"

def funnel_svg():
    steps = [
        ("1", "Inquiry", "Event date, guest count, style"),
        ("2", "Consultation", "Tasting appointment, design talk"),
        ("3", "Deposit", "Policy and lead time stated plainly"),
        ("4", "Design approval", "Fondant vs buttercream, final look"),
        ("5", "Pickup or delivery", "Cutoff times, delivery radius"),
    ]
    y = 420
    x_start, x_end = 180, W - 180
    n = len(steps)
    gap = (x_end - x_start) / (n - 1)

    def wrap(s, max_chars=20):
        words = s.split()
        if len(" ".join(words)) <= max_chars:
            return [" ".join(words)]
        mid = len(words) // 2
        return [" ".join(words[:mid]), " ".join(words[mid:])]

    nodes = ""
    for i, (num, title, detail) in enumerate(steps):
        cx = x_start + i * gap
        nodes += f'''
<rect x="{cx-34}" y="{y-34}" width="68" height="68" rx="16" fill="{PINK}"/>
<text x="{cx}" y="{y+12}" text-anchor="middle" font-size="32" font-weight="700" fill="#fff" font-family="Arial, sans-serif">{num}</text>
'''
        title_lines = wrap(title, 16)
        ty = y + 74
        for line in title_lines:
            nodes += f'<text x="{cx}" y="{ty}" text-anchor="middle" font-size="22" font-weight="700" fill="{INK}" font-family="Arial, sans-serif">{line}</text>'
            ty += 28
        detail_lines = wrap(detail, 22)
        dy = ty + 10
        for line in detail_lines:
            nodes += f'<text x="{cx}" y="{dy}" text-anchor="middle" font-size="16" fill="{SUB}" font-family="Arial, sans-serif">{line}</text>'
            dy += 22
        if i < n - 1:
            ax1 = cx + 50
            ax2 = cx + gap - 50
            nodes += f'<path d="M {ax1} {y} L {ax2} {y}" stroke="{CREAM}" stroke-width="8" marker-end="url(#arrow)"/>'
    return f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<defs>
<marker id="arrow" markerWidth="12" markerHeight="12" refX="8" refY="4" orient="auto">
<path d="M0,0 L8,4 L0,8 Z" fill="{CREAM}"/>
</marker>
</defs>
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="70" font-size="36" font-weight="700" fill="{INK}" font-family="Arial, sans-serif">The custom-order page has to carry a buyer through five steps</text>
<text x="60" y="104" font-size="22" fill="{SUB}" font-family="Arial, sans-serif">What the page should answer before the phone ever rings</text>
{nodes}
</svg>'''

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    html = f'<!doctype html><html><body style="margin:0">{funnel_svg()}</body></html>'
    open(OUT + "bakery-seo-order-funnel.html", "w").write(html)
    pg.set_content(html)
    pg.screenshot(path=OUT + "bakery-seo-order-funnel.png")
    br.close()

im = Image.open(OUT + "bakery-seo-order-funnel.png").convert("RGB")
im.save(OUT + "bakery-seo-order-funnel.webp", quality=92)
print("ok")
