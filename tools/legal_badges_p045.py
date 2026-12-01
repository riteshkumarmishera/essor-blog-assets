import sys
src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def magnifier(d,a):
    return f'''<circle cx="42" cy="42" r="28" fill="none" stroke="{d}" stroke-width="12"/><circle cx="42" cy="42" r="14" fill="{a}"/>
<rect x="62" y="64" width="14" height="36" rx="7" transform="rotate(-45 62 64)" fill="{d}"/>'''
def bubble(d,a):
    return f'''<path d="M12 12 H88 Q94 12 94 18 V62 Q94 68 88 68 H52 L30 92 V68 H12 Q6 68 6 62 V18 Q6 12 12 12 Z" fill="{d}"/>
<text x="50" y="56" text-anchor="middle" font-family="Arial" font-weight="900" font-size="46" fill="{a}">?</text>'''
def scales(d,a):
    return f'''<rect x="46" y="10" width="8" height="74" rx="3" fill="{d}"/><rect x="24" y="84" width="52" height="9" rx="4" fill="{d}"/>
<rect x="10" y="24" width="80" height="7" rx="3" fill="{d}"/>
<path d="M10 31 L0 58 H20 Z" fill="{a}"/><path d="M90 31 L80 58 H100 Z" fill="{a}"/>
<path d="M0 58 Q10 70 20 58 Z" fill="{d}"/><path d="M80 58 Q90 70 100 58 Z" fill="{d}"/>'''
d=dict(bg1="#F5A04A",bg2="#D9650B",blob="rgba(255,255,255,.16)",icons=[magnifier("#4A2400","#FFFFFF"),bubble("#4A2400","#FFD27A"),scales("#4A2400","#FFFFFF")],conf=["#FFFFFF","#FFE1B8","#4A2400"],seed=45)
name="keyword-research-for-lawyers-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
Image.open(name+".png").convert("RGB").save(name+".jpg",quality=90); print("ok")
