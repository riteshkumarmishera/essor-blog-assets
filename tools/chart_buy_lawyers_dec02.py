import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
R="#B4234F"; RL="#F3C4D2"; DK="#4A0F22"; G="#E5E7EB"
# waffle 10x10 : 74 filled
W,H=1200,860; g=""; s=60; x0=150; y0=190
for i in range(100):
    r,c=divmod(i,10); filled=i<74
    g+=f'<rect x="{x0+c*s}" y="{y0+r*s*0.82}" width="{s-10}" height="{s*0.82-9}" rx="6" fill="{R if filled else G}"/>'
g+=f'<text x="820" y="330" font-size="96" font-weight="900" fill="{R}">74.3%</text><text x="820" y="380" font-size="26" fill="#111827">of 755 link builders</text><text x="820" y="418" font-size="26" fill="#111827">say they buy backlinks</text>'
g+=f'<rect x="820" y="470" width="30" height="30" rx="6" fill="{R}"/><text x="864" y="494" font-size="21" fill="#4B5563">buy links</text><rect x="820" y="516" width="30" height="30" rx="6" fill="{G}"/><text x="864" y="540" font-size="21" fill="#4B5563">do not (about 26 in 100)</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Buying links is common, which is not the same as safe</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Each square is 1 in 100 link builders surveyed</text>{g}
<text x="40" y="{H-26}" font-size="18" fill="#6B7280">Source: Authority Hacker survey of 755 link builders, as reported by Ahrefs</text></svg>'''
# flowchart
W2,H2=1200,860
def box(x,y,w,h,t,fill,col="#fff",fs=22):
    lines=t.split("|"); out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}"/>'
    for i,l in enumerate(lines):
        out+=f'<text x="{x+w/2}" y="{y+h/2+7+(i-(len(lines)-1)/2)*28}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{col}">{l}</text>'
    return out
def arrow(x1,y1,x2,y2,lab="",lx=0,ly=0):
    o=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{DK}" stroke-width="4"/><polygon points="{x2},{y2} {x2-9 if x2!=x1 else x2-9},{y2-14 if y2>y1 else y2+14} {x2+9 if x2==x1 else x2-9},{y2-14 if y2>y1 else y2+14}" fill="{DK}"/>'
    return o
g2=box(430,140,340,90,"Are you paying|for the link?",DK)
g2+=box(90,360,340,90,"Is it tagged sponsored|or nofollow?",R)
g2+=box(770,360,340,90,"Unpaid: earned|through real work",RL,DK)
g2+=box(90,600,340,100,"Yes: advertising,|allowed by Google",RL,DK)
g2+=box(500,600,340,100,"No: likely link spam,|rank or removal risk",R)
g2+=f'<line x1="520" y1="230" x2="300" y2="360" stroke="{DK}" stroke-width="4"/><line x1="680" y1="230" x2="900" y2="360" stroke="{DK}" stroke-width="4"/>'
g2+=f'<line x1="260" y1="450" x2="260" y2="600" stroke="{DK}" stroke-width="4"/><line x1="360" y1="450" x2="620" y2="600" stroke="{DK}" stroke-width="4"/>'
g2+=f'<text x="340" y="280" font-size="22" font-weight="800" fill="{DK}">Yes</text><text x="820" y="280" font-size="22" font-weight="800" fill="{DK}">No</text><text x="280" y="535" font-size="22" font-weight="800" fill="{DK}">Yes</text><text x="520" y="520" font-size="22" font-weight="800" fill="{DK}">No</text>'
svg2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">The paid link test from Google's spam policy</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Paid links are allowed for advertising only when tagged</text>{g2}
<text x="40" y="{H2-26}" font-size="18" fill="#6B7280">Source: Google Search Central, spam policies</text></svg>'''
render({"buy-backlinks-for-lawyers-link-builders-survey":(svg,W,H),"buy-backlinks-for-lawyers-paid-link-test":(svg2,W2,H2)})
