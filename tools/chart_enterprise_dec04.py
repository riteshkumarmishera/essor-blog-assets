import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
def bubble():
    W,H=1200,640
    pts=[("jira alternatives",880,26.72),("salesforce alternatives",480,70.40),("jira alternatives free",260,26.70),("enterprise crm software",170,10.68),("best enterprise crm software",50,42.93)]
    x0,x1,y0,y1=130,1120,520,150
    def X(v): return x0+(x1-x0)*v/1000
    def Y(c): return y0-(y0-y1)*c/80
    out=''
    for t in (0,20,40,60,80):
        out+=f'<line x1="{x0}" y1="{Y(t)}" x2="{x1}" y2="{Y(t)}" stroke="#E4E4E7" stroke-width="2"/><text x="{x0-14}" y="{Y(t)+7}" text-anchor="end" font-size="19" fill="#52525B">${t}</text>'
    for v in (0,250,500,750,1000):
        out+=f'<text x="{X(v)}" y="{y0+34}" text-anchor="middle" font-size="19" fill="#52525B">{v:,}</text>'
    out+=f'<text x="{(x0+x1)/2}" y="{y0+68}" text-anchor="middle" font-size="20" fill="#3F3F46">Monthly US searches</text><text x="30" y="{(y0+y1)/2}" transform="rotate(-90 30 {(y0+y1)/2})" text-anchor="middle" font-size="20" fill="#3F3F46">Cost per click</text>'
    offs={"jira alternatives":(-1,7,"end"),"salesforce alternatives":(1,7,"start"),"jira alternatives free":(1,7,"start"),"enterprise crm software":(1,7,"start"),"best enterprise crm software":(1,7,"start")}
    for n,v,c in pts:
        r=14+v/880*20
        col="#059669" if c>=40 else "#34D399" if c>=20 else "#A7F3D0"
        dx,dy,an=offs[n]
        out+=f'<circle cx="{X(v)}" cy="{Y(c)}" r="{r}" fill="{col}" fill-opacity="0.9" stroke="#065F46" stroke-width="3"/><text x="{X(v)+(r+12)*dx}" y="{Y(c)+dy}" text-anchor="{an}" font-size="20" font-weight="700" fill="#18181B">{n}</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#18181B">Small searches, expensive clicks</text>
<text x="40" y="92" font-size="22" fill="#52525B">Five software buyer searches. Bubble size follows monthly volume.</text>{out}</svg>'''
    return svg,W,H
def matrix():
    W,H=1200,640
    cols=["Product","Security","Pricing","Integrations","Case study"]
    rows=[("End user",[2,0,1,2,1]),("IT and security",[1,2,0,2,0]),("Finance",[0,0,2,0,1]),("Procurement",[0,2,2,0,0]),("Executive sponsor",[1,0,1,0,2])]
    fills={0:"#F4F4F5",1:"#A7F3D0",2:"#059669"}
    tx={0:"#A1A1AA",1:"#064E3B",2:"#FFFFFF"}
    lab={0:"",1:"helps",2:"needs"}
    x0,y0,cw,ch=290,170,164,64
    out=''
    for j,c in enumerate(cols): out+=f'<text x="{x0+j*cw+cw/2-4}" y="{y0-18}" text-anchor="middle" font-size="22" font-weight="800" fill="#18181B">{c}</text>'
    for i,(r,vals) in enumerate(rows):
        y=y0+i*(ch+10)
        out+=f'<text x="{x0-20}" y="{y+ch/2+8}" text-anchor="end" font-size="23" font-weight="700" fill="#18181B">{r}</text>'
        for j,v in enumerate(vals):
            out+=f'<rect x="{x0+j*cw}" y="{y}" width="{cw-8}" height="{ch}" rx="10" fill="{fills[v]}"/><text x="{x0+j*cw+cw/2-4}" y="{y+ch/2+7}" text-anchor="middle" font-size="20" font-weight="700" fill="{tx[v]}">{lab[v]}</text>'
    ly=y0+5*(ch+10)+22
    out+=f'<rect x="{x0}" y="{ly}" width="26" height="26" rx="6" fill="#059669"/><text x="{x0+38}" y="{ly+21}" font-size="20" fill="#3F3F46">Needs this page first</text><rect x="{x0+290}" y="{ly}" width="26" height="26" rx="6" fill="#A7F3D0"/><text x="{x0+328}" y="{ly+21}" font-size="20" fill="#3F3F46">Helpful</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="52" font-size="34" font-weight="800" fill="#18181B">Who reads which page</text>
<text x="40" y="92" font-size="22" fill="#52525B">A suggested emphasis for an enterprise software buying committee</text>{out}
<text x="40" y="{H-12}" font-size="18" fill="#71717A">Illustrative framework, not measured data</text></svg>'''
    return svg,W,H
render({"enterprise-saas-seo-volume-vs-cpc":bubble(),"enterprise-saas-seo-committee-matrix":matrix()})
