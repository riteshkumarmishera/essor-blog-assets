src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def tag(d,a):
    return f'''<path d="M10 14 H58 L92 50 L58 86 H10 Z" fill="{d}"/><circle cx="30" cy="50" r="8" fill="{a}"/><rect x="42" y="44" width="28" height="8" rx="4" fill="{a}"/>'''
def lens(d,a):
    return f'''<circle cx="42" cy="42" r="28" fill="none" stroke="{d}" stroke-width="12"/><path d="M63 63 L90 90" stroke="{d}" stroke-width="14" stroke-linecap="round"/><circle cx="42" cy="42" r="12" fill="{a}"/>'''
def redirect(d,a):
    return f'''<path d="M8 50 H62" stroke="{d}" stroke-width="14" stroke-linecap="round"/><path d="M52 24 L92 50 L52 76 Z" fill="{a}" stroke="{d}" stroke-width="6" stroke-linejoin="round"/>'''
d=dict(bg1="#A3E635",bg2="#365314",blob="rgba(255,255,255,.16)",icons=[tag("#1A2E05","#ECFCCB"),lens("#1A2E05","#FDE68A"),redirect("#1A2E05","#ECFCCB")],conf=["#FFFFFF","#ECFCCB","#1A2E05"],seed=55)
name="shopify-store-name-change-seo-impact-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
import numpy as np
im=Image.open(name+".png").convert("RGB"); im.save(name+".jpg",quality=90); print("white",((np.array(im)>240).all(axis=2)).mean())
