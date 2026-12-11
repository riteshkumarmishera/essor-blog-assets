import math
from playwright.sync_api import sync_playwright
from PIL import Image

FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"
NAVY = "#3B0764"
PURPLE = "#6D28D9"
LIGHT = "#DDD6FE"
AMBER = "#F5A524"
GRAY = "#6B7280"
RED = "#DC2626"


def demand_pie():
    W, H = 1150, 640
    data = [
        ("Home inspector near me", 27100, PURPLE),
        ("Home inspection cost", 18100, AMBER),
        ("How much do a home inspection cost", 8100, "#A78BFA"),
    ]
    total = sum(v for _, v, _ in data)
    cx, cy, r = 320, 320, 190
    start_angle = -90
    paths = ""
    legend = ""
    ly = 160
    for label, val, color in data:
        frac = val / total
        angle = frac * 360
        end_angle = start_angle + angle
        x1 = cx + r * math.cos(math.radians(start_angle))
        y1 = cy + r * math.sin(math.radians(start_angle))
        x2 = cx + r * math.cos(math.radians(end_angle))
        y2 = cy + r * math.sin(math.radians(end_angle))
        large = 1 if angle > 180 else 0
        paths += f'<path d="M{cx},{cy} L{x1:.2f},{y1:.2f} A{r},{r} 0 {large} 1 {x2:.2f},{y2:.2f} Z" fill="{color}" stroke="#FFFFFF" stroke-width="3"/>'
        mid_angle = math.radians((start_angle + end_angle) / 2)
        lx = cx + (r * 0.62) * math.cos(mid_angle)
        ly2 = cy + (r * 0.62) * math.sin(mid_angle)
        pct = round(frac * 100)
        paths += f'<text x="{lx:.0f}" y="{ly2:.0f}" text-anchor="middle" font-size="26" font-weight="800" fill="#FFFFFF">{pct}%</text>'
        legend += f'<rect x="660" y="{ly}" width="22" height="22" rx="5" fill="{color}"/>'
        words_l = label.split()
        if len(words_l) > 4:
            mid_l = (len(words_l) + 1) // 2
            l1_label = " ".join(words_l[:mid_l])
            l2_label = " ".join(words_l[mid_l:])
            legend += f'<text x="692" y="{ly+17}" font-size="18" font-weight="700" fill="{NAVY}">{l1_label}</text>'
            legend += f'<text x="692" y="{ly+40}" font-size="18" font-weight="700" fill="{NAVY}">{l2_label}</text>'
            ly += 20
        else:
            legend += f'<text x="692" y="{ly+17}" font-size="18" font-weight="700" fill="{NAVY}">{label}</text>'
        legend += f'<text x="692" y="{ly+40}" font-size="16" fill="{GRAY}">{val:,} searches/mo</text>'
        start_angle = end_angle
        ly += 90

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="58" font-size="30" font-weight="800" fill="{NAVY}">Where buyer demand actually splits</text>
<text x="40" y="92" font-size="19" fill="{GRAY}">Real customer search volume, US, monthly</text>
{paths}
{legend}
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: Ubersuggest, US monthly search volume, December 2026</text>
</svg>'''
    return svg, W, H


def suspension_risk_boxes():
    W, H = 1500, 560
    boxes = [
        ("Radius-based service area", "Google doesn't allow setting a radius. Use city or postal code instead, or the profile can lose visibility with no warning."),
        ("Address visible when it shouldn't be", "You inspect houses at the buyer's address, not your own. A service-area business hides its base address in the profile settings."),
        ("A name stuffed with city or keyword text", "\"ABC Home Inspections Near Me - Dallas\" violates Google's naming rules. Use the real name from your signage and paperwork only."),
    ]
    box_w, box_h = 440, 340
    gap = 60
    x0, y0 = 50, 150
    out = ""
    for i, (title, body) in enumerate(boxes):
        x = x0 + i * (box_w + gap)
        out += f'<rect x="{x}" y="{y0}" width="{box_w}" height="{box_h}" rx="18" fill="#FAF5FF" stroke="{PURPLE}" stroke-width="2.5"/>'
        out += f'<circle cx="{x+50}" cy="{y0+50}" r="26" fill="{RED}"/>'
        out += f'<text x="{x+50}" y="{y0+59}" text-anchor="middle" font-size="26" font-weight="800" fill="#FFFFFF">!</text>'
        words = title.split()
        mid = (len(words) + 1) // 2
        l1, l2 = " ".join(words[:mid]), " ".join(words[mid:])
        out += f'<text x="{x+30}" y="{y0+110}" font-size="23" font-weight="800" fill="{NAVY}">{l1}</text>'
        if l2:
            out += f'<text x="{x+30}" y="{y0+138}" font-size="23" font-weight="800" fill="{NAVY}">{l2}</text>'
        # wrap body text manually at ~34 chars
        import textwrap
        lines = textwrap.wrap(body, width=34)
        ty = y0 + 178
        for ln in lines:
            out += f'<text x="{x+30}" y="{ty}" font-size="17" fill="{GRAY}">{ln}</text>'
            ty += 26
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="60" font-size="30" font-weight="800" fill="{NAVY}">Three setup mistakes behind most suspensions</text>
<text x="40" y="96" font-size="19" fill="{GRAY}">Google Business Profile risks specific to inspection businesses</text>
{out}
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: Google Business Profile guidelines, support.google.com, December 2026</text>
</svg>'''
    return svg, W, H


