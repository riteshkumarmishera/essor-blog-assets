src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np

def star(d,a):
    return f'''<polygon points="50,6 61,36 93,36 67,55 77,87 50,68 23,87 33,55 7,36 39,36"
fill="{a}" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>'''

def phone(d,a):
    return f'''<rect x="28" y="6" width="44" height="88" rx="10" fill="{d}"/>
<rect x="34" y="16" width="32" height="58" rx="3" fill="{a}"/>
<circle cx="50" cy="86" r="5" fill="{a}"/>
<circle cx="50" cy="40" r="10" fill="{d}"/>
<path d="M44 40 L48 44 L57 35" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'''

def box(d,a):
    return f'''<polygon points="10,30 50,12 90,30 50,48" fill="{a}"/>
<polygon points="10,30 50,48 50,90 10,72" fill="{d}"/>
<polygon points="90,30 50,48 50,90 90,72" fill="{d}" opacity=".82"/>
<rect x="46" y="12" width="8" height="78" fill="{a}" opacity=".9"/>'''

d = dict(
    bg1="#22C55E", bg2="#15803D", blob="rgba(255,255,255,.15)",
    icons=[star("#064E25","#FDE68A"), phone("#064E25","#DCFCE7"), box("#064E25","#FDE68A")],
    conf=["#FFFFFF","#BBF7D0","#064E25"], seed=61)
name = "b2c-seo-featured"
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": W, "height": H})
    html = page(d["bg1"], d["bg2"], d["blob"], d["icons"], d["conf"], d["seed"])
    open(name+".html","w").write(html)
    pg.set_content(html)
    pg.screenshot(path=name+".png")
    br.close()

im = Image.open(name+".png").convert("RGB")
im.save(name+".jpg", quality=90)
arr = np.array(im)
near_white = np.all(arr > 240, axis=-1).mean()
print("near-white pixel share:", round(near_white, 4))
print("ok")
