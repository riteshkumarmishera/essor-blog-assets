import textwrap
from playwright.sync_api import sync_playwright
from PIL import Image

FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"
NAVY = "#0B3D28"
GREEN = "#1E8A5F"
LIGHT = "#D7F2E4"
GOLD = "#C98A12"
GRAY = "#6B7280"


def stat_tiles():
    W, H = 1150, 620
    tiles = [
        ("cpa near me", "74,000", "searches/mo"),
        ("tax preparer near me", "90,500", "searches/mo"),
        ("accountant near me", "33,100", "searches/mo"),
        ("small business accountant near me", "2,400", "searches/mo"),
    ]
    tw, th = 500, 190
    gap = 50
    x0, y0 = 75, 150
    body = ""
    for i, (label, num, unit) in enumerate(tiles):
        x = x0 + (i % 2) * (tw + gap)
        y = y0 + (i // 2) * (th + gap)
        body += f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="18" fill="{LIGHT}"/>'
        body += f'<rect x="{x}" y="{y}" width="10" height="{th}" rx="5" fill="{GREEN}"/>'
        body += f'<text x="{x+40}" y="{y+78}" font-size="52" font-weight="800" fill="{NAVY}">{num}</text>'
        body += f'<text x="{x+40}" y="{y+112}" font-size="20" fill="{GRAY}">{unit}</text>'
        words = textwrap.wrap(f'"{label}"', width=34)
        for j, w in enumerate(words):
            body += f'<text x="{x+40}" y="{y+148 + j*24}" font-size="20" font-weight="700" fill="{GREEN}">{w}</text>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="58" font-size="30" font-weight="800" fill="{NAVY}">What your future clients actually type</text>
<text x="40" y="92" font-size="19" fill="{GRAY}">Real monthly US search volume, the demand side of this market</text>
{body}
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: Ubersuggest, US monthly search volume, December 2026.</text>
</svg>'''
    return svg, W, H


def timeline():
    W, H = 1250, 560
    phases = [
        ("Months 1-3", "Fix the foundation", [
            "Correct GBP categories set",
            "Schema and citations added",
            "First topic cluster published",
        ]),
        ("Months 3-6", "First real movement", [
            "Long-tail terms start ranking",
            "GBP calls and direction requests rise",
            "First retainer-style inquiries arrive",
        ]),
        ("Months 6-12", "Compounding", [
            "Content library matures",
            "Reviews and citations build authority",
            "Referral + search both feed the pipeline",
        ]),
    ]
    col_w = 370
    gap = 35
    x0, y0 = 50, 150
    body = f'<line x1="{x0+30}" y1="{y0-30}" x2="{x0+30+2*(col_w+gap)+col_w}" y2="{y0-30}" stroke="{GREEN}" stroke-width="6"/>'
    for i, (label, sub, items) in enumerate(phases):
        x = x0 + i * (col_w + gap)
        body += f'<circle cx="{x+30}" cy="{y0-30}" r="16" fill="{GOLD}"/>'
        body += f'<text x="{x+30}" y="{y0-24}" text-anchor="middle" font-size="17" font-weight="800" fill="{NAVY}">{i+1}</text>'
        body += f'<rect x="{x}" y="{y0}" width="{col_w}" height="360" rx="16" fill="{LIGHT}"/>'
        body += f'<text x="{x+26}" y="{y0+48}" font-size="24" font-weight="800" fill="{NAVY}">{label}</text>'
        body += f'<text x="{x+26}" y="{y0+78}" font-size="18" font-weight="700" fill="{GREEN}">{sub}</text>'
        ty = y0 + 118
        for it in items:
            body += f'<circle cx="{x+34}" cy="{ty-6}" r="5" fill="{GOLD}"/>'
            lines = textwrap.wrap(it, width=28)
            for j, ln in enumerate(lines):
                body += f'<text x="{x+52}" y="{ty + j*22}" font-size="17" fill="{NAVY}">{ln}</text>'
            ty += 22 * max(len(lines), 1) + 24

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="58" font-size="30" font-weight="800" fill="{NAVY}">What actually happens, phase by phase</text>
<text x="40" y="92" font-size="19" fill="{GRAY}">A realistic timeline, not a 30-day promise</text>
{body}
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: typical local-SEO ramp for a regulated professional-services niche, compiled December 2026.</text>
</svg>'''
    return svg, W, H


with sync_playwright() as p:
    br = p.chromium.launch()
    for fn, name in [(stat_tiles, "seo-for-accountants-demand-tiles"),
                      (timeline, "seo-for-accountants-timeline")]:
        svg, W, H = fn()
        pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
        pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
        path = f"/home/claude/essor-blog-assets/images/{name}.png"
        pg.screenshot(path=path)
        im = Image.open(path).convert("RGB")
        im.save(path.replace(".png", ".jpg"), quality=92)
        im.save(path.replace(".png", ".webp"), quality=88)
        print(name, "ok")
    br.close()
