import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def split():
    W,H=1200,640
    cost=165000+22200+12100+9900; near=110000; tot=cost+near
    x0,x1=40,1160; wc=(x1-x0)*cost/tot
    out=f'<rect x="{x0}" y="210" width="{wc}" height="120" rx="16" fill="#92400E"/><rect x="{x0+wc+6}" y="210" width="{x1-x0-wc-6}" height="120" rx="16" fill="#F59E0B"/>'
    out+=f'<text x="{x0+wc/2}" y="285" text-anchor="middle" font-size="52" font-weight="800" fill="#FFFFFF">{cost/tot*100:.0f}%</text><text x="{x0+wc+6+(x1-x0-wc-6)/2}" y="285" text-anchor="middle" font-size="52" font-weight="800" fill="#3B1A06">{near/tot*100:.0f}%</text>'
    out+=f'<text x="{x0}" y="372" font-size="26" font-weight="800" fill="#92400E">Cost research: {cost:,} searches a month</text>'
    for j,t in enumerate(['"dental implants cost" 165,000','"how much dental implants cost" 22,200','"dental implants cost for full mouth" 12,100','"whole mouth dental implants cost" 9,900']): out+=f'<text x="{x0}" y="{410+j*30}" font-size="21" fill="#334155">{t}</text>'
    out+=f'<text x="720" y="372" font-size="26" font-weight="800" fill="#B45309">Find a dentist: {near:,} a month</text><text x="720" y="410" font-size="21" fill="#334155">"implants dentist near me" 110,000</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#3B1A06">Most implant searches start with price</text>
<text x="40" y="104" font-size="22" fill="#475569">Five implant searches by US monthly volume, split by intent</text>
<text x="40" y="150" font-size="20" fill="#64748B">Share of combined monthly searches</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg,W,H
def card():
    W,H=1200,700
    out='<rect x="40" y="140" width="520" height="470" rx="20" fill="#FFF7ED" stroke="#92400E" stroke-width="4"/>'
    out+='<text x="70" y="190" font-size="22" font-weight="700" fill="#92400E">PRIMARY CATEGORY</text><rect x="70" y="210" width="460" height="64" rx="32" fill="#92400E"/><text x="300" y="253" text-anchor="middle" font-size="30" font-weight="800" fill="#FFFFFF">Dentist</text>'
    out+='<text x="70" y="330" font-size="22" font-weight="700" fill="#B45309">ADD ONLY IF YOU OFFER THEM</text>'
    for i,t in enumerate(["Cosmetic dentist","Emergency dental service","Dental implants provider","Teeth whitening service","Pediatric dentist"]):
        y=350+i*50; out+=f'<rect x="70" y="{y}" width="460" height="42" rx="21" fill="#FDE68A"/><text x="300" y="{y+29}" text-anchor="middle" font-size="22" font-weight="600" fill="#3B1A06">{t}</text>'
    out+='<text x="620" y="190" font-size="26" font-weight="800" fill="#3B1A06">How to pick</text>'
    notes=["Start with the category that describes the whole practice. For most general practices that is Dentist.","Add a secondary only for a service patients can book on its own.","Confirm each name in the live category picker. Google changes the list.","Revisit the list when you add or drop a service."]
    y=235
    for n in notes:
        words=n.split();lines=[];cur=""
        for w in words:
            if len(cur+" "+w)>40 and cur: lines.append(cur);cur=w
            else: cur=(cur+" "+w).strip()
        lines.append(cur)
        out+=f'<circle cx="634" cy="{y-7}" r="8" fill="#F59E0B"/>'
        for j,l in enumerate(lines): out+=f'<text x="660" y="{y+j*30}" font-size="22" fill="#334155">{l}</text>'
        y+=len(lines)*30+34
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#3B1A06">A dental Google Business Profile, category by category</text>
<text x="40" y="104" font-size="22" fill="#475569">One primary, then secondaries that match real services</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Category names as listed in dental GBP guides; confirm in the live picker</text></svg>'''
    return svg,W,H
render({"seo-for-dentists-intent-split":split(),"seo-for-dentists-gbp-categories":card()})
