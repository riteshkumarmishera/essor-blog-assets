src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def cart(d,a):
    return f'''<path d="M4 16 H20 L30 62 H80 L90 28 H26" fill="none" stroke="{d}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><rect x="34" y="34" width="46" height="22" rx="3" fill="{a}"/><circle cx="38" cy="78" r="8" fill="{d}"/><circle cx="74" cy="78" r="8" fill="{d}"/>'''
def lens(d,a):
    return f'''<circle cx="42" cy="42" r="28" fill="{a}" stroke="{d}" stroke-width="9"/><path d="M63 63 L90 90" stroke="{d}" stroke-width="12" stroke-linecap="round"/>'''
def bars(d,a):
    return f'''<rect x="10" y="52" width="20" height="38" rx="4" fill="{d}"/><rect x="40" y="30" width="20" height="60" rx="4" fill="{a}"/><rect x="70" y="10" width="20" height="80" rx="4" fill="{d}"/>'''
d=dict(bg1="#3B82F6",bg2="#1E3A8A",blob="rgba(255,255,255,.16)",icons=[cart("#172554","#DBEAFE"),lens("#1E3A8A","#EFF6FF"),bars("#172554","#3B82F6")],conf=["#FFFFFF","#BFDBFE","#172554"],seed=51)
name="ecommerce-seo-audit-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
Image.open(name+".png").convert("RGB").save(name+".jpg",quality=90); print("ok")
