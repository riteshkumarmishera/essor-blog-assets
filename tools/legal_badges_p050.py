src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def phone(d,a):
    return f'''<rect x="26" y="6" width="48" height="88" rx="10" fill="{d}"/><rect x="33" y="16" width="34" height="56" rx="3" fill="{a}"/><circle cx="50" cy="83" r="4" fill="{a}"/>'''
def car(d,a):
    return f'''<path d="M10 62 L18 40 Q22 30 34 30 H66 Q78 30 82 40 L90 62 V76 H10 Z" fill="{d}"/><rect x="26" y="38" width="48" height="14" rx="3" fill="{a}"/><circle cx="28" cy="78" r="10" fill="{a}" stroke="{d}" stroke-width="5"/><circle cx="72" cy="78" r="10" fill="{a}" stroke="{d}" stroke-width="5"/>'''
def scale(d,a):
    return f'''<rect x="46" y="14" width="8" height="72" rx="3" fill="{d}"/><rect x="26" y="84" width="48" height="8" rx="4" fill="{d}"/><rect x="12" y="26" width="76" height="7" rx="3" fill="{d}"/><path d="M12 33 L2 58 H28 Z" fill="{a}"/><path d="M88 33 L72 58 H98 Z" fill="{a}"/>'''
d=dict(bg1="#8B5CF6",bg2="#4C1D95",blob="rgba(255,255,255,.16)",icons=[phone("#3B0764","#DDD6FE"),car("#5B21B6","#EDE9FE"),scale("#3B0764","#8B5CF6")],conf=["#FFFFFF","#DDD6FE","#3B0764"],seed=50)
name="personal-injury-lawyer-seo-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
Image.open(name+".png").convert("RGB").save(name+".jpg",quality=90); print("ok")
