import sys, math; sys.path.insert(0,'.')
from charts38 import render, FONT
# bubble chart: practice-area near-me searches
data=[("criminal attorney",90500),("estate planning attorney",49500),("divorce attorney",40500),("probate attorney",33100),("child custody attorney",27100),("immigration lawyer",27100),("traffic attorney",27100),("slip and fall attorney",22200),("workers comp lawyer",22200),("real estate lawyer",14800),("dog bite lawyer",14800),("eviction lawyer",14800)]
W,H=1200,860; maxr=150
cols=["#6236B5","#7C4FD6","#8E5BE0","#9F74E8","#B08DEF","#B08DEF","#B08DEF","#C2A6F3","#C2A6F3","#D4C0F7","#D4C0F7","#D4C0F7"]
pos=[(330,400),(610,330),(860,360),(1060,520),(560,600),(780,620),(150,640),(1010,240),(120,240),(360,700),(940,730),(1100,700)]
g=""
for (k,v),(x,y),c in zip(data,pos,cols):
    r=maxr*math.sqrt(v/90500)
    tc="#fff" if v>=27100 else "#2E1466"
    g+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#fff" stroke-width="4"/>'
    words=k.split(); lines=[" ".join(words[:2])," ".join(words[2:])] if len(words)>2 else [k]
    fs=22 if r>95 else 17 if r>62 else 15
    ty=y-(len(lines)*fs)/2+fs*0.3
    for i,ln in enumerate(lines): g+=f'<text x="{x}" y="{ty+i*fs*1.1}" text-anchor="middle" font-size="{fs}" fill="{tc}">{ln}</text>'
    g+=f'<text x="{x}" y="{ty+len(lines)*fs*1.1+4}" text-anchor="middle" font-size="{fs+2}" font-weight="800" fill="{tc}">{v:,}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">"Near me" searches by practice area</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Monthly US searches for "[practice] near me"; circle area shows volume</text>{g}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
# gauges
def gauge(cx,cy,pct,label1,label2,col):
    R=130; sw=34
    def pt(a): return cx+R*math.cos(a), cy-R*math.sin(a)
    x0,y0=pt(math.pi); x1,y1=pt(0); a=math.pi*(1-pct/100); xp,yp=pt(a)
    s=f'<path d="M{x0},{y0} A{R},{R} 0 0 1 {x1},{y1}" fill="none" stroke="#EEE8FB" stroke-width="{sw}" stroke-linecap="round"/>'
    s+=f'<path d="M{x0},{y0} A{R},{R} 0 0 1 {xp},{yp}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
    s+=f'<text x="{cx}" y="{cy-10}" text-anchor="middle" font-size="54" font-weight="800" fill="#111827">{pct}%</text>'
    s+=f'<text x="{cx}" y="{cy+50}" text-anchor="middle" font-size="21" fill="#374151">{label1}</text><text x="{cx}" y="{cy+78}" text-anchor="middle" font-size="21" fill="#374151">{label2}</text>'
    return s
W2,H2=1200,560
g2=gauge(220,330,97,"read reviews for","local businesses","#6236B5")+gauge(600,330,74,"look for reviews from","the last three months","#8E5BE0")+gauge(980,330,47,"won't use a business with","fewer than 20 reviews","#2E1466")
svg2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">What clients expect from your reviews</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Share of US consumers, 2026</text>{g2}
<text x="40" y="{H2-28}" font-size="18" fill="#6B7280">Source: BrightLocal Local Consumer Review Survey 2026 (1,002 US adults)</text></svg>'''
render({"local-seo-for-law-firms-near-me-searches":(svg,W,H),"local-seo-for-law-firms-review-expectations":(svg2,W2,H2)})
