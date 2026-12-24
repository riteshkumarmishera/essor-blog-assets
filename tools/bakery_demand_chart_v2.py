from playwright.sync_api import sync_playwright
from PIL import Image
import os

W, H = 1536, 864
OUT = "./out_bakery_featured/"
os.makedirs(OUT, exist_ok=True)

# Customer-facing long-tail data only (KW-VOL-001: never the agency keyword "seo for bakery")
data = [
    ("best wedding cake\nbakery near me", 170),
    ("custom cake shop\nnear me", 1000),
    ("custom cake orders\nonline", 1000),
    ("custom cake orders", 3600),
    ("wedding cake bakery\nnear me", 14800),
]

bar_color = "#8A1F4F"
track_color = "#F3D9E5"
text_dark = "#3A0E24"
text_gray = "#8A7A80"

max_v = max(v for _, v in data)
chart_h = 480
bar_w = 150
gap = 70
start_x = 140

bars_html = ""
for i, (label, val) in enumerate(data):
    h = int((val / max_v) * chart_h)
    x = start_x + i * (bar_w + gap)
    y = 620 - h
    label_lines = label.split("\n")
    label_html = "".join(f'<div class="lbl">{line}</div>' for line in label_lines)
    bars_html += f'''
    <div class="track" style="left:{x}px;top:{620-chart_h}px;width:{bar_w}px;height:{chart_h}px;"></div>
    <div class="bar" style="left:{x}px;top:{y}px;width:{bar_w}px;height:{h}px;"></div>
    <div class="val" style="left:{x}px;top:{y-40}px;width:{bar_w}px;">{val:,}/mo</div>
    <div class="label" style="left:{x-15}px;top:640px;width:{bar_w+30}px;">{label_html}</div>
    '''

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;font-family:Arial,Helvetica,sans-serif;background:#fff}}
.c{{width:{W}px;height:{H}px;position:relative}}
.title{{position:absolute;left:60px;top:40px;font-size:34px;font-weight:bold;color:{text_dark}}}
.subtitle{{position:absolute;left:60px;top:86px;font-size:19px;color:{text_gray}}}
.track{{position:absolute;background:{track_color};border-radius:10px}}
.bar{{position:absolute;background:{bar_color};border-radius:10px}}
.val{{position:absolute;text-align:center;font-size:21px;font-weight:bold;color:{text_dark}}}
.label{{position:absolute;text-align:center;font-size:17px;font-weight:bold;color:{text_dark};line-height:1.35}}
.lbl{{white-space:nowrap}}
</style></head><body><div class="c">
<div class="title">What bakery customers search before they order</div>
<div class="subtitle">U.S. monthly search volume, Ubersuggest, December 2026</div>
{bars_html}
</div></body></html>'''

OUT_HTML = OUT + "bakery-seo-demand-chart-v2.html"
open(OUT_HTML, "w").write(html)

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    pg.goto("file://" + os.path.abspath(OUT_HTML))
    pg.screenshot(path=OUT + "bakery-seo-demand-chart-v2.png")
    br.close()

im = Image.open(OUT + "bakery-seo-demand-chart-v2.png").convert("RGB")
im.save(OUT + "bakery-seo-demand-chart-v2.webp", quality=90)
print("ok")
