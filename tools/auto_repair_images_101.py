# Run 101 body visuals (PIL only): brake page wireframe, radial seasonal clocks, GBP address decision tree.
import math, json, sys
from PIL import Image, ImageDraw, ImageFont
S = 2
F = "/usr/share/fonts/opentype/inter/"
def font(w, size): return ImageFont.truetype(F + {"b": "Inter-Bold.otf", "s": "Inter-SemiBold.otf", "r": "Inter-Regular.otf"}[w], int(size * S))
INK, MUTED, LINE, BG = (17, 24, 39), (75, 85, 99), (209, 213, 219), (255, 255, 255)
BLUE, AMBER, GREEN = (37, 99, 235), (217, 119, 6), (5, 150, 105)
BLUE_L, AMBER_L, GREEN_L = (219, 234, 254), (254, 243, 199), (209, 250, 229)
CRIMSON = (190, 18, 60)

def save(im, out, w, h):
    im.convert("RGB").resize((w, h), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)

def text_w(d, s, f): return d.textlength(s, font=f)

def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(d, t, f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

# ---------- 1. wireframe ----------
def wireframe(out):
    W, H = 1080, 1530
    im = Image.new("RGB", (W*S, H*S), (243, 244, 246)); d = ImageDraw.Draw(im)
    X0, X1 = 70, 1010
    d.text((X0*S, 34*S), "Brake repair page, phone view (illustrative)", font=font("b", 34), fill=INK)
    # page card
    d.rounded_rectangle([X0*S, 96*S, X1*S, 1480*S], radius=28*S, fill=BG, outline=LINE, width=2*S)
    y = 120
    d.text(((X0+40)*S, y*S), "Brake repair in [City]", font=font("b", 40), fill=INK); y += 64
    # call bar
    d.rounded_rectangle([(X0+40)*S, y*S, (X0+430)*S, (y+64)*S], radius=32*S, fill=CRIMSON)
    d.text(((X0+80)*S, (y+14)*S), "Tap to call", font=font("b", 30), fill=BG)
    d.text(((X0+460)*S, (y+16)*S), "Open today: [hours]", font=font("s", 28), fill=MUTED); y += 96
    groups = [
        ("Can you fix it?", BLUE, BLUE_L, [
            ("Symptoms in drivers' words", "Grinding, squealing, soft pedal, pulling"),
            ("Vehicles serviced", "Makes and years; hybrids, European cars"),
            ("What the brake job includes", "Pads, rotors, calipers, master cylinder")]),
        ("What will it cost?", AMBER, AMBER_L, [
            ("Price range and what moves it", "$[low] to $[high]; parts grade, rotors"),
            ("Diagnostic fee policy", "What it covers; credited if approved?")]),
        ("Can I trust you?", GREEN, GREEN_L, [
            ("Repair warranty and certifications", "Miles, months; ASE or AAA if held"),
            ("Reviews that mention brakes", "The job and the car, in their words")]),
    ]
    for label, col, light, blocks in groups:
        gy0 = y
        d.text(((X0+76)*S, y*S), label.upper(), font=font("b", 26), fill=col); y += 44
        for t, sub in blocks:
            d.rounded_rectangle([(X0+76)*S, y*S, (X1-40)*S, (y+116)*S], radius=16*S, fill=light)
            d.text(((X0+104)*S, (y+18)*S), t, font=font("b", 33), fill=INK)
            d.text(((X0+104)*S, (y+66)*S), sub, font=font("r", 28), fill=MUTED)
            y += 132
        d.rounded_rectangle([(X0+40)*S, (gy0+4)*S, (X0+56)*S, (y-16)*S], radius=8*S, fill=col)
        y += 10
    d.rounded_rectangle([(X0+40)*S, y*S, (X1-40)*S, (y+76)*S], radius=38*S, fill=INK)
    t = "Book a brake check"; f = font("b", 32)
    d.text((((X0+X1)/2)*S - text_w(d, t, f)/2, (y+18)*S), t, font=f, fill=BG)
    save(im, out, W, H)

# ---------- 2. radial seasonal clocks ----------
MONTHS = ["202511","202512","202601","202602","202603","202604","202605","202606","202607","202608","202609","202610"]
ABBR = {"01":"Jan","02":"Feb","03":"Mar","04":"Apr","05":"May","06":"Jun","07":"Jul","08":"Aug","09":"Sep","10":"Oct","11":"Nov","12":"Dec"}
def radial(out, series_path):
    data = json.load(open(series_path))
    rows = [("car ac repair near me", CRIMSON, "Peak: 135,000 in June and July", "Low: 27,100 in January"),
            ("brake pad replacement cost", BLUE, "Peak: 135,000 in March", "Low: 33,100 in July and September"),
            ("check engine light diagnostic near me", GREEN, "Peak: 1,900 in October", "Low: 390 in November 2025")]
    W, H = 1080, 1640
    im = Image.new("RGB", (W*S, H*S), BG); d = ImageDraw.Draw(im)
    d.text((60*S, 40*S), "Three repairs, three busy seasons", font=font("b", 42), fill=INK)
    d.text((60*S, 100*S), "US monthly searches, Nov 2025 to Oct 2026. Each chart has its own scale.", font=font("r", 28), fill=MUTED)
    top = 170
    for i, (term, col, peak, low) in enumerate(rows):
        vals = data[term]["monthly"]; v = [vals[m] for m in MONTHS]; mx = max(v)
        cy = top + i*470 + 225; cx = 290; r0, r1 = 46, 182
        d.line([(60*S, (top + i*470 - 10)*S), ((W-60)*S, (top + i*470 - 10)*S)], fill=LINE, width=2*S) if i else None
        d.ellipse([(cx-r1)*S, (cy-r1)*S, (cx+r1)*S, (cy+r1)*S], outline=(229, 231, 235), width=2*S)
        d.ellipse([(cx-(r0+r1)/2)*S, (cy-(r0+r1)/2)*S, (cx+(r0+r1)/2)*S, (cy+(r0+r1)/2)*S], outline=(229, 231, 235), width=2*S)
        for j, m in enumerate(MONTHS):
            mon = int(m[4:]); ang = math.radians((mon - 1) * 30 - 90)   # Jan at top, clockwise
            half = math.radians(12)
            rr = r0 + (r1 - r0) * v[j] / mx
            pts = [(cx + r0*math.cos(ang-half), cy + r0*math.sin(ang-half))]
            pts += [(cx + rr*math.cos(ang-half + 2*half*t/10), cy + rr*math.sin(ang-half + 2*half*t/10)) for t in range(11)]
            pts += [(cx + r0*math.cos(ang+half), cy + r0*math.sin(ang+half))]
            fill = col if v[j] == mx else tuple(int(c + (255 - c) * 0.55) for c in col)
            if v[j] == min(v): fill = (156, 163, 175)
            d.polygon([(x*S, y*S) for x, y in pts], fill=fill)
            lf = font("s", 24); lab = ABBR[m[4:]]
            lx, ly = cx + (r1 + 30)*math.cos(ang), cy + (r1 + 30)*math.sin(ang)
            d.text((lx*S - text_w(d, lab, lf)/2, ly*S - 13*S), lab, font=lf, fill=MUTED)
        tx = 545; ty = cy - 120
        for line in wrap(d, term, font("b", 36), 460):
            d.text((tx*S, ty*S), line, font=font("b", 36), fill=INK); ty += 48
        ty += 14
        d.rounded_rectangle([tx*S, (ty+6)*S, (tx+22)*S, (ty+28)*S], radius=4*S, fill=col)
        d.text(((tx+36)*S, ty*S), peak, font=font("s", 28), fill=INK); ty += 46
        d.rounded_rectangle([tx*S, (ty+6)*S, (tx+22)*S, (ty+28)*S], radius=4*S, fill=(156, 163, 175))
        d.text(((tx+36)*S, ty*S), low, font=font("s", 28), fill=INK)
    d.text((60*S, (H-56)*S), "Source: Ubersuggest, US monthly search volume, pulled December 31, 2026.", font=font("r", 24), fill=MUTED)
    save(im, out, W, H)

# ---------- 3. decision tree ----------
def box(d, x0, y0, x1, y1, title, sub, fill, edge, tf=34, sf=27):
    d.rounded_rectangle([x0*S, y0*S, x1*S, y1*S], radius=20*S, fill=fill, outline=edge, width=3*S)
    y = y0 + 22
    for line in wrap(d, title, font("b", tf), (x1-x0-48)*S):
        d.text(((x0+x1)/2*S - text_w(d, line, font("b", tf))/2, y*S), line, font=font("b", tf), fill=INK); y += tf + 10
    if sub:
        y += 4
        for line in wrap(d, sub, font("r", sf), (x1-x0-48)*S):
            d.text(((x0+x1)/2*S - text_w(d, line, font("r", sf))/2, y*S), line, font=font("r", sf), fill=MUTED); y += sf + 9

def arrow(d, pts, label=None, lpos=None):
    d.line([(x*S, y*S) for x, y in pts], fill=MUTED, width=4*S, joint="curve")
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2-y1, x2-x1); L = 18
    d.polygon([(x2*S, y2*S), ((x2 - L*math.cos(a-0.45))*S, (y2 - L*math.sin(a-0.45))*S), ((x2 - L*math.cos(a+0.45))*S, (y2 - L*math.sin(a+0.45))*S)], fill=MUTED)
    if label:
        f = font("b", 28); w = text_w(d, label, f)
        d.rounded_rectangle([lpos[0]*S - w/2 - 14*S, (lpos[1]-6)*S, lpos[0]*S + w/2 + 14*S, (lpos[1]+38)*S], radius=18*S, fill=BG, outline=LINE, width=2*S)
        d.text((lpos[0]*S - w/2, lpos[1]*S), label, font=f, fill=INK)

