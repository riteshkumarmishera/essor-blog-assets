import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def stairs():
    W,H=1200,840
    rows=[("gift guide",18100),("birthday gift guide for her",14800),("valentine's gift guide for her",12100),("holiday gift guide",3600),("gift guide christmas",3600),("made in america holiday gift guide",1900)]
    cols=["#4A044E","#701A75","#86198F","#A21CAF","#C026D3","#E879F9"]
    out="";x0=40;sw=186;base=660;mx=18100;maxh=470
    for i,(k,v) in enumerate(rows):
        h=max(v/mx*maxh,40);x=x0+i*sw;y=base-h
        out+=f'<rect x="{x}" y="{y}" width="{sw}" height="{h}" rx="0" fill="{cols[i]}"/>'
        out+=f'<text x="{x+sw/2}" y="{y-14}" text-anchor="middle" font-size="26" font-weight="800" fill="#0F172A">{v:,}</text>'
        words=k.split(); lines=[];cur=""
        for w in words:
            if len(cur+" "+w)>15 and cur: lines.append(cur);cur=w
            else: cur=(cur+" "+w).strip()
        lines.append(cur)
        for j,l in enumerate(lines): out+=f'<text x="{x+sw/2}" y="{base+30+j*24}" text-anchor="middle" font-size="19" fill="#334155">{l}</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#0F172A">What shoppers search before they buy gifts</text>
<text x="40" y="104" font-size="22" fill="#475569">US monthly searches for gift guide terms, the pages writers publish and link out from</text>{out}
<text x="40" y="{H-18}" font-size="18" fill="#64748B">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg,W,H
def flow():
    W,H=1200,780
    def box(x,y,w,h,t,s,c,tc="#FFFFFF"):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{c}"/><text x="{x+w/2}" y="{y+h/2-2}" text-anchor="middle" font-size="23" font-weight="800" fill="{tc}">{t}</text><text x="{x+w/2}" y="{y+h/2+26}" text-anchor="middle" font-size="17" fill="{tc}" opacity=".85">{s}</text>'
    L=[(60,190,"Buyer's guide","earns citations"),(60,350,"Size calculator","earns resource links"),(60,510,"Homepage","brand mentions")]
    M=[(450,250,"Category page A","passes value down"),(450,450,"Category page B","passes value down")]
    R=[(840,190,"Product 1",""),(840,330,"Product 2",""),(840,470,"Product 3",""),(840,610,"Product 4","")]
    out=""
    for _,y,*_ in L:
        for _,y2,*_ in M: out+=f'<path d="M300,{y+45} C380,{y+45} 380,{y2+45} 450,{y2+45}" stroke="#F0ABFC" stroke-width="5" fill="none"/>'
    for _,y,*_ in M:
        for _,y2,*_ in R:
            if abs(y-y2)<260: out+=f'<path d="M690,{y+45} C760,{y+45} 770,{y2+35} 840,{y2+35}" stroke="#E879F9" stroke-width="4" fill="none"/>'
    for x,y,t,s in L: out+=box(x,y,240,90,t,s,"#86198F")
    for x,y,t,s in M: out+=box(x,y,240,90,t,s,"#C026D3")
    for x,y,t,s in R: out+=box(x,y,240,70,t,s,"#4A044E")
    out+='<text x="180" y="168" text-anchor="middle" font-size="20" font-weight="700" fill="#64748B">Outside links land here</text><text x="570" y="228" text-anchor="middle" font-size="20" font-weight="700" fill="#64748B">Internal links</text><text x="960" y="168" text-anchor="middle" font-size="20" font-weight="700" fill="#64748B">Pages that sell</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#0F172A">How link value reaches the pages that sell</text>
<text x="40" y="104" font-size="22" fill="#475569">Earn links on assets, then route them with internal links</text>{out}
<text x="40" y="{H-16}" font-size="18" fill="#64748B">Illustrative structure for an online store</text></svg>'''
    return svg,W,H
render({"ecommerce-link-building-gift-guide-demand":stairs(),"ecommerce-link-building-link-flow":flow()})
