def compass(d, a):
    return f'''<circle cx="50" cy="50" r="42" fill="none" stroke="{d}" stroke-width="8"/>
<circle cx="50" cy="50" r="6" fill="{d}"/>
<polygon points="50,18 58,50 50,46 42,50" fill="{a}"/>
<polygon points="50,82 42,50 50,54 58,50" fill="{d}"/>'''

def chat_bubble(d, a):
    return f'''<path d="M12 20 Q12 8 24 8 H76 Q88 8 88 20 V58 Q88 70 76 70 H40 L22 90 L26 70 H24 Q12 70 12 58 Z" fill="{d}"/>
<circle cx="32" cy="38" r="7" fill="{a}"/>
<circle cx="50" cy="38" r="7" fill="{a}"/>
<circle cx="68" cy="38" r="7" fill="{a}"/>'''

def growth_arrow(d, a):
    return f'''<rect x="10" y="66" width="18" height="24" rx="3" fill="{d}"/>
<rect x="36" y="50" width="18" height="40" rx="3" fill="{d}"/>
<rect x="62" y="30" width="18" height="60" rx="3" fill="{a}"/>
<path d="M18 48 L46 24 L64 36 L90 10" stroke="{a}" stroke-width="7" fill="none" stroke-linecap="round"/>
<polygon points="90,10 76,12 88,24" fill="{a}"/>'''
