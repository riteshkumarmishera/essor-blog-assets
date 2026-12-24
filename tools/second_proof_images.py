from playwright.sync_api import sync_playwright
from PIL import Image
import os

W, H = 1536, 864
OUT = "./out_proof/"
os.makedirs(OUT, exist_ok=True)

INK = "#2A2A2A"
SUB = "#6B6B6B"

# ---------- 1. Cafe-seo: process timeline (Where to Start phases) ----------
def cafe_timeline_svg():
    steps = [
        ("Week 1", "Fix the Google profile basics", "Correct category, real menu items, current hours, ten real photos"),
        ("Weeks 2-4", "Build the two pages", "Stay-and-work page, grab-and-go page, QR review request at the register"),
        ("Month 2", "Add schema and citations", "Schema markup live, Yelp, TripAdvisor, and delivery platforms claimed"),
        ("Month 3+", "Watch and update", "Measurement table, seasonal pages on schedule, review responses"),
    ]
    BROWN = "#6F4E37"
    CREAM = "#F2E6D8"
    y = 420
    x_start, x_end = 280, W - 280
    n = len(steps)
    gap = (x_end - x_start) / (n - 1)

    def wrap(s, max_chars=18):
        words = s.split()
        if len(" ".join(words)) <= max_chars:
            return [" ".join(words)]
        mid = len(words) // 2
        return [" ".join(words[:mid]), " ".join(words[mid:])]

    nodes = ""
    for i, (phase, title, detail) in enumerate(steps):
        cx = x_start + i * gap
        nodes += f'''
<circle cx="{cx}" cy="{y}" r="22" fill="{BROWN}"/>
<circle cx="{cx}" cy="{y}" r="10" fill="#fff"/>
<text x="{cx}" y="{y-50}" text-anchor="middle" font-size="26" font-weight="700" fill="{BROWN}" font-family="Arial, sans-serif">{phase}</text>
'''
        title_lines = wrap(title, 18)
        ty = y + 62
        for line in title_lines:
            nodes += f'<text x="{cx}" y="{ty}" text-anchor="middle" font-size="22" font-weight="700" fill="{INK}" font-family="Arial, sans-serif">{line}</text>'
            ty += 28
        detail_lines = wrap(detail, 26)
        dy = ty + 12
        for line in detail_lines:
            nodes += f'<text x="{cx}" y="{dy}" text-anchor="middle" font-size="17" fill="{SUB}" font-family="Arial, sans-serif">{line}</text>'
            dy += 24
    return f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="70" font-size="36" font-weight="700" fill="{INK}" font-family="Arial, sans-serif">Where to start, in order</text>
<text x="60" y="104" font-size="22" fill="{SUB}" font-family="Arial, sans-serif">Each phase earns the next one</text>
<line x1="{x_start}" y1="{y}" x2="{x_end}" y2="{y}" stroke="{CREAM}" stroke-width="10"/>
{nodes}
</svg>'''

# ---------- 2. Winery-seo: four-revenue-stream icon checklist ----------
def winery_checklist_svg():
    rows = [
        ("Tasting room", "Hours, reservation link, whether dogs or kids are welcome"),
        ("Wine club", "Shipment frequency, allocation policy, cancellation terms"),
        ("Event & venue", "Capacity, catering rules, a real starting price range"),
        ("Online store", "Shipping states served, case pricing, age verification"),
    ]
    WINE = "#6E1E3A"
    top, row_h = 180, 150
    items = ""
    for i, (label, detail) in enumerate(rows):
        y = top + i * row_h
        items += f'''
<rect x="80" y="{y-38}" width="56" height="56" rx="14" fill="{WINE}"/>
<text x="108" y="{y}" text-anchor="middle" font-size="28" fill="#fff" font-family="Arial, sans-serif" font-weight="700">{i+1}</text>
<text x="160" y="{y-8}" font-size="28" font-weight="700" fill="{INK}" font-family="Arial, sans-serif">{label}</text>
<text x="160" y="{y+24}" font-size="20" fill="{SUB}" font-family="Arial, sans-serif">{detail}</text>
<line x1="80" y1="{y+60}" x2="{W-80}" y2="{y+60}" stroke="#EDE3E7" stroke-width="2"/>
'''
    return f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="70" font-size="36" font-weight="700" fill="{INK}" font-family="Arial, sans-serif">Four businesses, four pages</text>
<text x="60" y="104" font-size="22" fill="{SUB}" font-family="Arial, sans-serif">What each page has to cover</text>
{items}
</svg>'''

# ---------- 3. Insurance-brokers: personal vs commercial comparison bar ----------
def insurance_comparison_svg():
    rows = [
        ("Buyer question", "Price and speed", "Do you understand my industry"),
        ("Quote process", "Instant, automated", "Depends on payroll, claims history, equipment"),
        ("Page needed", "Simple, one page", "Dedicated page, its own proof and terms"),
        ("GBP category fit", "Insurance agency", "Insurance broker, multi-carrier"),
    ]
    BLUE = "#1F4E79"
    GOLD = "#B8860B"
    top, row_h = 190, 150
    col_l, col_r = 560, 1050
    items = f'<text x="{col_l}" y="150" text-anchor="middle" font-size="24" font-weight="700" fill="{BLUE}" font-family="Arial, sans-serif">Personal lines</text>'
    items += f'<text x="{col_r}" y="150" text-anchor="middle" font-size="24" font-weight="700" fill="{GOLD}" font-family="Arial, sans-serif">Commercial lines</text>'
    for i, (label, left, right) in enumerate(rows):
        y = top + i * row_h
        items += f'''
<text x="60" y="{y}" font-size="22" font-weight="700" fill="{INK}" font-family="Arial, sans-serif">{label}</text>
<rect x="340" y="{y-30}" width="440" height="52" rx="10" fill="#E8F0F8"/>
<text x="{col_l}" y="{y+5}" text-anchor="middle" font-size="19" fill="{BLUE}" font-family="Arial, sans-serif">{left}</text>
<rect x="830" y="{y-30}" width="440" height="52" rx="10" fill="#FBF1DD"/>
<text x="{col_r}" y="{y+5}" text-anchor="middle" font-size="19" fill="{GOLD}" font-family="Arial, sans-serif">{right}</text>
'''
    return f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W}" height="{H}" fill="#FFFFFF"/>
<text x="60" y="70" font-size="36" font-weight="700" fill="{INK}" font-family="Arial, sans-serif">Two buyers, two pages</text>
<text x="60" y="104" font-size="22" fill="{SUB}" font-family="Arial, sans-serif">Why one blended page serves neither well</text>
{items}
</svg>'''

jobs = [
    ("cafe-seo-timeline", cafe_timeline_svg()),
    ("winery-seo-revenue-checklist", winery_checklist_svg()),
    ("insurance-brokers-comparison", insurance_comparison_svg()),
]

with sync_playwright() as p:
    br = p.chromium.launch()
    for name, svg in jobs:
        pg = br.new_page(viewport={"width": W, "height": H})
        html = f'<!doctype html><html><body style="margin:0">{svg}</body></html>'
        open(OUT + name + ".html", "w").write(html)
        pg.set_content(html)
        pg.screenshot(path=OUT + name + ".png")
        pg.close()
    br.close()

for name, _ in jobs:
    im = Image.open(OUT + name + ".png").convert("RGB")
    im.save(OUT + name + ".webp", quality=92)

print("ok")
