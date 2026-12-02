import sys,math; sys.path.insert(0,'.')
from charts38 import render, FONT
def radial():
    W,H=1200,860; cx,cy=560,470
    rows=[("shopify seo agencies",1600),("ecommerce technical seo",1300),("ecommerce seo site audit",1000),("seo ecommerce category pages",1000),("product page seo",170),("faceted navigation seo",110),("free ecommerce seo audit",70)]
    mx=1600; sweep=270; r0=300; gap=40; th=28
    cols=["#1E3A8A","#1D4ED8","#2563EB","#3B82F6","#60A5FA","#93C5FD","#BFDBFE"]
    out=""
    for i,(k,v) in enumerate(rows):
        r=r0-i*gap; a=sweep*v/mx
        a0=-math.pi/2; a1=a0+math.radians(a)
        x0,y0=cx+r*math.cos(a0),cy+r*math.sin(a0); x1,y1=cx+r*math.cos(a1),cy+r*math.sin(a1)
        lg=1 if a>180 else 0
        out+=f'<path d="M{cx},{cy-r} A{r},{r} 0 0 0 {cx},{cy-r}" fill="none"/>'
        out+=f'<path d="M{x0},{y0} A{r},{r} 0 {lg} 1 {x1},{y1}" fill="none" stroke="{cols[i]}" stroke-width="{th}" stroke-linecap="round"/>'
        out+=f'<text x="{cx-18}" y="{cy-r+7}" text-anchor="end" font-size="20" font-weight="700" fill="#0F172A">{k}  <tspan fill="#1D4ED8">{v:,}</tspan></text>'
        # value label at end of arc
        lx,ly=cx+(r+0)*math.cos(a1),cy+r*math.sin(a1)
        out+=f'<text x="{cx+r+60 if False else 0}" y="0" font-size="1" fill="none"></text>'
    # legend table on right
    ly=210
    for i,(k,v) in enumerate(rows):
        out+=f'<rect x="900" y="{ly+i*62-20}" width="24" height="24" rx="6" fill="{cols[i]}"/><text x="938" y="{ly+i*62}" font-size="24" font-weight="800" fill="#0F172A">{v:,}</text><text x="938" y="{ly+i*62+26}" font-size="17" fill="#475569">searches a month</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#0F172A">How store owners search for audit help</text>
<text x="40" y="104" font-size="22" fill="#475569">Monthly US searches, arc length proportional to volume</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg,W,H
def matrix():
    W,H=1200,760
    cols=["Indexing","Duplicate URLs","Templates","Markup","Speed","Stock rules"]
    rows=[("Product pages",[3,2,3,3,3,3]),("Category pages",[3,3,3,2,3,2]),("Filtered pages",[3,3,1,0,1,1]),("Search and utility",[2,2,0,0,1,0]),("Content pages",[2,1,2,1,2,0])]
    fill={3:"#1E3A8A",2:"#3B82F6",1:"#BFDBFE",0:"#F1F5F9"}; txt={3:"#FFFFFF",2:"#FFFFFF",1:"#0F172A",0:"#94A3B8"}; lab={3:"High",2:"Medium",1:"Low",0:"Rare"}
    x0,y0,cw,rh=300,190,135,82
    out=""
    for j,c in enumerate(cols):
        out+=f'<text x="{x0+j*cw+cw/2-4}" y="{y0-22}" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">{c}</text>'
    for i,(r,vals) in enumerate(rows):
        y=y0+i*rh
        out+=f'<text x="{x0-18}" y="{y+rh/2+2}" text-anchor="end" font-size="22" font-weight="700" fill="#0F172A">{r}</text>'
        for j,v in enumerate(vals):
            out+=f'<rect x="{x0+j*cw}" y="{y}" width="{cw-8}" height="{rh-8}" rx="10" fill="{fill[v]}"/><text x="{x0+j*cw+(cw-8)/2}" y="{y+(rh-8)/2+7}" text-anchor="middle" font-size="19" font-weight="700" fill="{txt[v]}">{lab[v]}</text>'
    ly=y0+5*rh+50
    out+=f'<text x="40" y="{ly}" font-size="20" fill="#475569">How much attention the problem usually needs on that page type</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#0F172A">Where store problems usually hide</text>
<text x="40" y="104" font-size="22" fill="#475569">A working guide by page type, adjust for your platform</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Guide based on the checks in this article, not measured data</text></svg>'''
    return svg,W,H
render({"ecommerce-seo-audit-search-terms":radial(),"ecommerce-seo-audit-problem-matrix":matrix()})
