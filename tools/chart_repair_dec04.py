import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def lolli():
    W,H=1200,640
    d=[("laptop computer repair near me",135000),("personal computer repair near me",40500),("computer repair near me open now",1300),("cheap computer repair near me",1000),("phone computer repair near me",880),("macintosh computer repair near me",880),("imac computer repair near me",720),("same day computer repair near me",170)]
    out=''; x0=420; x1=1000; mx=135000
    import math
    for i,(k,v) in enumerate(d):
        y=150+i*56
        # sqrt scale so small values stay visible
        x=x0+(x1-x0)*math.sqrt(v/mx)
        c="#7E22CE" if v>=40000 else "#C026D3" if v>=1000 else "#F59E0B"
        out+=f'<text x="400" y="{y+8}" text-anchor="end" font-size="21" fill="#2E1065">{k}</text><line x1="{x0}" y1="{y}" x2="{x}" y2="{y}" stroke="#D8B4FE" stroke-width="5"/><circle cx="{x}" cy="{y}" r="13" fill="{c}"/><text x="{x+24}" y="{y+8}" font-size="21" font-weight="800" fill="#3B0764">{v:,}</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#3B0764">Device searches dwarf urgency searches</text>
<text x="40" y="92" font-size="22" fill="#475569">Monthly US searches. Bar length uses a square-root scale so small terms stay visible.</text>{out}
<text x="40" y="{H-22}" font-size="18" fill="#64748B">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg,W,H
def flow():
    W,H=1200,600
    def box(x,y,w,h,t,fill,tc,stroke):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="3"/><text x="{x+w/2}" y="{y+h/2+8}" text-anchor="middle" font-size="22" font-weight="800" fill="{tc}">{t}</text>'
    def ar(x1,y1,x2,y2): return f'<path d="M{x1} {y1} C{(x1+x2)/2} {y1},{(x1+x2)/2} {y2},{x2} {y2}" stroke="#A78BFA" stroke-width="4" fill="none" marker-end="url(#a)"/>'
    out='<defs><marker id="a" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" refX="14" refY="8" orient="auto"><path d="M0 0L16 8L0 16z" fill="#7E22CE"/></marker></defs>'
    out+=box(40,250,200,90,"Repair search","#3B0764","#FFFFFF","#3B0764")
    out+=box(340,150,220,80,"Map pack","#F3E8FF","#3B0764","#7E22CE")+box(340,350,220,80,"Device page","#F3E8FF","#3B0764","#7E22CE")
    out+=box(680,110,200,70,"Call","#FDF4FF","#3B0764","#C026D3")+box(680,255,200,70,"Directions","#FDF4FF","#3B0764","#C026D3")+box(680,400,200,70,"Quote form","#FDF4FF","#3B0764","#C026D3")
    out+=box(980,250,190,90,"Repair ticket","#F59E0B","#451A03","#B45309")
    for a in [(240,295,340,190),(240,295,340,390),(560,190,680,145),(560,190,680,290),(560,390,680,290),(560,390,680,435),(880,145,980,285),(880,290,980,295),(880,435,980,305)]: out+=ar(*a)
    out+='<text x="40" y="540" font-size="20" fill="#475569">Illustrative path, not measured data. Every box maps to a number you can track.</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#3B0764">From dead laptop to repair ticket</text>
<text x="40" y="92" font-size="22" fill="#475569">Where a repair customer can drop out, and what to track at each step</text>{out}</svg>'''
    return svg,W,H
render({"computer-repair-shop-seo-searches":lolli(),"computer-repair-shop-seo-path":flow()})
