import sys,math; sys.path.insert(0,'.')
from charts38 import render, FONT
def pyramid():
    W,H=1200,840
    tiers=[("stability running shoes for flat feet","Feature and need",480,25),("best running shoes for flat feet for women","Audience and need",8100,34),("running shoes for flat feet","Need",4400,23),("trail running shoes","Type",165000,15),("running shoes","Broad",301000,23)]
    cx=300; top=170; th=100; gap=8; wtop=70; wbot=520
    cols=["#FECDD3","#FDA4AF","#FB7185","#E11D48","#9F1239"]
    out=""
    n=len(tiers)
    for i,(k,lab,v,kd) in enumerate(tiers):
        y0=top+i*(th+gap); y1=y0+th
        w0=wtop+(wbot-wtop)*i/n; w1=wtop+(wbot-wtop)*(i+1)/n
        out+=f'<path d="M{cx-w0/2},{y0} L{cx+w0/2},{y0} L{cx+w1/2},{y1} L{cx-w1/2},{y1} Z" fill="{cols[i]}"/>'
        ym=y0+th/2
        out+=f'<line x1="{cx+(w0+w1)/4+8}" y1="{ym}" x2="640" y2="{ym}" stroke="#CBD5E1" stroke-width="2" stroke-dasharray="4 5"/>'
        out+=f'<text x="660" y="{ym-4}" font-size="24" font-weight="800" fill="#0F172A">{k}</text><text x="660" y="{ym+26}" font-size="21" fill="#475569">{lab}: <tspan font-weight="700" fill="#BE123C">{v:,}</tspan> a month, KD {kd}</text>'
    out+=f'<text x="{cx}" y="{top-18}" text-anchor="middle" font-size="19" fill="#64748B">More specific</text><text x="{cx}" y="{top+n*(th+gap)+30}" text-anchor="middle" font-size="19" fill="#64748B">Broader</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#0F172A">From broad to specific: running shoes</text>
<text x="40" y="104" font-size="22" fill="#475569">Narrower searches mean smaller volume and a clearer buying need</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Source: Ubersuggest, US monthly search volume and SEO difficulty (KD), December 2026</text></svg>'''
    return svg,W,H
def hub():
    W,H=1200,780; cx,cy=600,420
    hubn=("Running shoes for flat feet","category page")
    spokes=[("Stability running shoes","subcategory",170,240),("Women's flat feet shoes","subcategory",170,430),("Brooks stability shoes","subcategory",170,620),("Brooks Adrenaline GTS","product page",1030,240),("Hoka Arahi","product page",1030,430),("Choosing for flat feet","buying guide",1030,620)]
    out=""
    for t,l,x,y in spokes:
        out+=f'<path d="M{cx},{cy} L{x},{y}" stroke="#FDA4AF" stroke-width="5"/>'
    out+=f'<circle cx="{cx}" cy="{cy}" r="120" fill="#BE123C"/><text x="{cx}" y="{cy-14}" text-anchor="middle" font-size="25" font-weight="800" fill="#FFFFFF">Running shoes</text><text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="25" font-weight="800" fill="#FFFFFF">for flat feet</text><text x="{cx}" y="{cy+48}" text-anchor="middle" font-size="19" fill="#FFE4E6">category page</text>'
    colmap={"subcategory":"#FB7185","product page":"#E11D48","best seller":"#E11D48","buying guide":"#9F1239"}
    for t,l,x,y in spokes:
        bx=x-130 if x<600 else x-130
        out+=f'<rect x="{x-150}" y="{y-45}" width="300" height="90" rx="16" fill="#FFFFFF" stroke="{colmap[l]}" stroke-width="5"/><text x="{x}" y="{y-2}" text-anchor="middle" font-size="21" font-weight="800" fill="#0F172A">{t}</text><text x="{x}" y="{y+28}" text-anchor="middle" font-size="18" fill="#64748B">{l}</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#0F172A">One keyword, one page, linked together</text>
<text x="40" y="104" font-size="22" fill="#475569">How a category page connects to the pages around it</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Example structure for a running shoe store</text></svg>'''
    return svg,W,H
render({"ecommerce-keyword-research-specificity":pyramid(),"ecommerce-keyword-research-page-map":hub()})
