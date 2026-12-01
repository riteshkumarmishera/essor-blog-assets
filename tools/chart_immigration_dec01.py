import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
rows=[("immigration lawyer for green card",40500),("immigration lawyer near me",27100),("immigration lawyer office near me",12100),("cost immigration lawyer",8100),("immigration lawyer citizenship",6600),("h1b immigration lawyer",6600),("immigration lawyer for deportation",5400),("u visa immigration lawyer",4400),("immigration lawyer for daca",4400),("asylum lawyer",1300)]
W=1200; top=160; rh=56; H=top+rh*len(rows)+80; L=470; R=1080; mx=45000; g=""
for v in range(0,45001,10000):
    x=L+(v/mx)*(R-L); g+=f'<line x1="{x}" y1="{top-10}" x2="{x}" y2="{top+rh*len(rows)}" stroke="#EEF0F4"/><text x="{x}" y="{top-20}" text-anchor="middle" font-size="17" fill="#6B7280">{v//1000}k</text>'
for i,(k,v) in enumerate(rows):
    y=top+i*rh+rh/2; x=L+(v/mx)*(R-L)
    g+=f'<text x="{L-20}" y="{y+7}" text-anchor="end" font-size="20" fill="#1F2937">{k}</text>'
    g+=f'<line x1="{L}" y1="{y}" x2="{x}" y2="{y}" stroke="#C9B8F2" stroke-width="5" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="13" fill="#6236B5"/>'
    g+=f'<text x="{x+22}" y="{y+7}" font-size="19" font-weight="700" fill="#111827">{v:,}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">What immigration clients search for</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Monthly US searches by phrase, English</text>{g}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
months=["Dec '24","Jan '25","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec '25"]
vals=[14800,40500,33100,27100,22200,22200,18100,14800,12100,12100,12100,9900,18100]
W2,H2=1200,620; L2,R2,T2,B2=110,1140,150,500; mx2=45000
pts=[(L2+i*(R2-L2)/(len(vals)-1), B2-(v/mx2)*(B2-T2)) for i,v in enumerate(vals)]
g2=""
for v in range(0,45001,10000):
    y=B2-(v/mx2)*(B2-T2); g2+=f'<line x1="{L2}" y1="{y}" x2="{R2}" y2="{y}" stroke="#EEF0F4"/><text x="{L2-14}" y="{y+6}" text-anchor="end" font-size="17" fill="#6B7280">{v//1000}k</text>'
area="M"+" L".join(f"{x},{y}" for x,y in pts)+f" L{R2},{B2} L{L2},{B2} Z"
line="M"+" L".join(f"{x},{y}" for x,y in pts)
g2+=f'<path d="{area}" fill="#EDE6FB"/><path d="{line}" fill="none" stroke="#6236B5" stroke-width="5" stroke-linejoin="round"/>'
for i,((x,y),m) in enumerate(zip(pts,months)):
    g2+=f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="#6236B5" stroke-width="4"/><text x="{x}" y="{B2+32}" text-anchor="middle" font-size="16" fill="#374151">{m}</text>'
x,y=pts[1]; g2+=f'<text x="{x+18}" y="{y-6}" font-size="20" font-weight="800" fill="#2E1466">40,500 peak</text>'
x,y=pts[11]; g2+=f'<text x="{x}" y="{y+34}" text-anchor="middle" font-size="18" font-weight="700" fill="#2E1466">9,900</text>'
svg2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Spanish searches move with the news</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Monthly US searches for "abogado de inmigracion"</text>{g2}
<text x="40" y="{H2-28}" font-size="18" fill="#6B7280">Source: Ubersuggest, US Spanish-language monthly search volume, December 2024 to December 2025</text></svg>'''
render({"seo-for-immigration-lawyers-client-searches":(svg,W,H),"seo-for-immigration-lawyers-spanish-demand":(svg2,W2,H2)})
