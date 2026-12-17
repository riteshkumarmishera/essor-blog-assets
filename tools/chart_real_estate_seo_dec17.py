import math
from playwright.sync_api import sync_playwright

W, H = 1300, 700

def demand_bar():
    rows = [
        ("Homes for sale near me", 368000, True),
        ("Open houses near me", 49500, False),
        ("Recently sold homes near me", 5400, False),
        ("New listings near me", 2900, False),
    ]
    L, R, T, B = 400, 1100, 60, 600
    maxv = 368000
    def x(v):
        return L + (math.log10(max(v, 1)) / math.log10(maxv)) * (R - L)
    bars = ""
    rh = 86
    gap = 36
    y0 = T + 10
    for i, (label, vol, hl) in enumerate(rows):
        y = y0 + i * (rh + gap)
        w = x(vol) - L
        col = "#1D4ED8" if hl else "#93C5FD"
        bars += f'<rect x="{L}" y="{y}" width="{w}" height="{rh}" rx="14" fill="{col}"/>'
        bars += f'<text x="{L - 20}" y="{y + rh/2 + 8}" font-size="26" text-anchor="end" fill="#1E293B" font-family="Arial, sans-serif">{label}</text>'
        bars += f'<text x="{x(vol) + 16}" y="{y + rh/2 + 8}" font-size="26" font-weight="700" fill="#1E293B" font-family="Arial, sans-serif">{vol:,}</text>'
    svg = f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="{L}" y="36" font-size="30" font-weight="700" fill="#0F172A" font-family="Arial, sans-serif">Monthly US Search Volume</text>
{bars}
<line x1="{L}" y1="{B+20}" x2="{R}" y2="{B+20}" stroke="#CBD5E1" stroke-width="2"/>
<text x="{L}" y="{B+56}" font-size="20" fill="#64748B" font-family="Arial, sans-serif">Source: Ubersuggest, US monthly search volume, December 2026. Log scale.</text>
</svg>'''
    return svg

def render(svg, outname):
    html = f'<!doctype html><html><body style="margin:0;padding:0">{svg}</body></html>'
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": W, "height": H})
        pg.set_content(html)
        pg.screenshot(path=outname + ".png")
        br.close()

name = "/home/claude/essor-blog-assets/images/real-estate-seo-demand-bar"
render(demand_bar(), name)
print("rendered", name)
