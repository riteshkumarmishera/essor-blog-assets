import sys
sys.path.insert(0, '/home/claude/essor-blog-assets/tools')
from badge_gen import page, magnifier, funnel, chat_bubble
from playwright.sync_api import sync_playwright

design = dict(
    bg1="#1CAE6F", bg2="#0E7A4D", blob="rgba(255,255,255,.14)",
    icons=[magnifier("#064A2E", "#064A2E"),
           funnel("#064A2E", "#F5C64D"),
           chat_bubble("#064A2E", "#F5C64D")],
    conf=["#FFFFFF", "#F5C64D", "#064A2E"], seed=62,
)

html = page(design["bg1"], design["bg2"], design["blob"], design["icons"], design["conf"], design["seed"])
open("saas-keyword-research-featured.html", "w").write(html)

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": 1536, "height": 864})
    pg.set_content(html)
    pg.screenshot(path="saas-keyword-research-featured.png")
    br.close()
print("ok")
