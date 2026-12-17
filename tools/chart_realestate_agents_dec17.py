from playwright.sync_api import sync_playwright
from PIL import Image

FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"
NAVY = "#172554"
BLUE = "#1D4ED8"
LIGHTBLUE = "#BFDBFE"
AMBER = "#F5A524"
GRAY = "#6B7280"
RED = "#DC2626"
GREEN = "#16A34A"


def demand_bar():
    W, H = 1150, 700
    data = [
        ("Real estate agent near me", 135000),
        ("Best real estate agent near me", 18100),
        ("Realtor commission", 12100),
        ("Top real estate agent near me", 8100),
        ("Commercial real estate agent near me", 3600),
        ("Local real estate agent near me", 2900),
        ("Find real estate agent near me", 1600),
    ]
    maxv = data[0][1]
    chart_left = 420
    chart_right = 1100
    bar_area = chart_right - chart_left
    bar_h = 56
    gap = 20
    y0 = 110
    bars = ""
    for i, (label, val) in enumerate(data):
        y = y0 + i * (bar_h + gap)
        w = (val / maxv) * bar_area
        color = BLUE if i == 0 else LIGHTBLUE
        text_color = "#FFFFFF" if i == 0 else NAVY
        bars += f'<rect x="{chart_left}" y="{y}" width="{w:.1f}" height="{bar_h}" rx="10" fill="{color}"/>'
        bars += f'<text x="{chart_left-16}" y="{y+bar_h/2+7}" text-anchor="end" font-size="19" font-weight="700" fill="{NAVY}">{label}</text>'
        val_x = chart_left + w + 14
        val_fill = NAVY
        if w > 140:
            val_x = chart_left + w - 14
            bars += f'<text x="{val_x:.1f}" y="{y+bar_h/2+7}" text-anchor="end" font-size="20" font-weight="800" fill="{text_color}">{val:,}</text>'
        else:
            bars += f'<text x="{val_x:.1f}" y="{y+bar_h/2+7}" text-anchor="start" font-size="20" font-weight="800" fill="{val_fill}">{val:,}</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="29" font-weight="800" fill="{NAVY}">What buyers and sellers actually search</text>
