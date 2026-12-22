import sys
sys.path.insert(0, '.')
src = open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
exec(open('/home/claude/essor-blog-assets/tools/badge_finance_icons.py').read())
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

name = "seo-for-financial-advisors-featured"
dark = "#0F172A"
gold = "#FBBF24"
mid = "#3B82F6"

icons = [
    briefcase(dark, gold),
    document_chart(dark, mid),
    coin_stack(dark, gold),
]
conf = ["#FFFFFF", "#FBBF24", "#93C5FD"]

html = page("#1E3A8A", "#1D4ED8", "rgba(255,255,255,.15)", icons, conf, seed=85)
open(name + ".html", "w").write(html)
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    pg.set_content(html)
    pg.screenshot(path=name + ".png")
    br.close()

im = Image.open(name + ".png").convert("RGB")
im.save(name + ".jpg", quality=92)
w = (np.array(im) > 240).all(axis=2).mean()
print(name, "white_ratio=", round(w, 3))
assert w >= 0.12, f"white ratio too low: {w}"
im.save(name + ".webp", "WEBP", quality=90)
print("done")
