from playwright.sync_api import sync_playwright
FONT="font-family:Inter,Segoe UI,Arial,sans-serif"
def hbar(title, sub, rows, color, src):
    mx=max(v for _,v in rows); W=1200; rowh=58; top=150; H=top+rowh*len(rows)+90
    bars=""
    for i,(k,v) in enumerate(rows):
        y=top+i*rowh; w=(v/mx)*560
        bars+=f'<text x="440" y="{y+30}" text-anchor="end" font-size="22" fill="#1F2937">{k}</text>'
        bars+=f'<rect x="460" y="{y+8}" width="{w}" height="34" rx="8" fill="{color}"/>'
        bars+=f'<text x="{470+w}" y="{y+32}" font-size="22" font-weight="700" fill="#111827">{v:,}</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">{title}</text>
<text x="40" y="104" font-size="22" fill="#4B5563">{sub}</text>{bars}
<text x="40" y="{H-30}" font-size="18" fill="#6B7280">{src}</text></svg>'''
    return svg,W,H
import math
def donut(title, sub, parts, src, center_big, center_small):
    W,H=1200,680; cx,cy,R,r=360,380,220,130; total=sum(v for _,v,_ in parts); a0=-math.pi/2; segs=""; leg=""
    for i,(k,v,c) in enumerate(parts):
        a1=a0+2*math.pi*v/total; large=1 if a1-a0>math.pi else 0
        p=lambda a,rr:(cx+rr*math.cos(a),cy+rr*math.sin(a))
        x0,y0=p(a0,R);x1,y1=p(a1,R);x2,y2=p(a1,r);x3,y3=p(a0,r)
        segs+=f'<path d="M{x0},{y0} A{R},{R} 0 {large} 1 {x1},{y1} L{x2},{y2} A{r},{r} 0 {large} 0 {x3},{y3} Z" fill="{c}" stroke="#fff" stroke-width="4"/>'
        ly=250+i*90
        leg+=f'<rect x="680" y="{ly}" width="30" height="30" rx="6" fill="{c}"/><text x="726" y="{ly+24}" font-size="26" font-weight="700" fill="#111827">{k}</text><text x="726" y="{ly+58}" font-size="22" fill="#4B5563">{v:,} filings ({v/total*100:.1f}%)</text>'
        a0=a1
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}">
<rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">{title}</text>
<text x="40" y="104" font-size="22" fill="#4B5563">{sub}</text>{segs}
<text x="{cx}" y="{cy+6}" text-anchor="middle" font-size="44" font-weight="800" fill="#111827">{center_big}</text>
<text x="{cx}" y="{cy+40}" text-anchor="middle" font-size="20" fill="#4B5563">{center_small}</text>{leg}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">{src}</text></svg>'''
    return svg,W,H
def render(items):
    with sync_playwright() as p:
        br=p.chromium.launch(); 
        for name,(svg,W,H) in items.items():
            pg=br.new_page(viewport={"width":W,"height":H},device_scale_factor=1.5)
            pg.set_content(f'<html><body style="margin:0">{svg}</body></html>'); pg.screenshot(path=name+".png")
            from PIL import Image; Image.open(name+".png").convert("RGB").save(name+".jpg",quality=92)
        br.close()
if __name__=="__main__":
    rows=[("chapter 7 bankruptcy prices",22200),("lawyers for chapter 7 bankruptcy",18100),("chapter 13 vs chapter 7 bankruptcy",18100),("lawyer for chapter 13 bankruptcy",14800),("how much does chapter 7 cost",5400),("attorneys for wage garnishment",5400),("chapter 7 bankruptcy lawyer fees",3600),("when is it too late to stop foreclosure",2400),("do i qualify for chapter 7 bankruptcy",1900)]
    render({
     "seo-for-bankruptcy-lawyers-client-searches": hbar("What people in debt search for","Monthly US searches, by phrase",rows,"#14945F","Source: Ubersuggest, US monthly search volume, November 2026"),
     "seo-for-bankruptcy-lawyers-filings-by-chapter": donut("US bankruptcy filings by chapter","12 months ending September 30, 2026",[("Chapter 7",391386,"#14945F"),("Chapter 13",219116,"#F5A524"),("Chapter 11",9986,"#0B4A33"),("Other chapters",623,"#9CA3AF")],"Source: Administrative Office of the U.S. Courts, Table F-2","621,111","total filings")})
