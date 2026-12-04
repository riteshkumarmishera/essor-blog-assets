import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def step():
    W,H=1200,600
    labs=["Nov","Dec","Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov"]
    vals=[6600,6600,6600,5400,5400,5400,5400,4400,3600,4400,6600,12100,5400]
    x0,x1,y0,y1=90,1150,150,500; mx=13000
    n=len(vals); step=(x1-x0)/n
    pts=[]; 
    for i,v in enumerate(vals):
        y=y1-(v/mx)*(y1-y0); xa=x0+i*step; xb=xa+step
        pts.append((xa,xb,y))
    d=f"M{x0},{y1} "
    for xa,xb,y in pts: d+=f"L{xa},{y} L{xb},{y} "
    d+=f"L{x1},{y1} Z"
    out=f'<path d="{d}" fill="#BFDBFE" stroke="#1E3A8A" stroke-width="3"/>'
    for g in (0,5000,10000):
        yy=y1-(g/mx)*(y1-y0); out+=f'<line x1="{x0}" y1="{yy}" x2="{x1}" y2="{yy}" stroke="#E2E8F0" stroke-width="1.5"/><text x="{x0-10}" y="{yy+6}" text-anchor="end" font-size="18" fill="#64748B">{g:,}</text>'
    for i,l in enumerate(labs): out+=f'<text x="{x0+i*step+step/2}" y="{y1+30}" text-anchor="middle" font-size="18" fill="#475569">{l}</text>'
    xa,xb,y=pts[11]; out+=f'<rect x="{xa}" y="{y}" width="{step}" height="{y1-y}" fill="#F59E0B"/><text x="{xa+step/2}" y="{y-12}" text-anchor="middle" font-size="24" font-weight="800" fill="#92400E">12,100</text>'
    xa,xb,y=pts[8]; out+=f'<text x="{xa+step/2}" y="{y-12}" text-anchor="middle" font-size="22" font-weight="800" fill="#1E3A8A">3,600</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#1E3A3A">Open-now dentist searches arrive in bursts</text>
<text x="40" y="92" font-size="22" fill="#475569">US monthly searches for "dentist near me open now," Nov 2025 to Nov 2026</text>{out}
<text x="40" y="{H-20}" font-size="18" fill="#64748B">Source: Ubersuggest, US</text></svg>'''
    return svg.replace("#1E3A3A","#0F1F4D"),W,H
def venn():
    W,H=1200,720
    out=''
    circ=[(430,300,"Relevance","How well your profile matches the search","#DBEAFE","#1E3A8A"),(770,300,"Distance","How far you are from the searcher","#E0E7FF","#1E3A8A")]
    out+=f'<circle cx="450" cy="330" r="170" fill="#DBEAFE" fill-opacity="0.85" stroke="#1E3A8A" stroke-width="4"/><circle cx="750" cy="330" r="170" fill="#E0E7FF" fill-opacity="0.85" stroke="#1E3A8A" stroke-width="4"/><circle cx="600" cy="490" r="170" fill="#FDE68A" fill-opacity="0.85" stroke="#B45309" stroke-width="4"/>'
    out+='<text x="380" y="290" text-anchor="middle" font-size="30" font-weight="800" fill="#0F1F4D">Relevance</text><text x="380" y="324" text-anchor="middle" font-size="18" fill="#334155">Profile matches the search</text>'
    out+='<text x="820" y="290" text-anchor="middle" font-size="30" font-weight="800" fill="#0F1F4D">Distance</text><text x="820" y="324" text-anchor="middle" font-size="19" fill="#334155">How far from the searcher</text>'
    out+='<text x="600" y="500" text-anchor="middle" font-size="32" font-weight="800" fill="#78350F">Prominence</text><text x="600" y="540" text-anchor="middle" font-size="22" font-weight="700" fill="#78350F">Links to your website</text><text x="600" y="570" text-anchor="middle" font-size="22" font-weight="700" fill="#78350F">Number of reviews</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#0F1F4D">Three factors decide the local pack</text>
<text x="40" y="92" font-size="22" fill="#475569">Backlinks and reviews feed prominence, the one you can build</text>{out}
<text x="40" y="{H-20}" font-size="18" fill="#64748B">Factors as described in Google Business Profile Help</text></svg>'''
    return svg,W,H
render({"dental-backlinks-open-now-demand":step(),"dental-backlinks-local-factors":venn()})
