src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def star(d,a):
    return f'''<path d="M50 6 L62 36 L94 38 L69 58 L78 90 L50 72 L22 90 L31 58 L6 38 L38 36 Z" fill="{a}" stroke="{d}" stroke-width="6" stroke-linejoin="round"/>'''
def quote(d,a):
    return f'''<path d="M8 14 H92 V68 H46 L26 90 V68 H8 Z" fill="{d}"/><rect x="24" y="30" width="52" height="8" rx="4" fill="{a}"/><rect x="24" y="46" width="34" height="8" rx="4" fill="{a}"/>'''
def box(d,a):
    return f'''<path d="M50 8 L92 28 V72 L50 92 L8 72 V28 Z" fill="{d}"/><path d="M8 28 L50 48 L92 28 M50 48 V92" stroke="{a}" stroke-width="7" fill="none" stroke-linejoin="round"/>'''
d=dict(bg1="#38BDF8",bg2="#0C4A6E",blob="rgba(255,255,255,.16)",icons=[star("#0C4A6E","#FBBF24"),quote("#0C4A6E","#BAE6FD"),box("#0C4A6E","#FBBF24")],conf=["#FFFFFF","#BAE6FD","#082F49"],seed=54)
name="seo-ecommerce-backlink-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
import numpy as np
im=Image.open(name+".png").convert("RGB"); im.save(name+".jpg",quality=90); print("white",((np.array(im)>240).all(axis=2)).mean())
