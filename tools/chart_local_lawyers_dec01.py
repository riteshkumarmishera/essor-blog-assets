import sys, math; sys.path.insert(0,'.')
from charts38 import render, FONT
# log strip plot
data=[("dui lawyer near me",60500),("employment lawyer near me",49500),("family lawyer free consultation near me",4400),("employment lawyer houston tx",4400),("good dui lawyer near me",3600),("divorce lawyer free consultation near me",3600),("immigration lawyer free consultation near me",1300),("car accident lawyer free consultation near me",880),("dui lawyer atlanta",590),("mass tort lawyer",390)]
W,H=1200,900; x0,x1=470,1010; top=150; rowh=62
lo,hi=math.log10(300),math.log10(100000)
def X(v): return x0+(math.log10(v)-lo)/(hi-lo)*(x1-x0)
g=""
for t in [300,1000,3000,10000,30000,100000]:
    g+=f'<line x1="{X(t)}" y1="{top-20}" x2="{X(t)}" y2="{top+rowh*len(data)}" stroke="#E5E7EB" stroke-width="2"/><text x="{X(t)}" y="{top+rowh*len(data)+34}" text-anchor="middle" font-size="19" fill="#6B7280">{t:,}</text>'
for i,(k,v) in enumerate(data):
    y=top+i*rowh+26
    c="#0B7C74" if v>=40000 else "#1FB3A3" if v>=3000 else "#7DD3C8"
    g+=f'<text x="{x0-24}" y="{y+7}" text-anchor="end" font-size="19" fill="#111827">{k}</text>'
    g+=f'<line x1="{x0}" y1="{y}" x2="{X(v)}" y2="{y}" stroke="{c}" stroke-width="5"/><circle cx="{X(v)}" cy="{y}" r="13" fill="{c}"/>'
    g+=f'<text x="{X(v)+22}" y="{y+7}" text-anchor="start" font-size="19" font-weight="800" fill="#063F3B">{v:,}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Consultation searches span two orders of magnitude</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Monthly US searches, log scale</text>{g}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
# slope chart Clio
W2,H2=1200,640
xa,xb=330,870; ya=lambda v: 520-(v-30)/(70-30)*340
g2=""
for (x,lab,v,col) in [(xa,"2019",56,"#8FA3A0"),(xb,"2024",40,"#0B7C74")]:
    g2+=f'<text x="{x}" y="150" text-anchor="middle" font-size="26" font-weight="800" fill="#111827">{lab}</text>'
g2+=f'<line x1="{xa}" y1="{ya(56)}" x2="{xb}" y2="{ya(40)}" stroke="#0B7C74" stroke-width="7"/>'
g2+=f'<circle cx="{xa}" cy="{ya(56)}" r="22" fill="#8FA3A0"/><circle cx="{xb}" cy="{ya(40)}" r="22" fill="#0B7C74"/>'
g2+=f'<text x="{xa-40}" y="{ya(56)+14}" text-anchor="end" font-size="44" font-weight="800" fill="#111827">56%</text><text x="{xb+40}" y="{ya(40)+14}" font-size="44" font-weight="800" fill="#111827">40%</text>'
g2+=f'<text x="{xa-40}" y="{ya(56)+46}" text-anchor="end" font-size="20" fill="#4B5563">of firms answered</text><text x="{xb+40}" y="{ya(40)+46}" font-size="20" fill="#4B5563">of firms answered</text>'
g2+=f'<text x="600" y="{(ya(56)+ya(40))/2-62}" text-anchor="middle" font-size="22" font-weight="700" fill="#0B7C74">down 16 points</text>'
svg2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Fewer law firms pick up the phone</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Share of firms that answered a secret-shopper call</text>{g2}
<text x="40" y="{H2-28}" font-size="18" fill="#6B7280">Source: Clio Legal Trends Report 2024, as cited by the ABA's Law Practice magazine</text></svg>'''
render({"local-seo-for-lawyers-consultation-searches":(svg,W,H),"local-seo-for-lawyers-answered-calls":(svg2,W2,H2)})
