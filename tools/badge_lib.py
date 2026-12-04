src=open('/home/claude/essor-blog-assets/tools/badge_gen.py').read().split('designs = {')[0]
exec(src)
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
def tooth(d,a): return f'<path d="M26 10 C14 10 8 22 12 40 C15 54 16 90 26 90 C34 90 33 66 50 66 C67 66 66 90 74 90 C84 90 85 54 88 40 C92 22 86 10 74 10 C64 10 58 18 50 18 C42 18 36 10 26 10 Z" fill="{d}"/><path d="M30 28 Q38 24 44 30" stroke="{a}" stroke-width="6" fill="none" stroke-linecap="round"/>'
def link(d,a): return f'<path d="M40 60 L60 40" stroke="{d}" stroke-width="12" stroke-linecap="round"/><rect x="6" y="48" width="44" height="28" rx="14" fill="none" stroke="{d}" stroke-width="11" transform="rotate(-35 28 62)"/><rect x="50" y="24" width="44" height="28" rx="14" fill="none" stroke="{a}" stroke-width="11" transform="rotate(-35 72 38)"/>'
def pin(d,a): return f'<path d="M50 94 C20 60 14 46 14 36 C14 18 30 6 50 6 C70 6 86 18 86 36 C86 46 80 60 50 94 Z" fill="{d}"/><circle cx="50" cy="36" r="13" fill="{a}"/>'
def star(d,a): return f'<path d="M50 6 L62 36 L94 38 L69 58 L78 90 L50 72 L22 90 L31 58 L6 38 L38 36 Z" fill="{a}" stroke="{d}" stroke-width="6" stroke-linejoin="round"/>'
def bars(d,a): return f'<rect x="10" y="56" width="18" height="34" rx="4" fill="{d}"/><rect x="41" y="34" width="18" height="56" rx="4" fill="{a}"/><rect x="72" y="10" width="18" height="80" rx="4" fill="{d}"/>'
def cursor(d,a): return f'<path d="M14 8 L14 78 L32 62 L46 92 L60 86 L46 56 L72 56 Z" fill="{d}" stroke="{a}" stroke-width="5" stroke-linejoin="round"/>'
def doc(d,a): return f'<path d="M20 6 H62 L82 26 V94 H20 Z" fill="{d}"/><path d="M62 6 V26 H82" fill="{a}"/><rect x="30" y="44" width="42" height="7" rx="3.5" fill="{a}"/><rect x="30" y="60" width="42" height="7" rx="3.5" fill="{a}"/><rect x="30" y="76" width="26" height="7" rx="3.5" fill="{a}"/>'
def wrench(d,a): return f'<path d="M72 8 A22 22 0 0 0 54 40 L10 84 L18 92 L62 48 A22 22 0 0 0 92 28 L76 38 L62 24 Z" fill="{d}"/><circle cx="20" cy="82" r="5" fill="{a}"/>'
def cloud(d,a): return f'<path d="M26 74 A20 20 0 0 1 28 34 A26 26 0 0 1 78 40 A18 18 0 0 1 76 74 Z" fill="{d}"/><rect x="34" y="52" width="32" height="8" rx="4" fill="{a}"/>'
def grid(d,a): return f'<rect x="8" y="8" width="38" height="38" rx="8" fill="{d}"/><rect x="54" y="8" width="38" height="38" rx="8" fill="{a}" stroke="{d}" stroke-width="5"/><rect x="8" y="54" width="38" height="38" rx="8" fill="{a}" stroke="{d}" stroke-width="5"/><rect x="54" y="54" width="38" height="38" rx="8" fill="{d}"/>'
ICONS=dict(tooth=tooth,link=link,pin=pin,star=star,bars=bars,cursor=cursor,doc=doc,wrench=wrench,cloud=cloud,grid=grid)
def make(name,bg1,bg2,dark,light,accent,icons,conf,seed):
    ic=[ICONS[i](dark,c) for i,c in zip(icons,[light,accent,light])]
    with sync_playwright() as p:
        br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
        pg.set_content(page(bg1,bg2,"rgba(255,255,255,.16)",ic,conf,seed)); pg.screenshot(path=name+".png"); br.close()
    im=Image.open(name+".png").convert("RGB"); im.save(name+".jpg",quality=90)
    w=((np.array(im)>240).all(axis=2)).mean(); print(name,"white",round(w,3)); assert w>=0.12