def tree(out):
    W, H = 1080, 1100
    im = Image.new("RGB", (W*S, H*S), BG); d = ImageDraw.Draw(im)
    d.text((60*S, 40*S), "Should your Google profile show your address?", font=font("b", 38), fill=INK)
    box(d, 240, 120, 840, 250, "Do customers bring cars to your bays?", None, (243, 244, 246), LINE, tf=36)
    box(d, 60, 400, 560, 590, "Do you also go to customers?", "Pickup, towing or mobile visits", (243, 244, 246), LINE)
    box(d, 640, 400, 1020, 570, "Hide your address", "Set a service area instead (service-area business)", AMBER_L, AMBER)
    box(d, 20, 780, 500, 920, "Show your address", "Storefront: drivers come to you", BLUE_L, BLUE)
    box(d, 560, 780, 1060, 990, "Show your address and add a service area", "Hybrid: bays plus pickup, towing or mobile work", GREEN_L, GREEN)
    arrow(d, [(420, 250), (310, 395)], "Yes", (350, 300))
    arrow(d, [(660, 250), (830, 395)], "No", (760, 300))
    arrow(d, [(230, 590), (250, 775)], "No", (235, 660))
    arrow(d, [(420, 590), (760, 775)], "Yes", (600, 660))
    d.text((60*S, (H-60)*S), "Based on Google's guidelines for representing your business on Google.", font=font("r", 24), fill=MUTED)
    save(im, out, W, H)

if __name__ == "__main__":
    outdir, series = sys.argv[1], sys.argv[2]
    wireframe(outdir + "/seo-for-auto-repair-shops-brake-page-wireframe.webp")
    radial(outdir + "/seo-for-auto-repair-shops-seasonal-clocks.webp", series)
    tree(outdir + "/seo-for-auto-repair-shops-profile-address-tree.webp")
