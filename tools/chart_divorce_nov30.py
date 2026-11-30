import sys; sys.path.insert(0,'.')
from charts38 import render, FONT
tiles=[("child custody lawyer","33,100","KD 10"),("uncontested divorce attorney","33,100","KD 11"),("divorce mediation","22,200","KD 15"),("how much does a divorce cost","8,100","KD 9")]
W,H=1200,560; g=""
for i,(k,v,kd) in enumerate(tiles):
    x=40+i*285
    g+=f'<rect x="{x}" y="150" width="265" height="270" rx="22" fill="#FFF4E0" stroke="#F2A93B" stroke-width="3"/>'
    g+=f'<text x="{x+24}" y="235" font-size="56" font-weight="800" fill="#6B3B0A">{v}</text>'
    g+=f'<text x="{x+24}" y="272" font-size="19" fill="#6B7280">searches a month</text>'
    g+=f'<rect x="{x+24}" y="295" width="92" height="36" rx="18" fill="#2F9E5B"/><text x="{x+70}" y="320" text-anchor="middle" font-size="19" font-weight="700" fill="#fff">{kd}</text>'
    words=k.split(); l1=" ".join(words[:2]); l2=" ".join(words[2:])
    g+=f'<text x="{x+24}" y="372" font-size="22" font-weight="700" fill="#111827">{l1}</text><text x="{x+24}" y="400" font-size="22" font-weight="700" fill="#111827">{l2}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">Four divorce searches that are easier to win</text>
<text x="40" y="104" font-size="22" fill="#4B5563">For comparison, "divorce lawyer near me" has a KD of 50</text>{g}
<text x="40" y="{H-30}" font-size="18" fill="#6B7280">Source: Ubersuggest, US monthly search volume and SEO difficulty (KD, 0 to 100), November 2026</text></svg>'''
ask=["Your name and best contact method","The other spouse's full name","County where you or your spouse live","Type of matter: divorce, custody, support"]
wait=["Reasons for the divorce","Assets, debts and income","Details about the children","Anything you would tell only your lawyer"]
W2,H2=1200,640; c=""
c+=f'<rect x="40" y="140" width="545" height="400" rx="20" fill="#ECF8F0"/><text x="70" y="190" font-size="26" font-weight="800" fill="#1F7A45">Ask on the web form</text>'
c+=f'<rect x="615" y="140" width="545" height="400" rx="20" fill="#FDF0E6"/><text x="645" y="190" font-size="26" font-weight="800" fill="#A04E0E">Wait until the conflict check clears</text>'
for i,s in enumerate(ask):
    y=250+i*72
    c+=f'<circle cx="88" cy="{y-8}" r="18" fill="#2F9E5B"/><path d="M79 {y-8} L86 {y-1} L98 {y-16}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><text x="120" y="{y}" font-size="21" fill="#111827">{s}</text>'
for i,s in enumerate(wait):
    y=250+i*72
    c+=f'<circle cx="663" cy="{y-8}" r="18" fill="#D7821A"/><rect x="654" y="{y-11}" width="18" height="6" rx="3" fill="#fff"/><text x="695" y="{y}" font-size="21" fill="#111827">{s}</text>'
svg2=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" style="{FONT}"><rect width="100%" height="100%" fill="#fff"/>
<text x="40" y="62" font-size="34" font-weight="800" fill="#111827">A divorce intake form that protects both spouses</text>
<text x="40" y="104" font-size="22" fill="#4B5563">Collect what a conflict check needs first, and nothing a prospective client cannot take back</text>{c}
<text x="40" y="{H2-40}" font-size="18" fill="#6B7280">Based on ABA Model Rule 1.18 (duties to prospective clients). Check your state's version.</text></svg>'''
render({"divorce-lawyer-seo-low-difficulty-searches":(svg,W,H),"divorce-lawyer-seo-intake-form-checklist":(svg2,W2,H2)})
