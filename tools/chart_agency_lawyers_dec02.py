import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def funnel():
    W,H=1200,700
    st=[("Impressions","Search appearances",900,"#A7F3D0"),("Clicks","Visits to your site",780,"#6EE7B7"),("Calls and forms","Contacts from organic search",660,"#34D399"),("Qualified consultations","Booked and screened by intake",540,"#10B981"),("Signed cases","The number that pays the retainer",440,"#047857")]
    out=""; y0=150; rh=82; gap=8
    for i,(a,b,w,c) in enumerate(st):
        y=y0+i*(rh+gap); x=40+(900-w)/2
        tc="#064E3B" if i<3 else "#FFFFFF"
        out+=f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" rx="10" fill="{c}"/>'
        out+=f'<text x="{x+24}" y="{y+36}" font-size="26" font-weight="800" fill="{tc}">{a}</text><text x="{x+24}" y="{y+64}" font-size="20" fill="{tc}">{b}</text>'
    out+=f'<line x1="1010" y1="{y0}" x2="1010" y2="{y0+2*(rh+gap)-gap}" stroke="#9CA3AF" stroke-width="3"/>'
    out+=f'<text x="1030" y="{y0+40}" font-size="20" fill="#4B5563">Most agency</text><text x="1030" y="{y0+66}" font-size="20" fill="#4B5563">reports stop</text><text x="1030" y="{y0+92}" font-size="20" fill="#4B5563">here</text>'
    y2=y0+2*(rh+gap)
    out+=f'<line x1="1010" y1="{y2}" x2="1010" y2="{y2+3*(rh+gap)-gap}" stroke="#047857" stroke-width="3"/>'
    out+=f'<text x="1030" y="{y2+110}" font-size="20" font-weight="700" fill="#047857">Ask for</text><text x="1030" y="{y2+136}" font-size="20" font-weight="700" fill="#047857">these</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Where an SEO report should end</text>
<text x="40" y="104" font-size="22" fill="#4B5563">From search appearance to signed case</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Illustrative stages of a law firm lead funnel, not measured data</text></svg>'''
    return svg,W,H
def treemap():
    W,H=1200,720; X0,Y0,AW,AH=40,130,1120,500
    items=[("seo company for lawyers",2400,"#047857"),("best seo company for lawyers",1600,"#059669"),("seo company for attorneys",1000,"#10B981"),("attorney seo expert",720,"#34D399"),("attorney seo marketing company",590,"#6EE7B7"),("best seo companies for lawyers",590,"#A7F3D0")]
    tot=sum(v for _,v,_ in items); lw=AW*4000/tot; out=""
    def cell(x,y,w,h,k,v,c,dark):
        tc="#FFFFFF" if dark else "#064E3B"
        return f'<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="8" fill="{c}"/><text x="{x+18}" y="{y+36}" font-size="22" font-weight="700" fill="{tc}">{k}</text><text x="{x+18}" y="{y+68}" font-size="26" font-weight="800" fill="{tc}">{v:,}</text>'
    y=Y0
    for k,v,c in items[:2]:
        h=AH*v/4000; out+=cell(X0,y,lw,h,k,v,c,True); y+=h
    y=Y0; rw=AW-lw; rt=sum(v for _,v,_ in items[2:])
    for i,(k,v,c) in enumerate(items[2:]):
        h=AH*v/rt; out+=cell(X0+lw,y,rw,h,k,v,c,i<1); y+=h
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">How lawyers search for an SEO company</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Monthly US searches, block size shows volume</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg,W,H
render({"seo-agency-for-lawyers-report-funnel":funnel(),"seo-agency-for-lawyers-search-demand":treemap()})
