src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def chain(d,a):
    return f'''<rect x="6" y="34" width="52" height="32" rx="16" fill="none" stroke="{d}" stroke-width="10"/><rect x="42" y="34" width="52" height="32" rx="16" fill="none" stroke="{d}" stroke-width="10"/><rect x="38" y="44" width="24" height="12" rx="4" fill="{a}"/>'''
def lens(d,a):
    return f'''<circle cx="42" cy="42" r="28" fill="none" stroke="{d}" stroke-width="12"/><line x1="64" y1="64" x2="90" y2="90" stroke="{d}" stroke-width="14" stroke-linecap="round"/><path d="M30 42 L39 52 L56 32" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'''
def ledger(d,a):
    return f'''<rect x="12" y="10" width="76" height="80" rx="8" fill="{d}"/><rect x="24" y="26" width="52" height="8" rx="3" fill="{a}"/><rect x="24" y="46" width="52" height="8" rx="3" fill="{a}"/><rect x="24" y="66" width="30" height="8" rx="3" fill="{a}"/>'''
d=dict(bg1="#FBBF24",bg2="#B45309",blob="rgba(255,255,255,.18)",icons=[chain("#78350F","#FDE68A"),lens("#78350F","#B45309"),ledger("#92400E","#FEF3C7")],conf=["#FFFFFF","#FDE68A","#78350F"],seed=49)
name="link-building-services-for-lawyers-featured"
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    pg.set_content(page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])); pg.screenshot(path=name+".png"); br.close()
from PIL import Image
Image.open(name+".png").convert("RGB").save(name+".jpg",quality=90); print("ok")
