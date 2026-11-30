import math, sys
sys.path.insert(0,'.')
from charts38 import render, FONT
pts=[("dui lawyer",165000,11),("criminal defense lawyer",165000,22),("criminal lawyer near me",90500,57),("dui lawyer near me",60500,16),("expungement lawyer",22200,9),("dui criminal defense lawyer",14800,17),("domestic violence lawyer near me",12100,50),("best criminal lawyer near me",5400,29),("federal criminal defense lawyer",4400,30),("dui lawyer costs",4400,15),("criminal defense lawyer price",3600,14),("drug possession lawyer near me",1600,10)]
W,H=1200,760; L,R,T,B=110,1140,150,660
def x(kd): return L+(kd/60)*(R-L)
def y(v): return B-(math.log10(v)-3)/(math.log10(300000)-3)*(B-T)
g=""
for v in [1000,3000,10000,30000,100000,300000]:
    yy=y(v); g+=f'<line x1="{L}" y1="{yy}" x2="{R}" y2="{yy}" stroke="#E5E7EB"/><text x="{L-12}" y="{yy+7}" text-anchor="end" font-size="18" fill="#6B7280">{v//1000}k</text>'
for k in range(0,61,10):
    xx=x(k); g+=f'<line x1="{xx}" y1="{T}" x2="{xx}" y2="{B}" stroke="#F3F4F6"/><text x="{xx}" y="{B+30}" text-anchor="middle" font-size="18" fill="#6B7280">{k}</text>'
g+=f'<rect x="{L}" y="{T}" width="{x(20)-L}" height="{y(10000)-T}" fill="#E5484D" opacity=".08"/><text x="{L+12}" y="{y(10000)-14}" font-size="18" font-weight="700" fill="#B5262C">High demand, low difficulty</text>'
off={"dui lawyer":(14,6,"start"),"criminal defense lawyer":(14,-12,"start"),"dui lawyer near me":(14,6,"start"),"expungement lawyer":(14,6,"start"),"dui criminal defense lawyer":(14,8,"start"),"dui lawyer costs":(14,-6,"start"),"criminal defense lawyer price":(14,22,"start"),"drug possession lawyer near me":(14,6,"start"),"federal criminal defense lawyer":(14,6,"start"),"best criminal lawyer near me":(14,-4,"start"),"criminal lawyer near me":(-14,6,"end"),"domestic violence lawyer near me":(-14,6,"end")}
for k,v,kd in pts:
    cx,cy=x(kd),y(v); dx,dy,an=off[k]
    c="#B5262C" if kd<=20 else "#6B7280"
    g+=f'<circle cx="{cx}" cy="{cy}" r="10" fill="{c}" stroke="#fff" stroke-width="2"/><text x="{cx+dx}" y="{cy+dy}" text-anchor="{an}" font-size="17" fill="#111827">{k}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Criminal defense searches: demand vs. difficulty</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Monthly US searches (log scale) against SEO difficulty</text>{g}
<text x="{(L+R)/2}" y="{B+64}" text-anchor="middle" font-size="19" fill="#374151">SEO difficulty (KD)</text>
<text x="40" y="{H-14}" font-size="17" fill="#6B7280">Source: Ubersuggest, US data, November 2026. Red dots: KD 20 or lower.</text></svg>'''
# timeline
stages=[("Arrest","what to do, warrants"),("Bond","bail, jail release"),("Arraignment","first court date"),("Pretrial","motions, diversion"),("Plea or trial","sentencing ranges"),("Record clearing","expungement, sealing")]
W2,H2=1200,520; tl=""
for i,(s,d) in enumerate(stages):
    cx=125+i*190
    tl+=f'<circle cx="{cx}" cy="250" r="34" fill="{"#B5262C" if i in (0,5) else "#E5484D"}"/><text x="{cx}" y="262" text-anchor="middle" font-size="30" font-weight="800" fill="#fff">{i+1}</text>'
    tl+=f'<text x="{cx}" y="330" text-anchor="middle" font-size="24" font-weight="800" fill="#111827">{s}</text><text x="{cx}" y="364" text-anchor="middle" font-size="18" fill="#4B5563">{d}</text>'
svg2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">One page for each stage of a criminal case</text>
<text x="40" y="104" font-size="22" fill="#4B5563">What clients and families search at each point, and the page that should answer it</text>
<line x1="125" y1="250" x2="1075" y2="250" stroke="#F3B4B6" stroke-width="10" stroke-linecap="round"/>{tl}
<rect x="40" y="410" width="1120" height="64" rx="14" fill="#FDECEC"/><text x="600" y="450" text-anchor="middle" font-size="20" fill="#7A1A1E">Stages 1 and 2 win first contact. Stage 6 reaches people who were never your clients.</text></svg>'''
render({"seo-for-criminal-defense-lawyers-demand-vs-difficulty":(svg,W,H),"seo-for-criminal-defense-lawyers-case-stages":(svg2,W2,H2)})
