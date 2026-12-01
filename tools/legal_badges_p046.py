src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def chain(d,a):
    return f'''<g transform="rotate(-40 50 50)"><rect x="4" y="34" width="50" height="32" rx="16" fill="none" stroke="{d}" stroke-width="10"/><rect x="46" y="34" width="50" height="32" rx="16" fill="none" stroke="{a}" stroke-width="10"/></g>'''
def nodes(d,a):
    return f'''<line x1="50" y1="20" x2="18" y2="76" stroke="{d}" stroke-width="7"/><line x1="50" y1="20" x2="82" y2="76" stroke="{d}" stroke-width="7"/><line x1="18" y1="76" x2="82" y2="76" stroke="{d}" stroke-width="7"/>
<circle cx="50" cy="20" r="14" fill="{a}"/><circle cx="18" cy="76" r="14" fill="{d}"/><circle cx="82" cy="76" r="14" fill="{a}"/>'''
def shield(d,a):
    return f'''<path d="M50 6 L88 20 V50 Q88 78 50 94 Q12 78 12 50 V20 Z" fill="{d}"/><path d="M30 50 L45 65 L72 34" fill="none" stroke="{a}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'''
d=dict(bg1="#7A7EF0",bg2="#3B3FA8",blob="rgba(255,255,255,.16)",icons=[chain("#1B1D5E","#6C70E0"),nodes("#1B1D5E","#6C70E0"),shield("#1B1D5E","#FFFFFF")],conf=["#FFFFFF","#D9DAF7","#1B1D5E"],seed=46)
name="link-building-for-lawyers-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
Image.open(name+".png").convert("RGB").save(name+".jpg",quality=90); print("ok")
