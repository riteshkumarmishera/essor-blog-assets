from playwright.sync_api import sync_playwright
from PIL import Image

W, H = 1536, 620

# Real customer-facing search demand (Ubersuggest, US, Dec 2026) - no agency-shopping terms
bars = [
    ("financial advisor near me", 49500, "#1D4ED8"),
    ("fee only financial advisor", 8100, "#1D4ED8"),
    ("how much does a financial advisor cost", 6600, "#1D4ED8"),
    ("wealth management near me", 5400, "#1D4ED8"),
    ("fiduciary financial advisor near me", 3600, "#1D4ED8"),
]

max_val = max(b[1] for b in bars)
chart_w = 700
left_pad = 520
bar_h = 68
gap = 36
top_pad = 60

rows = ""
y = top_pad
for label, val, color in bars:
    bw = max(int((val / max_val) * chart_w), 18)
    rows += f'''
    <div class="row" style="top:{y}px">
      <div class="label">{label}</div>
      <div class="bar" style="width:{bw}px;background:{color}"></div>
      <div class="value" style="left:{left_pad + bw + 24}px">{val:,}/mo</div>
    </div>'''
    y += bar_h + gap

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;font-family:Arial,Helvetica,sans-serif}}
.c{{width:{W}px;height:{H}px;position:relative;background:#FFFFFF;box-sizing:border-box}}
.row{{position:absolute;left:0;right:0;height:{bar_h}px}}
.label{{position:absolute;left:60px;top:50%;transform:translateY(-50%);width:{left_pad-100}px;text-align:right;
  font-size:24px;font-weight:700;color:#0F172A;line-height:1.2}}
.bar{{position:absolute;left:{left_pad}px;top:4px;height:{bar_h-8}px;border-radius:10px}}
.value{{position:absolute;top:14px;font-size:23px;font-weight:700;color:#0F172A}}
</style></head><body><div class="c">
{rows}</div></body></html>'''

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    open("/home/claude/essor-blog-assets/tools/financial-advisors-demand-chart.html", "w").write(html)
    pg.set_content(html)
    pg.screenshot(path="/home/claude/essor-blog-assets/tools/financial-advisors-demand-chart.png")
    br.close()

im = Image.open("/home/claude/essor-blog-assets/tools/financial-advisors-demand-chart.png").convert("RGB")
im.save("/home/claude/essor-blog-assets/tools/financial-advisors-demand-chart.jpg", quality=92)
print("ok", im.size)
