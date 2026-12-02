src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def tag(d,a):
    return f'''<path d="M10 14 H52 L92 54 L54 92 L10 50 Z" fill="{d}"/><circle cx="28" cy="32" r="8" fill="{a}"/>'''
def coin(d,a):
    return f'''<circle cx="50" cy="50" r="42" fill="{d}"/><text x="50" y="68" text-anchor="middle" font-family="Arial" font-weight="900" font-size="56" fill="{a}">$</text>'''
def warn(d,a):
    return f'''<path d="M50 8 L94 88 H6 Z" fill="{d}"/><rect x="45" y="34" width="10" height="30" rx="4" fill="{a}"/><circle cx="50" cy="75" r="6" fill="{a}"/>'''
d=dict(bg1="#E0587F",bg2="#9C1B45",blob="rgba(255,255,255,.16)",icons=[tag("#4A0F22","#FFFFFF"),coin("#B4234F","#FFFFFF"),warn("#4A0F22","#FFFFFF")],conf=["#FFFFFF","#F3C4D2","#4A0F22"],seed=47)
name="buy-backlinks-for-lawyers-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
Image.open(name+".png").convert("RGB").save(name+".jpg",quality=90); print("ok")
