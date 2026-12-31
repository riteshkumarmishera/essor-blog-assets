# Run 101 body visuals v2 (PIL only): phone-legible re-renders of the brake page wireframe and
# the GBP address decision tree. Minimum font 36 px on a 1080 px canvas (Gate 4 ruling, A12 F3/F4).
import math, sys
from PIL import Image, ImageDraw, ImageFont
S = 2
F = "/usr/share/fonts/opentype/inter/"
def font(w, size): return ImageFont.truetype(F + {"b": "Inter-Bold.otf", "s": "Inter-SemiBold.otf", "r": "Inter-Regular.otf"}[w], int(size * S))
INK, MUTED, LINE, BG = (17, 24, 39), (75, 85, 99), (209, 213, 219), (255, 255, 255)
BLUE, AMBER, GREEN = (37, 99, 235), (180, 83, 9), (4, 120, 87)
BLUE_L, AMBER_L, GREEN_L = (219, 234, 254), (254, 243, 199), (209, 250, 229)
CRIMSON = (190, 18, 60)

def save(im, out, W, H):
    im.convert("RGB").resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)
def tw(d, s, f): return d.textlength(s, font=f)
def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def wireframe(out):
    W = 1080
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
    X0, X1 = 40, 1040
    TF, SF = font("b", 42), font("r", 36)
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    inner = (X1 - 30 - (X0 + 92) - 40) * S
    def block_h(t, sub):
        return 26 + 52 * len(wrap(probe, t, TF, inner)) + 46 * len(wrap(probe, sub, SF, inner)) + 22
    H = 110 + 76 + 124
    for _, _, _, blocks in groups:
        H += 58 + sum(block_h(t, s) + 16 for t, s in blocks) + 14
    H += 96 + 60
    im = Image.new("RGB", (W*S, H*S), (243, 244, 246)); d = ImageDraw.Draw(im)
    d.text((X0*S, 30*S), "Brake repair page, phone view", font=font("b", 40), fill=INK)
    d.rounded_rectangle([X0*S, 100*S, X1*S, (H-30)*S], radius=28*S, fill=BG, outline=LINE, width=2*S)
    y = 126
    d.text(((X0+36)*S, y*S), "Brake repair in [City]", font=font("b", 48), fill=INK); y += 76
    d.rounded_rectangle([(X0+36)*S, y*S, (X0+400)*S, (y+80)*S], radius=40*S, fill=CRIMSON)
    t = "Tap to call"; f = font("b", 40)
    d.text(((X0+218)*S - tw(d, t, f)/2, (y+16)*S), t, font=f, fill=BG)
    d.text(((X0+430)*S, (y+20)*S), "Open today: [hours]", font=font("s", 36), fill=MUTED); y += 124
    for label, col, light, blocks in groups:
        gy0 = y
        d.text(((X0+92)*S, y*S), label.upper(), font=font("b", 36), fill=col); y += 58
        for t, sub in blocks:
            h = block_h(t, sub)
            d.rounded_rectangle([(X0+92)*S, y*S, (X1-30)*S, (y+h)*S], radius=16*S, fill=light)
            yy = y + 22
            for ln in wrap(d, t, TF, inner):
                d.text(((X0+116)*S, yy*S), ln, font=TF, fill=INK); yy += 52
            yy += 2
            for ln in wrap(d, sub, SF, inner):
                d.text(((X0+116)*S, yy*S), ln, font=SF, fill=MUTED); yy += 46
            y += h + 16
        d.rounded_rectangle([(X0+36)*S, (gy0+6)*S, (X0+56)*S, (y-16)*S], radius=10*S, fill=col)
        y += 14
    d.rounded_rectangle([(X0+36)*S, y*S, (X1-30)*S, (y+84)*S], radius=42*S, fill=INK)
    t = "Book a brake check"; f = font("b", 40)
    d.text((((X0+X1)/2)*S - tw(d, t, f)/2, (y+18)*S), t, font=f, fill=BG)
    save(im, out, W, H)
    return W, H

