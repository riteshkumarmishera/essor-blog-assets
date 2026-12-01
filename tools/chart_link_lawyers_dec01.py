import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
I="#3B3FA8"; M="#6C70E0"; L="#D9DAF7"; DK="#1B1D5E"
# Chart 1: butterfly bars, KD left, searches right
rows=[("legal directories",480,60),("online legal directories",170,67),("best legal directories",40,51),("free legal directories",40,61),("top legal directories",30,50)]
W,H=1200,820; cx=600; top=250; rh=84; maxv=480; sc=420/maxv
g=f'<text x="{cx-30}" y="{top-84}" text-anchor="end" font-size="22" font-weight="800" fill="{DK}">SEO difficulty (KD)</text><text x="{cx+30}" y="{top-84}" font-size="22" font-weight="800" fill="{DK}">Monthly US searches</text>'
for i,(k,v,kd) in enumerate(rows):
    y=top+i*rh
    g+=f'<text x="{cx}" y="{y-26}" text-anchor="middle" font-size="21" fill="#111827" font-weight="600">{k}</text>'
    w=kd/100*420
    g+=f'<rect x="{cx-14-w}" y="{y-12}" width="{w}" height="36" rx="6" fill="{M}"/><text x="{cx-24-w}" y="{y+13}" text-anchor="end" font-size="21" font-weight="800" fill="{DK}">{kd}</text>'
    w2=max(8,v*sc)
    g+=f'<rect x="{cx+14}" y="{y-12}" width="{w2}" height="36" rx="6" fill="{I}"/><text x="{cx+24+w2}" y="{y+13}" font-size="21" font-weight="800" fill="{DK}">{v:,}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Directory searches are small and hard to win</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Difficulty on the left, monthly searches on the right</text>{g}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume and SEO difficulty, December 2026</text></svg>'''
# Chart 2: rating grid (editorial)
tactics=[("Existing relationships (bar, alumni, partners)",1,1,1),("Unlinked mentions and broken links",1,1,0),("Community sponsorships",2,2,1),("Local guides and data pages",3,3,0),("Reporter commentary",2,2,1),("Paid directory listings",1,2,2)]
cols=["Effort","Time to first link","Bar-rule check"]
W2,H2=1200,860; x0=640; cs=170
g2=""
for j,c in enumerate(cols):
    g2+=f'<text x="{x0+j*cs+60}" y="170" text-anchor="middle" font-size="20" font-weight="800" fill="{DK}">{c}</text>'
for i,(k,*v) in enumerate(tactics):
    y=240+i*92
    g2+=f'<rect x="30" y="{y-40}" width="1140" height="80" rx="10" fill="{L if i%2==0 else "#FFFFFF"}" opacity=".55"/>'
    g2+=f'<text x="50" y="{y+7}" font-size="21" fill="#111827" font-weight="600">{k}</text>'
    for j,n in enumerate(v):
        for d in range(3):
            fill=I if d<n else "#FFFFFF"
            g2+=f'<circle cx="{x0+j*cs+24+d*36}" cy="{y}" r="13" fill="{fill}" stroke="{I}" stroke-width="3"/>'
svg2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Six ways firms earn links, side by side</text>
<text x="40" y="104" font-size="22" fill="#4B5563">More filled dots means more effort, more time, or more rule checking</text>{g2}
<text x="40" y="{H2-26}" font-size="18" fill="#6B7280">Editorial assessment by Essor Marketing, not measured data</text></svg>'''
render({"link-building-for-lawyers-directory-searches":(svg,W,H),"link-building-for-lawyers-source-comparison":(svg2,W2,H2)})
