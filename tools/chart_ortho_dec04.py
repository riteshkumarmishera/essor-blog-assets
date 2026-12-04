import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def stack():
    W,H=1200,600
    segs=[("Cost research",78000,"#0E7490","#FFFFFF"),("Invisalign near me",60500,"#22D3EE","#083344"),("Kids orthodontist",16500,"#FBBF24","#451A03"),("Affordability",5300,"#F97316","#FFFFFF"),("Adults",2400,"#94A3B8","#0F172A")]
    tot=sum(s[1] for s in segs); x0,x1=40,1160; y=210; h=110
    out=''; x=x0
    for n,v,c,tc in segs:
        w=(x1-x0)*v/tot
        out+=f'<rect x="{x}" y="{y}" width="{w-3}" height="{h}" fill="{c}"/>'
        if w>150: out+=f'<text x="{x+w/2}" y="{y+65}" text-anchor="middle" font-size="36" font-weight="800" fill="{tc}">{v/tot*100:.0f}%</text>'
        x+=w
    # legend list
    for i,(n,v,c,tc) in enumerate(segs):
        yy=380+i*38
        out+=f'<rect x="40" y="{yy-18}" width="22" height="22" rx="4" fill="{c}"/><text x="76" y="{yy}" font-size="23" font-weight="700" fill="#0F172A">{n}</text><text x="360" y="{yy}" font-size="23" fill="#334155">{v:,} searches a month</text>'
    out+='<text x="700" y="380" font-size="20" fill="#475569">Cost: invisalign cost, braces cost, cost vs braces</text><text x="700" y="410" font-size="20" fill="#475569">Kids: kids and pediatric orthodontist near me</text><text x="700" y="440" font-size="20" fill="#475569">Affordability: low cost, takes Medicaid</text><text x="700" y="470" font-size="20" fill="#475569">Adults: orthodontist near me for adults</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#083344">Most orthodontic searches are about price or aligners</text>
<text x="40" y="92" font-size="22" fill="#475569">Nine searches, {tot:,} combined monthly searches, by what the patient wants</text>
<text x="40" y="190" font-size="20" fill="#64748B">Share of combined monthly searches</text>{out}
<text x="40" y="{H-22}" font-size="18" fill="#64748B">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg,W,H
def tree():
    W,H=1200,640
    out='<rect x="460" y="130" width="280" height="70" rx="14" fill="#0E7490"/><text x="600" y="173" text-anchor="middle" font-size="28" font-weight="800" fill="#FFFFFF">Orthodontics hub</text>'
    kids=[("Braces","metal, ceramic"),("Clear aligners","cost, candidacy, teens"),("Kids","first visit by age 7"),("Adults","discreet options"),("Cost and plans","ranges, insurance")]
    xs=[145,372,600,828,1055]
    out+='<line x1="600" y1="200" x2="600" y2="260" stroke="#94A3B8" stroke-width="3"/><line x1="'+str(xs[0])+'" y1="260" x2="'+str(xs[-1])+'" y2="260" stroke="#94A3B8" stroke-width="3"/>'
    for (n,s),x in zip(kids,xs):
        out+=f'<line x1="{x}" y1="260" x2="{x}" y2="300" stroke="#94A3B8" stroke-width="3"/><rect x="{x-105}" y="300" width="210" height="90" rx="12" fill="#CFFAFE" stroke="#0E7490" stroke-width="3"/><text x="{x}" y="338" text-anchor="middle" font-size="24" font-weight="800" fill="#083344">{n}</text><text x="{x}" y="370" text-anchor="middle" font-size="18" fill="#334155">{s}</text>'
    out+='<rect x="340" y="450" width="260" height="60" rx="30" fill="#FBBF24"/><text x="470" y="488" text-anchor="middle" font-size="22" font-weight="800" fill="#451A03">Book a consultation</text><line x1="340" y1="390" x2="410" y2="450" stroke="#F59E0B" stroke-width="3" stroke-dasharray="6 6"/><line x1="570" y1="390" x2="500" y2="450" stroke="#F59E0B" stroke-width="3" stroke-dasharray="6 6"/><line x1="1055" y1="390" x2="600" y2="470" stroke="#F59E0B" stroke-width="3" stroke-dasharray="6 6"/>'
    out+='<text x="660" y="488" font-size="20" fill="#475569">Every spoke ends in the same next step</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#083344">One hub, five treatment pages</text>
<text x="40" y="92" font-size="22" fill="#475569">A site structure for an orthodontic practice</text>{out}</svg>'''
    return svg,W,H
render({"seo-for-orthodontists-search-goals":stack(),"seo-for-orthodontists-site-tree":tree()})
