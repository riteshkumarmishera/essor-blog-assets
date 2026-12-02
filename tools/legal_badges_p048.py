src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def mag(d,a):
    return f'''<circle cx="42" cy="42" r="28" fill="none" stroke="{d}" stroke-width="12"/><line x1="64" y1="64" x2="90" y2="90" stroke="{d}" stroke-width="14" stroke-linecap="round"/><circle cx="42" cy="42" r="10" fill="{a}"/>'''
def doc(d,a):
    return f'''<rect x="18" y="8" width="64" height="84" rx="8" fill="{d}"/><rect x="30" y="26" width="40" height="7" rx="3" fill="{a}"/><rect x="30" y="44" width="40" height="7" rx="3" fill="{a}"/><rect x="30" y="62" width="24" height="7" rx="3" fill="{a}"/>'''
def key(d,a):
    return f'''<circle cx="32" cy="50" r="22" fill="{d}"/><circle cx="32" cy="50" r="8" fill="{a}"/><rect x="50" y="44" width="42" height="12" rx="4" fill="{d}"/><rect x="74" y="56" width="8" height="14" fill="{d}"/>'''
d=dict(bg1="#34D399",bg2="#0B6B4D",blob="rgba(255,255,255,.16)",icons=[mag("#064E3B","#A7F3D0"),doc("#047857","#D1FAE5"),key("#064E3B","#A7F3D0")],conf=["#FFFFFF","#A7F3D0","#064E3B"],seed=48)
name="seo-agency-for-lawyers-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
Image.open(name+".png").convert("RGB").save(name+".jpg",quality=90); print("ok")
