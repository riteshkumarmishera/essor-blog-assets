import sys
src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
def doc_pen(d,a):
    return f'''<path d="M14 6 L58 6 L74 22 L74 94 L14 94 Z" fill="{d}"/>
<rect x="24" y="30" width="38" height="6" rx="3" fill="#fff" opacity=".85"/><rect x="24" y="44" width="30" height="6" rx="3" fill="#fff" opacity=".85"/>
<path d="M24 76 Q32 66 38 76 T52 76" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
<g transform="rotate(35 78 52)"><rect x="72" y="18" width="13" height="56" rx="4" fill="{a}"/><polygon points="72,74 85,74 78.5,90" fill="{a}"/><rect x="72" y="26" width="13" height="6" fill="{d}" opacity=".5"/></g>'''
def house(d,a):
    return f'''<polygon points="50,8 94,46 84,46 84,92 16,92 16,46 6,46" fill="{d}"/>
<rect x="40" y="58" width="20" height="34" rx="3" fill="{a}"/><rect x="22" y="54" width="12" height="12" rx="2" fill="{a}"/><rect x="66" y="54" width="12" height="12" rx="2" fill="{a}"/>
<rect x="66" y="14" width="10" height="20" fill="{d}"/>'''
def tree(d,a):
    return f'''<rect x="44" y="56" width="12" height="38" rx="4" fill="{d}"/>
<circle cx="50" cy="32" r="24" fill="{a}"/><circle cx="28" cy="48" r="16" fill="{a}"/><circle cx="72" cy="48" r="16" fill="{a}"/>
<path d="M50 70 L36 58 M50 76 L64 62" stroke="{d}" stroke-width="6" stroke-linecap="round"/>'''
def passport(d,a):
    return f'''<rect x="18" y="6" width="64" height="88" rx="8" fill="{d}"/>
<circle cx="50" cy="42" r="18" fill="none" stroke="{a}" stroke-width="5"/><ellipse cx="50" cy="42" rx="8" ry="18" fill="none" stroke="{a}" stroke-width="4"/><line x1="32" y1="42" x2="68" y2="42" stroke="{a}" stroke-width="4"/>
<rect x="32" y="72" width="36" height="7" rx="3" fill="{a}"/>'''
def plane(d,a):
    return f'''<g transform="rotate(-35 50 50)"><rect x="44" y="6" width="12" height="88" rx="6" fill="{d}"/>
<polygon points="50,36 6,62 6,70 50,56 94,70 94,62" fill="{a}"/><polygon points="50,78 30,92 30,97 50,90 70,97 70,92" fill="{a}"/></g>'''
def globe(d,a):
    return f'''<circle cx="50" cy="50" r="40" fill="{d}"/>
<path d="M26 30 Q36 26 40 36 Q44 46 34 50 Q26 54 24 44 Z" fill="{a}"/><path d="M56 22 Q72 24 76 38 Q70 46 60 42 Q52 34 56 22 Z" fill="{a}"/><path d="M50 58 Q64 56 68 68 Q62 82 52 80 Q46 70 50 58 Z" fill="{a}"/>
<ellipse cx="50" cy="50" rx="40" ry="40" fill="none" stroke="#fff" stroke-width="3" opacity=".5"/>'''
def columns(d,a):
    return f'''<polygon points="50,6 94,30 6,30" fill="{d}"/><rect x="10" y="30" width="80" height="8" fill="{d}"/>
<rect x="16" y="40" width="10" height="40" fill="{a}"/><rect x="36" y="40" width="10" height="40" fill="{a}"/><rect x="54" y="40" width="10" height="40" fill="{a}"/><rect x="74" y="40" width="10" height="40" fill="{a}"/>
<rect x="8" y="82" width="84" height="10" rx="2" fill="{d}"/>'''
def star(d,a):
    return f'''<polygon points="50,6 62,36 94,38 69,58 78,90 50,72 22,90 31,58 6,38 38,36" fill="{a}" stroke="{d}" stroke-width="5" stroke-linejoin="round"/>'''
def pin(d,a):
    return f'''<path d="M50 96 C30 66 16 52 16 36 A34 34 0 0 1 84 36 C84 52 70 66 50 96 Z" fill="{d}"/><circle cx="50" cy="36" r="14" fill="{a}"/>'''
designs = {
 "seo-for-estate-planning-lawyers-featured": dict(bg1="#4F6BED", bg2="#2C44B8", blob="rgba(255,255,255,.14)", icons=[doc_pen("#16236B","#F5A524"), house("#16236B","#F5A524"), tree("#16236B","#3CB371")], conf=["#FFFFFF","#FFD27A","#16236B"], seed=41),
 "seo-for-immigration-lawyers-featured": dict(bg1="#20A4D8", bg2="#1176A8", blob="rgba(255,255,255,.15)", icons=[passport("#0B3D5C","#F5A524"), plane("#0B3D5C","#F5A524"), globe("#0B3D5C","#3CB371")], conf=["#FFFFFF","#FFD27A","#0B3D5C"], seed=42),
 "local-seo-for-law-firms-featured": dict(bg1="#8E5BE0", bg2="#6236B5", blob="rgba(255,255,255,.14)", icons=[columns("#2E1466","#F5A524"), star("#2E1466","#F5C324"), pin("#2E1466","#F5A524")], conf=["#FFFFFF","#FFD27A","#2E1466"], seed=43),
}
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    for name,d in designs.items():
        html=page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"]); pg.set_content(html); pg.screenshot(path=name+".png")
    br.close()
from PIL import Image
for name in designs:
    im=Image.open(name+".png").convert("RGB"); im.save(name+".jpg",quality=90)
    px=im.getdata(); print(name, round(sum(1 for r,g,b in px if r>240 and g>240 and b>240)/len(px),3))
refs=["/home/claude/essor-blog-assets/images/"+f for f in ["local-seo-for-dermatologists-featured-v3.jpg","chiropractor-seo-featured-v5.jpg","seo-for-bankruptcy-lawyers-featured.jpg"]]
files=[n+".jpg" for n in designs]+refs; tw,th=370,208
sheet=Image.new("RGB",(3*tw+40,2*th+30),"white")
for i,f in enumerate(files):
    sheet.paste(Image.open(f).convert("RGB").resize((tw,th),Image.LANCZOS),(10+(i%3)*(tw+10),10+(i//3)*(th+10)))
sheet.save("contact2.jpg",quality=90)
