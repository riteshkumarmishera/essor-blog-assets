import sys
src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def phone(d,a):
    return f'''<path d="M22 14 Q14 14 14 24 Q16 62 44 84 Q56 92 66 88 Q74 84 72 76 L66 64 Q62 58 54 62 Q48 64 40 56 Q34 48 38 42 Q42 36 36 28 L30 16 Q28 14 22 14 Z" fill="{d}"/>
<path d="M62 22 Q78 26 82 42 M62 8 Q90 14 96 42" fill="none" stroke="{a}" stroke-width="5" stroke-linecap="round"/>'''
def calendar(d,a):
    return f'''<rect x="10" y="16" width="80" height="76" rx="9" fill="{d}"/><rect x="10" y="16" width="80" height="22" rx="9" fill="{a}"/>
<rect x="26" y="6" width="9" height="20" rx="4" fill="{d}"/><rect x="65" y="6" width="9" height="20" rx="4" fill="{d}"/>
<path d="M30 64 L44 77 L72 50" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'''
def pin(d,a):
    return f'''<path d="M50 96 C30 66 16 52 16 36 A34 34 0 0 1 84 36 C84 52 70 66 50 96 Z" fill="{d}"/><circle cx="50" cy="36" r="14" fill="{a}"/>'''
d=dict(bg1="#1FB3A3",bg2="#0B7C74",blob="rgba(255,255,255,.14)",icons=[phone("#063F3B","#F5A524"),calendar("#063F3B","#F5A524"),pin("#063F3B","#F5A524")],conf=["#FFFFFF","#FFD27A","#063F3B"],seed=44)
name="local-seo-for-lawyers-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
Image.open(name+".png").convert("RGB").save(name+".jpg",quality=90); print("ok")
