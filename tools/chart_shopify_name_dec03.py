import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
import math
def dumbbell():
    W,H=1200,700
    rows=[("shopify business name generator",1900,33100),("shopify 301 redirect",70,480),("how to change shopify store name",320,480),("change shopify domain",50,110)]
    x0,x1=420,1120; lo,hi=math.log10(30),math.log10(50000)
    def X(v): return x0+(math.log10(v)-lo)/(hi-lo)*(x1-x0)
    out=""
    for t in (100,1000,10000):
        out+=f'<path d="M{X(t)},150 V560" stroke="#E2E8F0" stroke-width="2"/><text x="{X(t)}" y="590" text-anchor="middle" font-size="18" fill="#64748B">{t:,}</text>'
    for i,(k,a,b) in enumerate(rows):
        y=205+i*100
        out+=f'<text x="40" y="{y+7}" font-size="22" font-weight="600" fill="#1A2E05">{k}</text>'
        out+=f'<path d="M{X(a)},{y} H{X(b)}" stroke="#A3E635" stroke-width="10" stroke-linecap="round"/>'
        out+=f'<circle cx="{X(a)}" cy="{y}" r="13" fill="#4D7C0F"/><circle cx="{X(b)}" cy="{y}" r="13" fill="#365314"/>'
        out+=f'<text x="{X(a)-22}" y="{y+8}" text-anchor="end" font-size="19" font-weight="700" fill="#4D7C0F">{a:,}</text>'
        if X(b)>1060: out+=f'<text x="{X(b)}" y="{y-24}" text-anchor="middle" font-size="19" font-weight="700" fill="#365314">{b:,}</text>'
        else: out+=f'<text x="{X(b)+22}" y="{y+8}" text-anchor="start" font-size="19" font-weight="700" fill="#365314">{b:,}</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#1A2E05">What store owners search before a rename</text>
<text x="40" y="104" font-size="22" fill="#475569">Lowest and highest US monthly searches over 13 months, log scale</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Source: Ubersuggest, US monthly search volume, December 2026</text></svg>'''
    return svg,W,H
def ruler():
    W,H=1200,600
    x0,x1=80,1120
    def X(d): return x0+d/365*(x1-x0)
    out=f'<rect x="{x0}" y="230" width="{x1-x0}" height="26" rx="13" fill="#BEF264"/><rect x="{x0}" y="230" width="{X(180)-x0}" height="26" rx="13" fill="#84CC16"/>'
    out+=f'<text x="{X(90)}" y="212" text-anchor="middle" font-size="21" fill="#3F6212">Keep every 301 redirect live</text>'
    marks=[(0,"Day 0",["Redirects go live"],"#1A2E05","start"),(180,"Day 180",["Google's minimum","for keeping 301s"],"#365314","middle"),(365,"Day 365",["Keep the old domain","registered at least this long"],"#4D7C0F","end")]
    for d,t,ls,c,an in marks:
        x=X(d)
        out+=f'<circle cx="{x}" cy="243" r="20" fill="{c}" stroke="#FFFFFF" stroke-width="5"/><path d="M{x},268 V310" stroke="{c}" stroke-width="3"/>'
        tx=x-20 if an=="start" else (x+20 if an=="end" else x)
        out+=f'<text x="{tx}" y="350" text-anchor="{an}" font-size="30" font-weight="800" fill="{c}">{t}</text>'
        for j,l in enumerate(ls): out+=f'<text x="{tx}" y="{384+j*28}" text-anchor="{an}" font-size="21" fill="#334155">{l}</text>'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#FFFFFF"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#1A2E05">How long to keep a domain redirect alive</text>
<text x="40" y="104" font-size="22" fill="#475569">Google's guidance for a move to a new domain</text>{out}
<text x="40" y="{H-26}" font-size="18" fill="#64748B">Source: Google Search Console Help, Change of Address tool</text></svg>'''
    return svg,W,H
render({"shopify-store-name-change-seo-impact-search-range":dumbbell(),"shopify-store-name-change-seo-impact-redirect-timeline":ruler()})
