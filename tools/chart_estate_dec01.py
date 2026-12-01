import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
rows=[("estate planning attorney near me",49500,"p"),("revocable living trust lawyer",14800,"p"),("will vs living trust",12100,"p"),("probate lawyer near me",9900,"b"),("cost for probate lawyer",8100,"b"),("living trust attorney near me",6600,"p"),("power of attorney near me",5400,"p"),("estate planning attorney cost",3600,"p")]
W,H=1200,760; L,B,T=90,560,150; bw=92; gap=(1100-L-bw*len(rows))/(len(rows)-1); mx=50000; g=""
for v in [0,10000,20000,30000,40000,50000]:
    y=B-(v/mx)*(B-T); g+=f'<line x1="{L}" y1="{y}" x2="1140" y2="{y}" stroke="#EEF0F4"/><text x="{L-12}" y="{y+7}" text-anchor="end" font-size="18" fill="#6B7280">{v//1000}k</text>'
for i,(k,v,c) in enumerate(rows):
    x=L+20+i*(bw+gap); h=(v/mx)*(B-T); col="#2C44B8" if c=="p" else "#F5A524"
    g+=f'<rect x="{x}" y="{B-h}" width="{bw}" height="{h}" rx="8" fill="{col}"/><text x="{x+bw/2}" y="{B-h-10}" text-anchor="middle" font-size="19" font-weight="700" fill="#111827">{v:,}</text>'
    words=k.split(); lines=[" ".join(words[j:j+2]) for j in range(0,len(words),2)]
    for li,ln in enumerate(lines): g+=f'<text x="{x+bw/2}" y="{B+30+li*22}" text-anchor="middle" font-size="16" fill="#374151">{ln}</text>'
leg=f'<rect x="760" y="80" width="22" height="22" rx="4" fill="#2C44B8"/><text x="792" y="98" font-size="19" fill="#111827">Planning</text><rect x="900" y="80" width="22" height="22" rx="4" fill="#F5A524"/><text x="932" y="98" font-size="19" fill="#111827">After a death (probate)</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Estate searches that lead to a hire</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Monthly US searches by phrase</text>{leg}{g}
<text x="40" y="{H-24}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
W2,H2=1200,560
def bar(y,label,pct,col):
    w=pct/100*700
    return f'<text x="60" y="{y+34}" font-size="24" font-weight="700" fill="#111827">{label}</text><rect x="200" y="{y}" width="700" height="50" rx="12" fill="#EEF1FB"/><rect x="200" y="{y}" width="{w}" height="50" rx="12" fill="{col}"/><text x="{215+w}" y="{y+35}" font-size="26" font-weight="800" fill="#111827">{pct}%</text>'
s=bar(170,"2022",33,"#9AA8E8")+bar(250,"2025",24,"#2C44B8")
tiles=f'''<rect x="60" y="350" width="520" height="140" rx="18" fill="#FFF4E0"/><text x="90" y="420" font-size="54" font-weight="800" fill="#8A5A00">43%</text><text x="240" y="405" font-size="20" fill="#374151">of people without a will say they</text><text x="240" y="432" font-size="20" fill="#374151">"just haven't gotten around to it"</text>
<rect x="620" y="350" width="520" height="140" rx="18" fill="#EEF1FB"/><text x="650" y="420" font-size="54" font-weight="800" fill="#2C44B8">13%</text><text x="800" y="405" font-size="20" fill="#374151">report having</text><text x="800" y="432" font-size="20" fill="#374151">a living trust</text>'''
svg2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Fewer Americans have a will than in 2022</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Share of US adults with a will, and why the rest delay</text>{s}{tiles}
<text x="40" y="{H2-28}" font-size="18" fill="#6B7280">Source: Caring.com 2025 Wills and Estate Planning Study (YouGov, 2,500+ US adults, January 2025)</text></svg>'''
render({"seo-for-estate-planning-lawyers-hiring-searches":(svg,W,H),"seo-for-estate-planning-lawyers-will-gap":(svg2,W2,H2)})
