import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def tiles():
    W,H=1200,780
    rows=[[("consumer reports product reviews",12100,"#0C4A6E"),("amazon product reviews",5400,"#0369A1"),("wirecutter product reviews",4400,"#0284C7")],[("cnet product reviews",2900,"#0EA5E9"),("sephora product reviews",2400,"#38BDF8"),("free product reviews",2400,"#7DD3FC")]]
    x0,y0,TW,TH=40,140,1120,560
    tot=sum(v for r in rows for _,v,_ in r); out="";y=y0
    for r in rows:
        rs=sum(v for _,v,_ in r); h=TH*rs/tot; x=x0
        for k,v,c in r:
            w=TW*v/rs; tc="#FFFFFF" if c in("#0C4A6E","#0369A1","#0284C7") else "#0C4A6E"
            fs=30 if w>300 else 21
            words=k.split(); lines=[];cur=""
            lim=22 if w>300 else 14
            for wd in words:
                if len(cur+" "+wd)>lim and cur: lines.append(cur);cur=wd
                else: cur=(cur+" "+wd).strip()
            lines.append(cur)
            out+=f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" rx="14" fill="{c}"/>'
            nfs=fs+8; lh=(fs-6)*1.2
            block=nfs+len(lines)*lh
            top=y+h/2-block/2
            out+=f'<text x="{x+w/2}" y="{top+nfs*0.85}" text-anchor="middle" font-size="{nfs}" font-weight="800" fill="{tc}">{v:,}</text>'
            for j,l in enumerate(lines): out+=f'<text x="{x+w/2}" y="{top+nfs+8+(j+0.8)*lh}" text-anchor="middle" font-size="{fs-6}" fill="{tc}">{l}</text>'
            x+=w
        y+=h
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#0F172A">Where shoppers go to read reviews</text>
<text x="40" y="104" font-size="22" fill="#475569">US monthly searches, tile area matches volume</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg,W,H
def spectrum():
    W,H=1200,640
    zones=[("Editorial","A writer chose to link","Keep and thank","#0EA5E9"),("Partner","Supplier or sponsor page","Keep, check the page","#38BDF8"),("Qualified","Affiliate or free product","Use sponsored or nofollow","#F59E0B"),("Spam pattern","Paid or automated links","Remove, then disavow if needed","#DC2626")]
    out="";zw=270;x0=40
    for i,(t,s,a,c) in enumerate(zones):
        x=x0+i*(zw+10)
        out+=f'<rect x="{x}" y="200" width="{zw}" height="110" rx="14" fill="{c}"/><text x="{x+zw/2}" y="268" text-anchor="middle" font-size="30" font-weight="800" fill="#FFFFFF">{t}</text>'
        out+=f'<text x="{x+zw/2}" y="365" text-anchor="middle" font-size="19" fill="#334155">{s}</text>'
        out+=f'<path d="M{x+zw/2},385 v40" stroke="#94A3B8" stroke-width="3"/><path d="M{x+zw/2-10},415 l10,12 l10,-12" stroke="#94A3B8" stroke-width="3" fill="none"/>'
        out+=f'<rect x="{x}" y="440" width="{zw}" height="100" rx="14" fill="#F1F5F9" stroke="{c}" stroke-width="4"/>'
        words=a.split();lines=[];cur=""
        for wd in words:
            if len(cur+" "+wd)>20 and cur: lines.append(cur);cur=wd
            else: cur=(cur+" "+wd).strip()
        lines.append(cur)
        for j,l in enumerate(lines): out+=f'<text x="{x+zw/2}" y="{485+j*28-(len(lines)-1)*10}" text-anchor="middle" font-size="22" font-weight="700" fill="#0F172A">{l}</text>'
    out+='<text x="40" y="170" font-size="20" fill="#64748B">Lower risk</text><text x="1160" y="170" text-anchor="end" font-size="20" fill="#64748B">Higher risk</text><path d="M170,162 H1030" stroke="#CBD5E1" stroke-width="3"/>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#0F172A">Sort every backlink, then act</text>
<text x="40" y="104" font-size="22" fill="#475569">From links worth keeping to links worth removing</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Based on Google's spam policies and disavow guidance</text></svg>'''
    return svg,W,H
render({"seo-ecommerce-backlink-review-demand":tiles(),"seo-ecommerce-backlink-link-spectrum":spectrum()})
