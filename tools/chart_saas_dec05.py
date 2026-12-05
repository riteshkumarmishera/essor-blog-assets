from playwright.sync_api import sync_playwright
from PIL import Image
FONT = "font-family:Inter,Segoe UI,Arial,sans-serif"

def funnel_stage_diagram():
    W, H = 1500, 680
    stages = [
        ("TOFU", "Category education", "1,000-3,600 searches/term", "Blog posts", "#A7D9C6", "#0B4F2E"),
        ("MOFU", "Comparison & evaluation", "480-3,600 searches/term", "Comparison pages", "#3DA883", "#FFFFFF"),
        ("BOFU", "Ready to start a trial", "10-90 searches/term", "Product & pricing pages", "#0B4F2E", "#FFFFFF"),
    ]
    top_w, bot_w = 760, 280
    x_center = 480
    seg_h = 150
    y0 = 140
    out = ""
    n = len(stages)
    for i, (tag, desc, vol, page, fill, tc) in enumerate(stages):
        w_top = top_w - (top_w-bot_w) * i/n
        w_bot = top_w - (top_w-bot_w) * (i+1)/n
        y_top = y0 + i*seg_h
        y_bot = y0 + (i+1)*seg_h
        x1t, x2t = x_center - w_top/2, x_center + w_top/2
        x1b, x2b = x_center - w_bot/2, x_center + w_bot/2
        out += f'<polygon points="{x1t},{y_top} {x2t},{y_top} {x2b},{y_bot} {x1b},{y_bot}" fill="{fill}" stroke="#FFFFFF" stroke-width="3"/>'
        out += f'<text x="{x_center}" y="{(y_top+y_bot)/2 - 8}" text-anchor="middle" font-size="24" font-weight="800" fill="{tc}">{tag} - {desc}</text>'
        out += f'<text x="{x_center}" y="{(y_top+y_bot)/2 + 22}" text-anchor="middle" font-size="18" fill="{tc}" opacity="0.9">{vol}</text>'
        out += f'<line x1="{x2t+10}" y1="{(y_top+y_bot)/2}" x2="{x2t+50}" y2="{(y_top+y_bot)/2}" stroke="#9CA3AF" stroke-width="2"/>'
        out += f'<text x="{x2t+62}" y="{(y_top+y_bot)/2+7}" font-size="22" font-weight="700" fill="#1F2937">{page}</text>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="33" font-weight="800" fill="#0B4F2E">One keyword, one page, one funnel stage</text>
<text x="40" y="100" font-size="21" fill="#4B5563">How the twelve searches above map to page type and trial likelihood</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Illustrative framework built from the keyword list above, not measured conversion data</text></svg>'''
    return svg, W, H

with sync_playwright() as p:
    br = p.chromium.launch()
    svg, W, H = funnel_stage_diagram()
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
    pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
    pg.screenshot(path="saas-keyword-research-funnel-map.png")
    Image.open("saas-keyword-research-funnel-map.png").convert("RGB").save("saas-keyword-research-funnel-map.jpg", quality=92)
    br.close()
print("ok")
