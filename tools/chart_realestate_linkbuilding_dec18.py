from playwright.sync_api import sync_playwright
from PIL import Image

FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"
DARK = "#500724"
ROSE = "#BE185D"
LIGHTROSE = "#FBCFE8"
GOLD = "#D97706"
GRAY = "#6B7280"
GREEN = "#16A34A"


def refdomain_bar():
    W, H = 1150, 700
    data = [
        ("Searchenginejournal.com guide", 69),
        ("Realestatewebmasters.com guide", 9),
        ("Linkmetrics.io list page", 4),
        ("Linkbuilder.io list page", 4),
        ("Serpsgrowth.com list page", 3),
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
        w = max((val / maxv) * bar_area, 10)
        color = ROSE if i == 0 else LIGHTROSE
        text_color = "#FFFFFF" if i == 0 else DARK
        bars += f'<rect x="{chart_left}" y="{y}" width="{w:.1f}" height="{bar_h}" rx="10" fill="{color}"/>'
        bars += f'<text x="{chart_left-16}" y="{y+bar_h/2+7}" text-anchor="end" font-size="19" font-weight="700" fill="{DARK}">{label}</text>'
        if w > 90:
            val_x = chart_left + w - 14
            bars += f'<text x="{val_x:.1f}" y="{y+bar_h/2+7}" text-anchor="end" font-size="20" font-weight="800" fill="{text_color}">{val}</text>'
        else:
            val_x = chart_left + w + 14
            bars += f'<text x="{val_x:.1f}" y="{y+bar_h/2+7}" text-anchor="start" font-size="20" font-weight="800" fill="{DARK}">{val}</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="29" font-weight="800" fill="{DARK}">Referring domains earned, by guide</text>
<text x="40" y="84" font-size="18" fill="{GRAY}">Real backlink data behind five published real estate link-building guides</text>
{bars}
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: Ubersuggest content-idea data, referring domains per page, December 2026</text>
</svg>'''
    return svg, W, H


def pitch_process():
    W, H = 1300, 560
    steps = [
        ("1", "Find a live query", [
            "Scan HARO, Featured,",
            "Connectively, or Qwoted for a",
            "reporter asking about your market.",
        ]),
        ("2", "Pitch with real data", [
            "Answer fast with a specific",
            "number or local fact, not a",
            "generic agency blurb.",
        ]),
        ("3", "Earn the citation", [
            "The reporter quotes you and",
            "links back to the source",
            "page you pitched.",
        ]),
    ]
    box_w, box_h = 330, 300
    gap = 70
    total_w = box_w * 3 + gap * 2
    start_x = (W - total_w) / 2
    y0 = 150
    parts = ""
    for i, (num, title, lines) in enumerate(steps):
        x = start_x + i * (box_w + gap)
        parts += f'<rect x="{x}" y="{y0}" width="{box_w}" height="{box_h}" rx="20" fill="#FDF2F8" stroke="{ROSE}" stroke-width="2.5"/>'
        parts += f'<circle cx="{x+54}" cy="{y0+54}" r="28" fill="{ROSE}"/>'
        parts += f'<text x="{x+54}" y="{y0+63}" text-anchor="middle" font-size="26" font-weight="800" fill="#FFFFFF">{num}</text>'
        parts += f'<text x="{x+box_w/2}" y="{y0+120}" text-anchor="middle" font-size="22" font-weight="800" fill="{DARK}">{title}</text>'
        for li, line in enumerate(lines):
            parts += f'<text x="{x+box_w/2}" y="{y0+158+li*24}" text-anchor="middle" font-size="16" fill="{GRAY}">{line}</text>'
        if i < 2:
            ax = x + box_w + 14
            parts += f'<path d="M{ax} {y0+box_h/2} L{ax+42} {y0+box_h/2}" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>'
            parts += f'<path d="M{ax+30} {y0+box_h/2-12} L{ax+44} {y0+box_h/2} L{ax+30} {y0+box_h/2+12}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="29" font-weight="800" fill="{DARK}">How a journalist pitch turns into a link</text>
<text x="40" y="84" font-size="18" fill="{GRAY}">The three-step workflow behind every earned real estate backlink</text>
{parts}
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
    im.save(outname + ".webp", "WEBP", quality=90)


if __name__ == "__main__":
    svg1, w1, h1 = refdomain_bar()
    render(svg1, w1, h1, "/home/claude/essor-blog-assets/images/real-estate-link-building-refdomains")
    svg2, w2, h2 = pitch_process()
    render(svg2, w2, h2, "/home/claude/essor-blog-assets/images/real-estate-link-building-pitch-process")
    print("done")