def box(d, x0, y0, x1, y1, title, sub, fill, edge, tf=40, sf=36):
    d.rounded_rectangle([x0*S, y0*S, x1*S, y1*S], radius=22*S, fill=fill, outline=edge, width=3*S)
    tl = wrap(d, title, font("b", tf), (x1-x0-40)*S)
    sl = wrap(d, sub, font("r", sf), (x1-x0-40)*S) if sub else []
    total = len(tl)*(tf+10) + (8 + len(sl)*(sf+8) if sl else 0)
    y = (y0 + y1)/2 - total/2
    for line in tl:
        d.text(((x0+x1)/2*S - tw(d, line, font("b", tf))/2, y*S), line, font=font("b", tf), fill=INK); y += tf + 10
    if sl:
        y += 8
        for line in sl:
            d.text(((x0+x1)/2*S - tw(d, line, font("r", sf))/2, y*S), line, font=font("r", sf), fill=MUTED); y += sf + 8

def arrow(d, pts, label=None, lpos=None):
    d.line([(x*S, y*S) for x, y in pts], fill=MUTED, width=5*S)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2-y1, x2-x1); L = 22
    d.polygon([(x2*S, y2*S), ((x2 - L*math.cos(a-0.45))*S, (y2 - L*math.sin(a-0.45))*S), ((x2 - L*math.cos(a+0.45))*S, (y2 - L*math.sin(a+0.45))*S)], fill=MUTED)
    if label:
        f = font("b", 36); w = tw(d, label, f)
        d.rounded_rectangle([lpos[0]*S - w/2 - 18*S, (lpos[1]-8)*S, lpos[0]*S + w/2 + 18*S, (lpos[1]+46)*S], radius=24*S, fill=BG, outline=LINE, width=2*S)
        d.text((lpos[0]*S - w/2, lpos[1]*S), label, font=f, fill=INK)

def tree(out):
    W, H = 1080, 1400
    im = Image.new("RGB", (W*S, H*S), BG); d = ImageDraw.Draw(im)
    for i, ln in enumerate(["Should your Google profile", "show your address?"]):
        d.text((40*S, (30 + i*54)*S), ln, font=font("b", 44), fill=INK)
    box(d, 160, 160, 920, 300, "Do customers bring cars to your bays?", None, (243, 244, 246), LINE, tf=42)
    box(d, 30, 450, 530, 700, "Do you also go to customers?", "Pickup, towing or mobile visits", (243, 244, 246), LINE)
    box(d, 580, 450, 1050, 720, "Hide your address", "Set a service area (service-area business)", AMBER_L, AMBER)
    box(d, 30, 900, 500, 1130, "Show your address", "Storefront: drivers come to you", BLUE_L, BLUE)
    box(d, 540, 900, 1050, 1210, "Show your address and add a service area", "Hybrid: bays plus pickup, towing or mobile work", GREEN_L, GREEN)
    arrow(d, [(400, 300), (290, 445)], "Yes", (320, 350))
    arrow(d, [(680, 300), (815, 445)], "No", (770, 350))
    arrow(d, [(220, 700), (240, 895)], "No", (232, 775))
    arrow(d, [(420, 700), (760, 895)], "Yes", (600, 775))
    for i, ln in enumerate(["Based on Google's guidelines for", "representing your business on Google."]):
        d.text((40*S, (1256 + i*48)*S), ln, font=font("r", 36), fill=MUTED)
    save(im, out, W, H)
    return W, H

if __name__ == "__main__":
    outdir = sys.argv[1]
    print("wireframe", wireframe(outdir + "/seo-for-auto-repair-shops-brake-page-wireframe-v2.webp"))
    print("tree", tree(outdir + "/seo-for-auto-repair-shops-profile-address-tree-v2.webp"))
