src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def chain(d,a):
    return f'''<rect x="6" y="30" width="52" height="40" rx="20" fill="none" stroke="{d}" stroke-width="12"/><rect x="42" y="30" width="52" height="40" rx="20" fill="none" stroke="{a}" stroke-width="12"/>'''
def mail(d,a):
    return f'''<rect x="8" y="22" width="84" height="58" rx="10" fill="{d}"/><path d="M12 28 L50 58 L88 28" stroke="{a}" stroke-width="9" fill="none" stroke-linejoin="round"/>'''
def gift(d,a):
    return f'''<rect x="12" y="42" width="76" height="46" rx="6" fill="{d}"/><rect x="8" y="30" width="84" height="18" rx="5" fill="{d}"/><rect x="44" y="30" width="12" height="58" fill="{a}"/><path d="M50 30 C30 4 10 20 30 30 Z M50 30 C70 4 90 20 70 30 Z" fill="{a}"/>'''
d=dict(bg1="#E879F9",bg2="#701A75",blob="rgba(255,255,255,.16)",icons=[chain("#4A044E","#F5D0FE"),mail("#4A044E","#F5D0FE"),gift("#4A044E","#F0ABFC")],conf=["#FFFFFF","#F5D0FE","#4A044E"],seed=53)
name="ecommerce-link-building-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
im=Image.open(name+".png").convert("RGB"); im.save(name+".jpg",quality=90)
import numpy as np; a=np.array(im); print("white share",((a>240).all(axis=2)).mean())
