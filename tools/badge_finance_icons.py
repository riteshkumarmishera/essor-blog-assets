def calculator(d, a):
    return f'''<rect x="18" y="8" width="64" height="88" rx="12" fill="{d}"/>
<rect x="27" y="18" width="46" height="22" rx="6" fill="{a}"/>
<circle cx="32" cy="54" r="7" fill="{a}"/>
<circle cx="50" cy="54" r="7" fill="{a}"/>
<circle cx="68" cy="54" r="7" fill="{a}"/>
<circle cx="32" cy="72" r="7" fill="{a}"/>
<circle cx="50" cy="72" r="7" fill="{a}"/>
<circle cx="68" cy="72" r="7" fill="{a}"/>
<circle cx="32" cy="88" r="7" fill="{a}"/>
<circle cx="50" cy="88" r="7" fill="{a}"/>'''

def coin_stack(d, a):
    return f'''<ellipse cx="50" cy="80" rx="38" ry="13" fill="{d}"/>
<rect x="12" y="68" width="76" height="12" fill="{d}"/>
<ellipse cx="50" cy="68" rx="38" ry="13" fill="{a}"/>
<rect x="12" y="52" width="76" height="12" fill="{d}"/>
<ellipse cx="50" cy="52" rx="38" ry="13" fill="{d}"/>
<rect x="12" y="36" width="76" height="12" fill="{d}"/>
<ellipse cx="50" cy="36" rx="38" ry="13" fill="{a}"/>
<ellipse cx="50" cy="36" rx="24" ry="8" fill="none" stroke="{d}" stroke-width="4" opacity=".6"/>'''

def abacus(d, a):
    out = f'<rect x="10" y="8" width="80" height="84" rx="10" fill="none" stroke="{d}" stroke-width="8"/>'
    rows = [28, 50, 72]
    for ry in rows:
        out += f'<rect x="10" y="{ry-3}" width="80" height="6" fill="{d}"/>'
    beads_x = [[26, 42, 58], [34, 50, 74], [26, 50, 66]]
    for ry, bxs in zip(rows, beads_x):
        for bx in bxs:
            out += f'<circle cx="{bx}" cy="{ry}" r="10" fill="{a}"/>'
    return out

def document_chart(d, a):
    return f'''<path d="M20 6 H62 L82 26 V94 H20 Z" fill="{d}"/>
<path d="M62 6 V26 H82" fill="{a}"/>
<rect x="30" y="46" width="42" height="36" rx="4" fill="#FFFFFF" opacity=".9"/>
<rect x="34" y="68" width="7" height="10" fill="{a}"/>
<rect x="45" y="60" width="7" height="18" fill="{a}"/>
<rect x="56" y="52" width="7" height="26" fill="{a}"/>'''

def briefcase(d, a):
    return f'''<rect x="10" y="34" width="80" height="56" rx="10" fill="{d}"/>
<rect x="36" y="18" width="28" height="18" rx="6" fill="none" stroke="{d}" stroke-width="8"/>
<rect x="10" y="48" width="80" height="16" fill="{a}"/>
<rect x="42" y="52" width="16" height="12" rx="3" fill="{d}"/>'''