<text x="40" y="84" font-size="18" fill="{GRAY}">Real customer-facing search volume, US, monthly</text>
{bars}
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: Ubersuggest, US monthly search volume, December 2026</text>
</svg>'''
    return svg, W, H


def practitioner_chart():
    W, H = 1300, 680
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="29" font-weight="800" fill="{NAVY}">One practitioner, one profile</text>
<text x="40" y="84" font-size="18" fill="{GRAY}">How Google's individual-practitioner rule applies to agents</text>

<rect x="40" y="130" width="520" height="500" rx="20" fill="#EFF6FF" stroke="{BLUE}" stroke-width="2.5"/>
<text x="300" y="168" text-anchor="middle" font-size="20" font-weight="800" fill="{BLUE}">CORRECT</text>

<rect x="90" y="196" width="420" height="86" rx="14" fill="{BLUE}"/>
<text x="300" y="235" text-anchor="middle" font-size="20" font-weight="800" fill="#FFFFFF">Brokerage profile</text>
<text x="300" y="262" text-anchor="middle" font-size="15" fill="#DBEAFE">One listing for the firm</text>

<line x1="300" y1="282" x2="300" y2="322" stroke="{BLUE}" stroke-width="3"/>

<rect x="90" y="322" width="420" height="86" rx="14" fill="#60A5FA"/>
<text x="300" y="361" text-anchor="middle" font-size="20" font-weight="800" fill="#172554">Team profile (if any)</text>
<text x="300" y="388" text-anchor="middle" font-size="15" fill="#1E3A8A">One listing for the team</text>

<line x1="300" y1="408" x2="300" y2="448" stroke="{BLUE}" stroke-width="3"/>

<rect x="90" y="448" width="420" height="86" rx="14" fill="{AMBER}"/>
<text x="300" y="487" text-anchor="middle" font-size="20" font-weight="800" fill="#172554">You, the individual agent</text>
<text x="300" y="514" text-anchor="middle" font-size="15" fill="#78350F">One listing, matching your signage</text>

<circle cx="480" cy="565" r="22" fill="{GREEN}"/>
<text x="480" y="574" text-anchor="middle" font-size="22" font-weight="800" fill="#FFFFFF">&#10003;</text>
<text x="300" y="600" text-anchor="middle" font-size="16" fill="{GRAY}">Three profiles. Three distinct identities. No overlap.</text>

<rect x="620" y="130" width="640" height="500" rx="20" fill="#FEF2F2" stroke="{RED}" stroke-width="2.5"/>
<text x="940" y="168" text-anchor="middle" font-size="20" font-weight="800" fill="{RED}">WRONG</text>

<rect x="660" y="206" width="170" height="78" rx="12" fill="#FECACA"/>
<text x="745" y="240" text-anchor="middle" font-size="15" font-weight="700" fill="#7F1D1D">123 Oak St.</text>
<text x="745" y="260" text-anchor="middle" font-size="13" fill="#991B1B">listing profile</text>

<rect x="850" y="236" width="170" height="78" rx="12" fill="#FECACA"/>
<text x="935" y="270" text-anchor="middle" font-size="15" font-weight="700" fill="#7F1D1D">45 Elm Ave.</text>
<text x="935" y="290" text-anchor="middle" font-size="13" fill="#991B1B">listing profile</text>

<rect x="1040" y="206" width="170" height="78" rx="12" fill="#FECACA"/>
<text x="1125" y="240" text-anchor="middle" font-size="15" font-weight="700" fill="#7F1D1D">9 River Rd.</text>
<text x="1125" y="260" text-anchor="middle" font-size="13" fill="#991B1B">listing profile</text>

<rect x="750" y="340" width="170" height="78" rx="12" fill="#FECACA"/>
<text x="835" y="374" text-anchor="middle" font-size="15" font-weight="700" fill="#7F1D1D">Luxury listings</text>
<text x="835" y="394" text-anchor="middle" font-size="13" fill="#991B1B">specialty profile</text>

<rect x="940" y="340" width="170" height="78" rx="12" fill="#FECACA"/>
<text x="1025" y="374" text-anchor="middle" font-size="15" font-weight="700" fill="#7F1D1D">Rentals</text>
<text x="1025" y="394" text-anchor="middle" font-size="13" fill="#991B1B">specialty profile</text>

<circle cx="940" cy="520" r="26" fill="{RED}"/>
<text x="940" y="530" text-anchor="middle" font-size="26" font-weight="800" fill="#FFFFFF">&#10005;</text>
<text x="940" y="575" text-anchor="middle" font-size="17" font-weight="700" fill="#7F1D1D">Reviews, photos, and reputation</text>
<text x="940" y="598" text-anchor="middle" font-size="17" font-weight="700" fill="#7F1D1D">scattered across five listings</text>
</svg>'''
    return svg, W, H


def render(svg, w, h, outname):
    html = f'<!doctype html><html><body style="margin:0">{svg}</body></html>'
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": w, "height": h})
        pg.set_content(html)
        pg.screenshot(path=outname + ".png")
        br.close()
    im = Image.open(outname + ".png").convert("RGB")
    im.save(outname + ".jpg", quality=92)


if __name__ == "__main__":
    svg1, w1, h1 = demand_bar()
    render(svg1, w1, h1, "/home/claude/essor-blog-assets/images/seo-for-real-estate-agents-demand-bar")
    svg2, w2, h2 = practitioner_chart()
    render(svg2, w2, h2, "/home/claude/essor-blog-assets/images/seo-for-real-estate-agents-practitioner-chart")
    print("done")
