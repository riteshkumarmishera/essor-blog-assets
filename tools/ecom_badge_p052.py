src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def tag(d,a):
    return f'''<path d="M8 8 H50 L92 50 L50 92 L8 50 Z" fill="{d}"/><circle cx="26" cy="26" r="8" fill="{a}"/>'''
def lens(d,a):
    return f'''<circle cx="42" cy="42" r="28" fill="{a}" stroke="{d}" stroke-width="9"/><path d="M63 63 L90 90" stroke="{d}" stroke-width="12" stroke-linecap="round"/>'''
def bag(d,a):
    return f'''<path d="M10 40 H90 L80 88 H20 Z" fill="{d}"/><path d="M26 40 L44 12 M74 40 L56 12" stroke="{d}" stroke-width="8" stroke-linecap="round"/><rect x="32" y="52" width="8" height="26" rx="3" fill="{a}"/><rect x="46" y="52" width="8" height="26" rx="3" fill="{a}"/><rect x="60" y="52" width="8" height="26" rx="3" fill="{a}"/>'''
d=dict(bg1="#FB7185",bg2="#9F1239",blob="rgba(255,255,255,.16)",icons=[tag("#4C0519","#FFE4E6"),lens("#9F1239","#FFF1F2"),bag("#4C0519","#FDA4AF")],conf=["#FFFFFF","#FECDD3","#4C0519"],seed=52)
name="ecommerce-keyword-research-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
Image.open(name+".png").convert("RGB").save(name+".jpg",quality=90); print("ok")
