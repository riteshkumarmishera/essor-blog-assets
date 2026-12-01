import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
D="#D9650B"; M="#F2994A"; L="#FBD3A6"; DK="#4A2400"
# small multiples by stage
stages=[("Research",[("what to do after a car accident",4400),("do i need a lawyer",1600),("do i need a lawyer to divorce",1000),("statute of limitations car accident california",320)]),
        ("Cost",[("car accident lawyer fee",5400),("how much does a divorce lawyer cost",3600),("car accident lawyer fees",1300)]),
        ("Hire",[("car accident lawyer free consultation",3600),("free car accident lawyer consultation",2400)])]
W,H=1200,860; g=""; y=170; maxv=5400; bx=60; bw=520
for name,rows in stages:
    g+=f'<text x="40" y="{y}" font-size="26" font-weight="800" fill="{DK}">{name}</text><line x1="40" y1="{y+10}" x2="1160" y2="{y+10}" stroke="#F1E4D4" stroke-width="2"/>'
    y+=42
    for k,v in rows:
        w=max(6,v/maxv*bw)
        g+=f'<text x="40" y="{y+6}" font-size="19" fill="#111827">{k}</text>'
        g+=f'<rect x="600" y="{y-16}" width="{w*0.9}" height="28" rx="6" fill="{D if name=="Cost" else M if name=="Research" else DK}"/>'
        g+=f'<text x="{600+w*0.9+12}" y="{y+6}" font-size="19" font-weight="800" fill="{DK}">{v:,}</text>'
        y+=48
    y+=26
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Legal searches by the stage they signal</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Monthly US searches, car accident, divorce and small claims examples</text>{g}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
# KD bullet chart
rows=[("car accident lawyer fee",8,5400),("car accident lawyer fees",13,1300),("how much does a divorce lawyer cost",14,3600),("do i need a lawyer",18,1600),("free car accident lawyer consultation",20,2400),("car accident lawyer free consultation",29,3600),("car accident lawyer close to me",38,165000),("car accident lawyer",62,201000)]
W2,H2=1200,860; x0=500; x1=900; top=200; rh=64
def X(v): return x0+v/100*(x1-x0)
g2=""
for a,b,c,lab in [(0,30,"#FDEBD3","Lower"),(30,60,"#FBD3A6","Medium"),(60,100,"#F6B26B","Hard")]:
    g2+=f'<rect x="{X(a)}" y="{top-34}" width="{X(b)-X(a)}" height="{rh*len(rows)+10}" fill="{c}" opacity=".55"/><text x="{(X(a)+X(b))/2}" y="{top-44}" text-anchor="middle" font-size="19" fill="{DK}" font-weight="700">{lab}</text>'
for i,(k,kd,v) in enumerate(rows):
    y=top+i*rh+12
    g2+=f'<text x="{x0-20}" y="{y+6}" text-anchor="end" font-size="19" fill="#111827">{k}</text>'
    g2+=f'<rect x="{x0}" y="{y-10}" width="{X(kd)-x0}" height="20" rx="4" fill="{DK}"/><rect x="{X(kd)-3}" y="{y-20}" width="6" height="40" fill="{D}"/>'
    g2+=f'<text x="{x1+20}" y="{y+6}" font-size="19" font-weight="800" fill="{DK}">KD {kd}</text><text x="{x1+100}" y="{y+6}" font-size="17" fill="#6B7280">{v:,}/mo</text>'
svg2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Difficulty rises as the search gets closer to hiring</text>
<text x="40" y="104" font-size="22" fill="#4B5563">SEO difficulty (KD, 0 to 100) with monthly US searches</text>{g2}
<text x="40" y="{H2-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume and SEO difficulty, December 2026</text></svg>'''
render({"keyword-research-for-lawyers-search-stages":(svg,W,H),"keyword-research-for-lawyers-difficulty":(svg2,W2,H2)})
