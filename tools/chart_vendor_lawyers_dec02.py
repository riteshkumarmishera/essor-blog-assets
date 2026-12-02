import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def rng():
    W,H=1200,640
    rows=[("Average paid link","Authority Hacker survey, 755 link builders",83,83,"#F59E0B"),("Average niche edit","Ahrefs, 450 sites",361,361,"#D97706"),("One agency entry tier","$7,000 a month over 15 to 7 links",467,1000,"#92400E")]
    x0,x1=420,1120; mx=1100
    sx=lambda v:x0+(v/mx)*(x1-x0)
    out=""
    for v in (0,250,500,750,1000):
        out+=f'<line x1="{sx(v)}" y1="150" x2="{sx(v)}" y2="500" stroke="#E5E7EB" stroke-width="2"/><text x="{sx(v)}" y="530" text-anchor="middle" font-size="20" fill="#6B7280">${v:,}</text>'
    for i,(k,sub,a,b,c) in enumerate(rows):
        y=190+i*110
        out+=f'<text x="400" y="{y+4}" text-anchor="end" font-size="24" font-weight="700" fill="#111827">{k}</text><text x="400" y="{y+32}" text-anchor="end" font-size="17" fill="#6B7280">{sub}</text>'
        if a==b:
            out+=f'<circle cx="{sx(a)}" cy="{y}" r="16" fill="{c}"/><text x="{sx(a)+28}" y="{y+8}" font-size="24" font-weight="800" fill="#111827">${a}</text>'
        else:
            out+=f'<rect x="{sx(a)}" y="{y-14}" width="{sx(b)-sx(a)}" height="28" rx="14" fill="{c}"/><text x="{sx(a)-12}" y="{y+8}" text-anchor="end" font-size="24" font-weight="800" fill="#111827">${a}</text><text x="{sx(b)+14}" y="{y+8}" font-size="24" font-weight="800" fill="#111827">${b:,}</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">What one link can cost</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Cost per link in US dollars, from published figures</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Sources: Ahrefs reporting on Authority Hacker survey; agency's published pricing page. Per-link range is our division of the fee.</text></svg>'''
    return svg,W,H
def grid():
    W,H=1200,770
    checks=["Live","Relevant","Real site","Tagged","Findable"]
    data=[[1,1,1,1,1],[1,1,1,0,1],[0,0,0,0,0],[1,1,1,1,0],[1,0,0,1,1],[1,1,1,1,1],[1,0,1,0,1],[1,1,1,1,1],[0,0,0,0,0],[1,1,0,1,1]]
    x0,y0,cw,rh=300,170,150,48; out=""
    for j,c in enumerate(checks):
        out+=f'<text x="{x0+j*cw+cw/2}" y="{y0-18}" text-anchor="middle" font-size="22" font-weight="700" fill="#111827">{c}</text>'
    out+=f'<text x="{x0+5*cw+cw/2}" y="{y0-18}" text-anchor="middle" font-size="22" font-weight="700" fill="#111827">Score</text>'
    for i,row in enumerate(data):
        y=y0+i*rh
        out+=f'<text x="{x0-20}" y="{y+31}" text-anchor="end" font-size="22" fill="#374151">Sample link {i+1}</text>'
        for j,v in enumerate(row):
            fill,mark,tc=("#FCD34D","Pass","#78350F") if v else ("#E5E7EB","Fail","#6B7280")
            out+=f'<rect x="{x0+j*cw+4}" y="{y+4}" width="{cw-8}" height="{rh-8}" rx="8" fill="{fill}"/><text x="{x0+j*cw+cw/2}" y="{y+31}" text-anchor="middle" font-size="20" font-weight="700" fill="{tc}">{mark}</text>'
        sc=sum(row); col="#92400E" if sc>=4 else "#6B7280"
        out+=f'<text x="{x0+5*cw+cw/2}" y="{y+32}" text-anchor="middle" font-size="24" font-weight="800" fill="{col}">{sc} of 5</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">A ten-link vendor sample audit</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Example sheet, one row per link, one column per check</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Illustrative example of a scoring sheet, not measured data</text></svg>'''
    return svg,W,H
render({"link-building-services-for-lawyers-cost-per-link":rng(),"link-building-services-for-lawyers-audit-grid":grid()})
