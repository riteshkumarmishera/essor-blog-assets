from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

W, H = 1536, 620

# Real buyer-facing keywords vs the "trap" keyword (informational/practitioner demand)
bars = [
    ("relationship coach", 14800, "#F97316", "Real client searches"),
    ("life coach near me", 9900, "#F97316", "Real client searches"),
    ("divorce coach", 8100, "#F97316", "Real client searches"),
    ("life coach certification", 12100, "#94A3B8", "Wrong audience"),
]

max_val = max(b[1] for b in bars)
chart_w = 760
left_pad = 440
bar_h = 68
gap = 36
top_pad = 150

rows = ""
y = top_pad
for label, val, color, tag in bars:
    bw = int((val / max_val) * chart_w)
    tag_color = "#C2410C" if tag == "Real client searches" else "#475569"
    rows += f'''
    <div class="row" style="top:{y}px">
      <div class="label">{label}</div>
      <div class="bar" style="width:{bw}px;background:{color}"></div>
      <div class="value" style="left:{left_pad + bw + 24}px">{val:,}/mo</div>
      <div class="tag" style="left:{left_pad + bw + 24}px;top:38px;color:{tag_color}">{tag}</div>
    </div>'''
    y += bar_h + gap

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;font-family:Arial,Helvetica,sans-serif}}
.c{{width:{W}px;height:{H}px;position:relative;background:#FFFFFF;box-sizing:border-box}}
.callout{{position:absolute;left:60px;top:24px;right:60px;height:96px;background:#F1F5F9;border-radius:16px;
  display:flex;align-items:center;padding:0 28px;box-sizing:border-box}}
.callout .num{{font-size:40px;font-weight:800;color:#475569;margin-right:20px}}
.callout .txt{{font-size:22px;color:#334155;font-weight:600;line-height:1.3}}
.row{{position:absolute;left:0;right:0;height:{bar_h}px}}
.label{{position:absolute;left:60px;top:50%;transform:translateY(-50%);width:{left_pad-100}px;text-align:right;
  font-size:25px;font-weight:700;color:#1E293B;line-height:1.2}}
.bar{{position:absolute;left:{left_pad}px;top:4px;height:{bar_h-8}px;border-radius:10px}}
.value{{position:absolute;top:2px;font-size:23px;font-weight:700;color:#1E293B}}
.tag{{position:absolute;font-size:17px;font-weight:600;font-style:italic}}
</style></head><body><div class="c">
<div class="callout"><div class="num">60,500/mo</div><div class="txt">"life coaching" is the biggest number in this niche, and almost none of it is a client</div></div>
{rows}</div></body></html>'''

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    open("/home/claude/essor-blog-assets/tools/life-coach-seo-keywords-trap-chart.html", "w").write(html)
    pg.set_content(html)
    pg.screenshot(path="/home/claude/essor-blog-assets/tools/life-coach-seo-keywords-trap-chart.png")
    br.close()

im = Image.open("/home/claude/essor-blog-assets/tools/life-coach-seo-keywords-trap-chart.png").convert("RGB")
im.save("/home/claude/essor-blog-assets/tools/life-coach-seo-keywords-trap-chart.jpg", quality=92)
print("ok", im.size)