def service_area_map():
    W, H = 1000, 640
    cx, cy = 500, 340
    r_outer = 230
    cities = [
        (0, "Downtown", 70),
        (60, "Westside", 150),
        (130, "Lakeview", 190),
        (190, "Northfield", 160),
        (250, "Millbrook", 200),
        (320, "Eastport", 140),
    ]
    dots = ""
    for ang, name, dist in cities:
        rad = math.radians(ang)
        x = cx + dist * math.cos(rad)
        y = cy + dist * math.sin(rad)
        dots += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{AMBER}" stroke="#FFFFFF" stroke-width="2"/>'
        dots += f'<text x="{x:.0f}" y="{y-16:.0f}" text-anchor="middle" font-size="15" font-weight="700" fill="{NAVY}">{name}</text>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#F5F3FF"/>
<text x="40" y="58" font-size="30" font-weight="800" fill="{NAVY}">Set up as a service-area business</text>
<text x="40" y="92" font-size="19" fill="{GRAY}">Defined by city or postal code, never a radius, within about a 2-hour drive</text>
<circle cx="{cx}" cy="{cy}" r="{r_outer}" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-dasharray="10 8"/>
{dots}
<circle cx="{cx}" cy="{cy}" r="16" fill="{NAVY}"/>
<path d="M{cx} {cy-34} L{cx-14} {cy-12} L{cx+14} {cy-12} Z" fill="{NAVY}"/>
<text x="{cx}" y="{cy+48}" text-anchor="middle" font-size="16" font-weight="800" fill="{NAVY}">Your base (hidden on profile)</text>
<rect x="40" y="{H-110}" width="22" height="22" rx="5" fill="{AMBER}"/>
<text x="70" y="{H-93}" font-size="17" fill="{NAVY}">Listed service area (city / postal code)</text>
<rect x="40" y="{H-76}" width="22" height="4" fill="{PURPLE}"/>
<text x="70" y="{H-66}" font-size="17" fill="{NAVY}">Roughly the outer edge of a workable radius</text>
<text x="40" y="{H-26}" font-size="16" fill="{GRAY}">Source: Google Business Profile service-area guidelines, support.google.com</text>
</svg>'''
    return svg, W, H


with sync_playwright() as p:
    br = p.chromium.launch()

    svg, W, H = demand_pie()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="seo-for-home-inspectors-demand-pie.png")
    Image.open("seo-for-home-inspectors-demand-pie.png").convert("RGB").save("seo-for-home-inspectors-demand-pie.jpg", quality=92)
    Image.open("seo-for-home-inspectors-demand-pie.png").convert("RGB").save("seo-for-home-inspectors-demand-pie.webp", quality=88)

    svg2, W2, H2 = suspension_risk_boxes()
    pg2 = br.new_page(viewport={"width": W2, "height": H2}, device_scale_factor=1.5)
    pg2.set_content(f'<html><body style="margin:0">{svg2}</body></html>')
    pg2.screenshot(path="seo-for-home-inspectors-suspension-boxes.png")
    Image.open("seo-for-home-inspectors-suspension-boxes.png").convert("RGB").save("seo-for-home-inspectors-suspension-boxes.jpg", quality=92)
    Image.open("seo-for-home-inspectors-suspension-boxes.png").convert("RGB").save("seo-for-home-inspectors-suspension-boxes.webp", quality=88)

    svg3, W3, H3 = service_area_map()
    pg3 = br.new_page(viewport={"width": W3, "height": H3}, device_scale_factor=1.5)
    pg3.set_content(f'<html><body style="margin:0">{svg3}</body></html>')
    pg3.screenshot(path="seo-for-home-inspectors-service-area-map.png")
    Image.open("seo-for-home-inspectors-service-area-map.png").convert("RGB").save("seo-for-home-inspectors-service-area-map.jpg", quality=92)
    Image.open("seo-for-home-inspectors-service-area-map.png").convert("RGB").save("seo-for-home-inspectors-service-area-map.webp", quality=88)

    br.close()
print("ok")
