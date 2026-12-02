import sys,math; sys.path.insert(0,'.')
from charts38 import render, FONT
def ladder():
    W,H=1200,700
    rows=[("personal injury lawyer near me","Ready to call",301000),("car accident lawyer","Ready to call",201000),("top rated car accident lawyer","Comparing",40500),("car accident lawyer free consultation","Comparing",3600),("car accident settlement calculator","Estimating",1000),("do i need a lawyer after a car accident","Deciding",110)]
    x0=470; xmax=960; lo,hi=math.log10(50),math.log10(400000)
    sx=lambda v:x0+(math.log10(v)-lo)/(hi-lo)*(xmax-x0)
    cols={"Ready to call":"#4C1D95","Comparing":"#6D28D9","Estimating":"#8B5CF6","Deciding":"#C4B5FD"}
    out=""
    for i,(k,st,v) in enumerate(rows):
        y=170+i*72
        out+=f'<text x="450" y="{y+12}" text-anchor="end" font-size="21" font-weight="700" fill="#111827">{k}</text><text x="450" y="{y+36}" text-anchor="end" font-size="17" fill="#6B7280">{st}</text>'
        w=sx(v)-x0
        out+=f'<rect x="{x0}" y="{y-12}" width="{w}" height="44" rx="10" fill="{cols[st]}"/><text x="{x0+w+12}" y="{y+18}" font-size="23" font-weight="800" fill="#111827">{v:,}</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Crash claim searches, by stage</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Monthly US searches, bar length on a log scale</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg,W,H
def dial():
    W,H=1200,780; cx,cy,R,r=360,380,210,125
    def pt(h,rr):
        a=-math.pi/2+2*math.pi*h/24; return cx+rr*math.cos(a),cy+rr*math.sin(a)
    def seg(h0,h1,c):
        x0,y0=pt(h0,R);x1,y1=pt(h1,R);x2,y2=pt(h1,r);x3,y3=pt(h0,r); lg=1 if (h1-h0)>12 else 0
        return f'<path d="M{x0},{y0} A{R},{R} 0 {lg} 1 {x1},{y1} L{x2},{y2} A{r},{r} 0 {lg} 0 {x3},{y3} Z" fill="{c}" stroke="#fff" stroke-width="4"/>'
    out=seg(9,18,"#6D28D9")+seg(18,33,"#E5E7EB")
    for h,l in ((0,"12 am"),(6,"6 am"),(12,"12 pm"),(18,"6 pm")):
        x,y=pt(h,R+34); out+=f'<text x="{x}" y="{y+7}" text-anchor="middle" font-size="20" fill="#4B5563">{l}</text>'
    out+=f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="26" font-weight="800" fill="#111827">24 hours</text><text x="{cx}" y="{cy+34}" text-anchor="middle" font-size="19" fill="#6B7280">one example firm</text>'
    leg=f'<rect x="700" y="250" width="30" height="30" rx="6" fill="#6D28D9"/><text x="746" y="274" font-size="26" font-weight="700" fill="#111827">Phone staffed</text><text x="746" y="306" font-size="21" fill="#4B5563">9 am to 6 pm, 9 hours</text>'
    leg+=f'<rect x="700" y="360" width="30" height="30" rx="6" fill="#E5E7EB"/><text x="746" y="384" font-size="26" font-weight="700" fill="#111827">No one assigned</text><text x="746" y="416" font-size="21" fill="#4B5563">6 pm to 9 am, 15 hours</text>'
    leg+=f'<text x="700" y="500" font-size="22" fill="#4B5563">Crashes do not follow office hours.</text><text x="700" y="534" font-size="22" fill="#4B5563">Who answers in the grey hours?</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">The intake coverage gap</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Example of a firm that staffs its phone on a standard workday</text>{out}{leg}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Illustrative example, not measured data</text></svg>'''
    return svg,W,H
render({"personal-injury-lawyer-seo-search-stages":ladder(),"personal-injury-lawyer-seo-intake-gap":dial()})
