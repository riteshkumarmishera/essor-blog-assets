import sys, importlib.util, random
sys.argv=['x']
src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright

def gavel(d,a):
    return f'''<g transform="rotate(-35 50 50)">
<rect x="22" y="14" width="46" height="24" rx="6" fill="{d}"/>
<rect x="16" y="18" width="10" height="16" rx="3" fill="{a}"/>
<rect x="64" y="18" width="10" height="16" rx="3" fill="{a}"/>
<rect x="40" y="36" width="10" height="46" rx="5" fill="{d}"/></g>
<rect x="46" y="80" width="44" height="12" rx="5" fill="{a}"/>'''

def piggy(d,a):
    return f'''<ellipse cx="48" cy="56" rx="34" ry="26" fill="{a}"/>
<circle cx="80" cy="54" r="10" fill="{a}"/>
<circle cx="83" cy="53" r="2.6" fill="{d}"/><circle cx="78" cy="53" r="2.6" fill="{d}"/>
<polygon points="56,30 66,18 70,36" fill="{a}"/>
<rect x="24" y="74" width="10" height="16" rx="4" fill="{a}"/>
<rect x="56" y="74" width="10" height="16" rx="4" fill="{a}"/>
<circle cx="62" cy="48" r="3.4" fill="{d}"/>
<rect x="38" y="31" width="20" height="6" rx="3" fill="{d}"/>
<circle cx="48" cy="12" r="10" fill="{d}"/><rect x="45" y="6" width="6" height="12" rx="2" fill="#FFFFFF" opacity=".8"/>'''

def doc_seal(d,a):
    return f'''<path d="M18 8 L62 8 L80 26 L80 92 L18 92 Z" fill="{d}"/>
<path d="M62 8 L62 26 L80 26 Z" fill="#FFFFFF" opacity=".35"/>
<rect x="28" y="34" width="40" height="6" rx="3" fill="#FFFFFF" opacity=".85"/>
<rect x="28" y="46" width="32" height="6" rx="3" fill="#FFFFFF" opacity=".85"/>
<circle cx="62" cy="72" r="16" fill="{a}"/>
<polygon points="54,84 50,98 58,94 62,100 64,86" fill="{a}"/>
<polygon points="70,84 74,98 66,94 62,100 60,86" fill="{a}"/>
<circle cx="62" cy="72" r="8" fill="{d}" opacity=".45"/>'''

def scales(d,a):
    return f'''<rect x="46" y="14" width="8" height="70" rx="4" fill="{d}"/>
<rect x="28" y="82" width="44" height="10" rx="5" fill="{d}"/>
<rect x="12" y="20" width="76" height="8" rx="4" fill="{d}"/>
<circle cx="50" cy="12" r="7" fill="{a}"/>
<line x1="20" y1="26" x2="10" y2="56" stroke="{d}" stroke-width="5"/><line x1="20" y1="26" x2="30" y2="56" stroke="{d}" stroke-width="5"/>
<line x1="80" y1="26" x2="70" y2="56" stroke="{d}" stroke-width="5"/><line x1="80" y1="26" x2="90" y2="56" stroke="{d}" stroke-width="5"/>
<path d="M2 56 Q20 78 38 56 Z" fill="{a}"/>
<path d="M62 56 Q80 78 98 56 Z" fill="{a}"/>'''

def handcuffs(d,a):
    return f'''<circle cx="22" cy="60" r="17" fill="none" stroke="{d}" stroke-width="9"/>
<circle cx="78" cy="60" r="17" fill="none" stroke="{d}" stroke-width="9"/>
<rect x="8" y="30" width="22" height="16" rx="4" fill="{a}" transform="rotate(-20 19 38)"/>
<rect x="70" y="30" width="22" height="16" rx="4" fill="{a}" transform="rotate(20 81 38)"/>
<ellipse cx="42" cy="44" rx="7" ry="5" fill="none" stroke="{d}" stroke-width="4.5"/>
<ellipse cx="50" cy="44" rx="7" ry="5" fill="none" stroke="{d}" stroke-width="4.5"/>
<ellipse cx="58" cy="44" rx="7" ry="5" fill="none" stroke="{d}" stroke-width="4.5"/>
<line x1="30" y1="44" x2="35" y2="44" stroke="{d}" stroke-width="4.5"/><line x1="65" y1="44" x2="70" y2="44" stroke="{d}" stroke-width="4.5"/>'''

