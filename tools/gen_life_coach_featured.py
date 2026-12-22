import sys
sys.path.insert(0, '/home/claude/essor-blog-assets/tools')
src = open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from badge_life_coach_icons import compass, chat_bubble, growth_arrow
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

# coral / terracotta palette
DARK = "#7C2D12"
ACCENT = "#FDBA74"
LIGHT = "#FED7AA"

d = dict(
    bg1="#F97316", bg2="#C2410C", blob="rgba(255,255,255,.16)",
    icons=[compass(DARK, ACCENT), chat_bubble(DARK, ACCENT), growth_arrow(DARK, LIGHT)],
    conf=["#FFFFFF", "#FDBA74", "#FED7AA"], seed=84)

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    html = page(d["bg1"], d["bg2"], d["blob"], d["icons"], d["conf"], d["seed"])
    open("/home/claude/essor-blog-assets/tools/life-coach-seo-keywords-featured.html", "w").write(html)
    pg.set_content(html)
    pg.screenshot(path="/home/claude/essor-blog-assets/tools/life-coach-seo-keywords-featured.png")
    br.close()

im = Image.open("/home/claude/essor-blog-assets/tools/life-coach-seo-keywords-featured.png").convert("RGB")
arr = np.array(im)
near_white = np.all(arr > 240, axis=-1)
print("near-white ratio:", near_white.mean())
im.save("/home/claude/essor-blog-assets/tools/life-coach-seo-keywords-featured.jpg", quality=90)
print("ok")
