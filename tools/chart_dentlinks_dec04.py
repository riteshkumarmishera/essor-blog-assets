import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def div():
    W,H=1200,560
    rows=[("best dentist near me",33100,52),("free dental clinic near me",18100,17)]
    cx=560; out=''
    for i,(k,v,kd) in enumerate(rows):
        y=200+i*150
        wv=(v/33100)*480; wk=(kd/52)*380
        out+=f'<text x="40" y="{y-14}" font-size="26" font-weight="800" fill="#0F172A">{k}</text>'
        out+=f'<rect x="{cx+6}" y="{y}" width="{wv}" height="64" rx="10" fill="#334155"/><text x="{cx+16+wv}" y="{y+43}" font-size="28" font-weight="800" fill="#0F172A">{v:,}</text>'
        out+=f'<rect x="{cx-6-wk}" y="{y}" width="{wk}" height="64" rx="10" fill="#FACC15"/><text x="{cx-16-wk}" y="{y+43}" text-anchor="end" font-size="28" font-weight="800" fill="#713F12">KD {kd}</text>'
    out+=f'<line x1="{cx}" y1="150" x2="{cx}" y2="470" stroke="#94A3B8" stroke-width="2"/>'
    out+=f'<text x="{cx-30}" y="132" text-anchor="end" font-size="20" font-weight="700" fill="#713F12">SEO difficulty</text><text x="{cx+30}" y="132" font-size="20" font-weight="700" fill="#334155">Searches a month (US)</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#0F172A">The community search is far easier to win</text>
<text x="40" y="92" font-size="22" fill="#475569">Two local dental searches, difficulty versus demand</text>{out}
<text x="40" y="{H-24}" font-size="18" fill="#64748B">Source: Ubersuggest, US, December 2026</text></svg>'''
    return svg,W,H
def quad():
    W,H=1200,700
    x0,y0,x1,y1=120,130,1140,610
    mx=(x0+x1)/2; my=(y0+y1)/2
    out=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/><rect x="{mx}" y="{y0}" width="{x1-mx}" height="{my-y0}" fill="#FEF9C3"/><line x1="{mx}" y1="{y0}" x2="{mx}" y2="{y1}" stroke="#94A3B8" stroke-width="2"/><line x1="{x0}" y1="{my}" x2="{x1}" y2="{my}" stroke="#94A3B8" stroke-width="2"/>'
    pts=[("Directory listings",0.18,0.30,"#64748B"),("Dental society listing",0.30,0.55,"#334155"),("Sponsorships",0.40,0.62,"#334155"),("Hygiene school ties",0.62,0.58,"#334155"),("Expert quotes",0.70,0.70,"#334155"),("Community event + news",0.88,0.88,"#CA8A04")]
    for n,ex,lv,c in pts:
        px=x0+ex*(x1-x0); py=y1-lv*(y1-y0)
        out+=f'<circle cx="{px}" cy="{py}" r="14" fill="{c}"/>'+(f'<text x="{px-22}" y="{py+7}" text-anchor="end" font-size="22" font-weight="700" fill="#0F172A">{n}</text>' if ex>0.8 else f'<text x="{px+22}" y="{py+7}" font-size="22" font-weight="700" fill="#0F172A">{n}</text>')
    out=out.replace('x="'+str(x0+0.88*(x1-x0))+'"','x="'+str(x0+0.88*(x1-x0))+'"')
    out+=f'<text x="{(x0+x1)/2}" y="{y1+40}" text-anchor="middle" font-size="22" font-weight="700" fill="#475569">Effort (more work to the right)</text><text transform="rotate(-90 50 {(y0+y1)/2})" x="50" y="{(y0+y1)/2}" text-anchor="middle" font-size="22" font-weight="700" fill="#475569">Local relevance</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#0F172A">Where each dental link tactic lands</text>
<text x="40" y="92" font-size="22" fill="#475569">Our judgment of effort and local relevance, not measured data</text>{out}</svg>'''
    return svg,W,H
render({"link-building-for-dentists-kd-volume":div(),"link-building-for-dentists-tactic-map":quad()})