def clock(d,a):
    return f'''<circle cx="50" cy="52" r="40" fill="{d}"/>
<circle cx="50" cy="52" r="31" fill="#FFFFFF" opacity=".92"/>
<rect x="46" y="28" width="8" height="28" rx="4" fill="{d}"/>
<rect x="47" y="48" width="8" height="22" rx="4" fill="{a}" transform="rotate(-60 51 52)"/>
<circle cx="50" cy="52" r="5" fill="{a}"/>
<rect x="18" y="6" width="18" height="12" rx="5" fill="{a}" transform="rotate(-30 27 12)"/>
<rect x="64" y="6" width="18" height="12" rx="5" fill="{a}" transform="rotate(30 73 12)"/>'''

def rings(d,a):
    return f'''<circle cx="34" cy="58" r="22" fill="none" stroke="{a}" stroke-width="10"/>
<circle cx="68" cy="44" r="22" fill="none" stroke="{d}" stroke-width="10"/>
<polygon points="64,14 72,6 80,14 72,24" fill="{a}"/>
<path d="M44 88 L54 76 L48 72 L58 60" fill="none" stroke="#E2475A" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'''

def house_split(d,a):
    return f'''<polygon points="50,8 92,44 84,44 84,90 16,90 16,44 8,44" fill="{d}"/>
<rect x="46" y="4" width="8" height="92" fill="#FFFFFF"/>
<rect x="24" y="52" width="16" height="16" rx="3" fill="{a}"/>
<rect x="62" y="62" width="16" height="28" rx="3" fill="{a}"/>'''

def family(d,a):
    return f'''<circle cx="30" cy="22" r="13" fill="{d}"/>
<path d="M12 92 L12 54 Q12 40 30 40 Q48 40 48 54 L48 92 Z" fill="{d}"/>
<circle cx="72" cy="42" r="11" fill="{a}"/>
<path d="M56 92 L56 70 Q56 58 72 58 Q88 58 88 70 L88 92 Z" fill="{a}"/>
<path d="M44 66 Q52 60 60 66" fill="none" stroke="{d}" stroke-width="6" stroke-linecap="round"/>'''

designs = {
 "seo-for-bankruptcy-lawyers-featured": dict(bg1="#24B27E", bg2="#0F8558", blob="rgba(255,255,255,.14)",
    icons=[gavel("#0B4A33","#F5A524"), piggy("#0B4A33","#F59AB0"), doc_seal("#0B4A33","#F5A524")],
    conf=["#FFFFFF","#FFD27A","#0B4A33"], seed=61),
 "seo-for-criminal-defense-lawyers-featured": dict(bg1="#E5484D", bg2="#B5262C", blob="rgba(255,255,255,.13)",
    icons=[scales("#5E1014","#F5A524"), shield_check("#5E1014","#F5A524"), clock("#5E1014","#F5A524")],
    conf=["#FFFFFF","#FFD27A","#5E1014"], seed=73),
 "divorce-lawyer-seo-featured": dict(bg1="#F2A93B", bg2="#D7821A", blob="rgba(255,255,255,.16)",
    icons=[rings("#6B3B0A","#F2A93B"), house_split("#6B3B0A","#F2A93B"), family("#6B3B0A","#2F80ED")],
    conf=["#FFFFFF","#FFF1C7","#6B3B0A"], seed=89),
}
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    for name,d in designs.items():
        html=page(d["bg1"],d["bg2"],d["blob"],d["icons"],d["conf"],d["seed"])
        open(name+".html","w").write(html); pg.set_content(html); pg.screenshot(path=name+".png")
    br.close()
from PIL import Image
for name in designs:
    im=Image.open(name+".png").convert("RGB"); im.save(name+".jpg",quality=90)
    px=im.getdata(); w=sum(1 for r,g,b in px if r>240 and g>240 and b>240)/len(px)
    print(name, "white share", round(w,3))
# contact sheet with references
refs=["/home/claude/essor-blog-assets/images/"+f for f in ["local-seo-for-dermatologists-featured-v3.jpg","chiropractor-seo-featured-v5.jpg","seo-for-remodelers-featured-v4.jpg"]]
files=[n+".jpg" for n in designs]+refs
tw,th=370,208
sheet=Image.new("RGB",(3*tw+40,2*th+30),"white")
for i,f in enumerate(files):
    try: im=Image.open(f).convert("RGB").resize((tw,th),Image.LANCZOS)
    except Exception as e: print(f,e); continue
    sheet.paste(im,(10+(i%3)*(tw+10),10+(i//3)*(th+10)))
sheet.save("contact.jpg",quality=90)
