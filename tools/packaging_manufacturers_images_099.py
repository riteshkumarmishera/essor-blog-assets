# Run 099 (seo-for-packaging-manufacturers): featured image + 3 body visuals, PIL only.
import math, random, sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SLUG = "seo-for-packaging-manufacturers"
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s):
    return ImageFont.truetype(FD + {"b": "Inter-Bold.otf", "s": "Inter-SemiBold.otf", "r": "Inter-Regular.otf", "m": "Inter-Medium.otf"}[w], s)

NAVY = (30, 27, 75)
INK = (51, 51, 77)
MUTED = (110, 110, 135)
PURPLE = (109, 40, 217)
PURPLE_L = (237, 233, 254)
AMBER = (245, 158, 11)
GRID = (226, 226, 236)

def save(im, name):
    p = os.path.join(OUT, name)
    im.save(p, "WEBP", quality=90, method=6)
    return p

# ---------------- Featured (badge cluster, no text) ----------------
W, H, S = 1536, 864, 2
BG1, BG2 = (139, 61, 240), (88, 28, 175)       # saturated violet
DARK, ACC, ACC2 = (46, 16, 101), (245, 158, 11), (252, 211, 77)

def P(pts, k, ox, oy):
    return [(ox + x * k, oy + y * k) for x, y in pts]

def icon_box(d, k, ox, oy):
    # open shipping box, three-quarter view, flaps up
    d.polygon(P([(14, 44), (50, 58), (50, 96), (14, 82)], k, ox, oy), fill=DARK)      # left face
    d.polygon(P([(50, 58), (86, 44), (86, 82), (50, 96)], k, ox, oy), fill=ACC)        # right face
    d.polygon(P([(14, 44), (50, 30), (86, 44), (50, 58)], k, ox, oy), fill=(120, 70, 200))  # inside
    d.polygon(P([(14, 44), (0, 26), (36, 12), (50, 30)], k, ox, oy), fill=DARK)        # back-left flap
    d.polygon(P([(86, 44), (100, 26), (64, 12), (50, 30)], k, ox, oy), fill=ACC)       # back-right flap
    d.polygon(P([(50, 58), (36, 76), (0, 62), (14, 44)], k, ox, oy), fill=(70, 30, 140))  # front-left flap down
    d.polygon(P([(50, 58), (64, 76), (100, 62), (86, 44)], k, ox, oy), fill=ACC2)      # front-right flap down

def icon_pouch(d, k, ox, oy):
    # stand-up pouch: tapered body, top seal with zipper and tear notches, round window, bottom gusset
    d.polygon(P([(24, 10), (76, 10), (84, 86), (16, 86)], k, ox, oy), fill=DARK)
    d.rounded_rectangle([ox+22*k, oy+4*k, ox+78*k, oy+16*k], radius=3*k, fill=DARK)
    d.rectangle([ox+23*k, oy+22*k, ox+77*k, oy+28*k], fill=ACC)                      # zipper band
    d.polygon(P([(22, 7), (28, 10), (22, 13)], k, ox, oy), fill=(255, 255, 255))     # tear notches
    d.polygon(P([(78, 7), (72, 10), (78, 13)], k, ox, oy), fill=(255, 255, 255))
    d.ellipse([ox+34*k, oy+40*k, ox+66*k, oy+72*k], fill=ACC)                        # window
    d.ellipse([ox+42*k, oy+48*k, ox+58*k, oy+64*k], fill=ACC2)
    d.polygon(P([(16, 86), (84, 86), (90, 98), (10, 98)], k, ox, oy), fill=(70, 30, 140))  # gusset base

def icon_stack(d, k, ox, oy):
    # three stacked cartons on a pallet
    def cube(x, y, s, c1, c2, c3):
        d.polygon(P([(x, y + s*0.3), (x + s/2, y + s*0.55), (x + s/2, y + s*1.15), (x, y + s*0.9)], k, ox, oy), fill=c1)
        d.polygon(P([(x + s/2, y + s*0.55), (x + s, y + s*0.3), (x + s, y + s*0.9), (x + s/2, y + s*1.15)], k, ox, oy), fill=c2)
        d.polygon(P([(x, y + s*0.3), (x + s/2, y + s*0.05), (x + s, y + s*0.3), (x + s/2, y + s*0.55)], k, ox, oy), fill=c3)
    cube(4, 40, 46, DARK, ACC, ACC2)
    cube(50, 40, 46, DARK, ACC, ACC2)
    cube(27, 6, 46, DARK, ACC, ACC2)
    d.rounded_rectangle([ox+2*k, oy+90*k, ox+98*k, oy+97*k], radius=2*k, fill=DARK)   # pallet deck

def badge(icon_fn, rot):
    B = 310 * S
    im = Image.new("RGBA", (B, B), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, B - 1, B - 1], radius=int(B * 0.22), fill=(255, 255, 255, 255))
    isz = B * 0.65
    icon_fn(d, isz / 100, (B - isz) / 2, (B - isz) / 2 - isz * 0.02)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def featured():
    random.seed(99)
    base = Image.new("RGB", (W * S // 4, H * S // 4))
    px = base.load()
    for y in range(base.height):
        for x in range(base.width):
            t = x / base.width * 0.55 + y / base.height * 0.45
            px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
    base = base.resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
    blobs = Image.new("RGBA", base.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(blobs)
    bd.ellipse([1000*S, -300*S, 1700*S, 380*S], fill=(255, 255, 255, 40))
    bd.ellipse([-260*S, 480*S, 460*S, 1180*S], fill=(255, 255, 255, 34))
    base = Image.alpha_composite(base, blobs)
    dd = ImageDraw.Draw(base)
    n = 0
    while n < 42:
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 150 < x < 1390 and 110 < y < 770:
            continue
        n += 1
        r = random.choice([4, 5, 6, 7]) * S
        c = random.choice([(255, 255, 255), ACC2, (221, 214, 254)])
        dd.ellipse([x*S - r, y*S - r, x*S + r, y*S + r], fill=c)
    specs = [(icon_box, -7, 240, 300, 2), (icon_pouch, 6, 600, 175, 1), (icon_stack, 8, 950, 320, 3)]
    for fn, rot, left, top, z in sorted(specs, key=lambda s: s[4]):
        b = badge(fn, rot)
        pad = 90 * S
        sh = Image.new("RGBA", (b.width + 2 * pad, b.height + 2 * pad), (0, 0, 0, 0))
        sh.paste((0, 0, 0, 90), (pad, pad), mask=b.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(26 * S))
        cx, cy = (left + 155) * S, (top + 155) * S
        base.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2 + 28 * S)))
        base.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))
    im = base.convert("RGB").resize((W, H), Image.LANCZOS)
    return save(im, f"{SLUG}-featured.webp")

# ---------------- V1 run-size ladder ----------------
def ctext(d, xy, s, font, fill, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)

def ladder():
    w, h = 1080, 1350
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, (60, 70), "Which order size does each", F("b", 50), NAVY)
    ctext(d, (60, 132), "search bring in?", F("b", 50), NAVY)
    ctext(d, (60, 205), "One example search per rung, US monthly searches", F("r", 27), MUTED)
    rungs = [
        ("SHORT RUN", "custom boxes", "no minimum", "90", "Page: sample kit or stock sizes", (196, 181, 253)),
        ("MID RUN", "custom mailer", "boxes", "2,400", "Page: format page", (139, 92, 246)),
        ("BULK AND CONTRACT", "cardboard packaging", "manufacturers", "880", "Page: plant and capability page", (91, 33, 182)),
    ]
    step_w, step_h = 600, 300
    x0s = [60, 210, 380]
    y0s = [1000, 690, 380]
    for i, (lab, s1, s2, vol, page, col) in enumerate(rungs):
        x, y = x0s[i], y0s[i]
        d.rounded_rectangle([x, y, x + step_w + 40, y + step_h - 30], radius=26, fill=col)
        tc = NAVY if i == 0 else (255, 255, 255)
        sub = (76, 29, 149) if i == 0 else (237, 233, 254)
        ctext(d, (x + 34, y + 30), lab, F("b", 26), sub)
        ctext(d, (x + 34, y + 72), f"\u201c{s1}", F("s", 34), tc)
        ctext(d, (x + 34, y + 116), f"{s2}\u201d", F("s", 34), tc)
        ctext(d, (x + step_w + 10, y + 120), vol, F("b", 72), tc, anchor="rs")
        d.line([(x + 34, y + 176), (x + step_w + 10, y + 176)], fill=sub, width=2)
        ctext(d, (x + 34, y + 196), page, F("m", 27), tc)
    # upward arrow on the left
    d.line([(70, 960), (70, 420)], fill=AMBER, width=10)
    d.polygon([(48, 430), (92, 430), (70, 380)], fill=AMBER)
    ctext(d, (60, 1300), "Source: Ubersuggest, US monthly search volume, December 2026.", F("r", 24), MUTED)
    ctext(d, (110, 330), "Larger runs", F("s", 26), (180, 110, 0))
    return save(im, f"{SLUG}-run-size-ladder.webp")

# ---------------- V3 horizontal lollipop ----------------
def lollipop():
    w, h = 1600, 900
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, (70, 60), "Buyers search by packaging format", F("b", 48), NAVY)
    ctext(d, (70, 125), "US monthly searches, six format and supplier terms", F("r", 28), MUTED)
    data = [("custom mailer boxes", 2400), ("custom rigid boxes", 1900), ("cardboard packaging manufacturers", 880),
            ("folding cartons manufacturers", 590), ("custom stand up pouches", 480), ("flexible packaging manufacturers", 320)]
    x0, x1 = 640, 1440
    top, gap = 230, 100
    vmax = 2500
    for t in (0, 500, 1000, 1500, 2000, 2500):
        x = x0 + (x1 - x0) * t / vmax
        d.line([(x, top - 30), (x, top + gap * 5 + 30)], fill=GRID, width=2)
        ctext(d, (x, top + gap * 5 + 45), f"{t:,}", F("r", 22), MUTED, anchor="ma")
    for i, (lab, v) in enumerate(data):
        y = top + i * gap
        ctext(d, (x0 - 30, y), lab, F("s", 30), INK, anchor="rm")
        xe = x0 + (x1 - x0) * v / vmax
        d.line([(x0, y), (xe, y)], fill=(167, 139, 250), width=8)
        d.ellipse([xe - 20, y - 20, xe + 20, y + 20], fill=PURPLE)
        ctext(d, (xe + 34, y), f"{v:,}", F("b", 30), NAVY, anchor="lm")
    ctext(d, (70, 855), "Source: Ubersuggest, US monthly search volume, December 2026. Folding cartons and flexible packaging terms swing month to month.", F("r", 22), MUTED)
    return save(im, f"{SLUG}-format-searches.webp")

# ---------------- V2 decision grid ----------------
def grid():
    w, h = 1600, 1000
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    ctext(d, (70, 60), "Does this format and use earn its own page?", F("b", 46), NAVY)
    ctext(d, (70, 122), "Illustrative grid. Real demand and different specs or compliance decide each cell.", F("r", 27), MUTED)
    cols = ["Food", "Cosmetics", "Supplements", "Eco claim"]
    rows = ["Mailer box", "Rigid box", "Folding carton", "Stand-up pouch"]
    OWN, SEC, SKIP = "Own page", "Section", "Skip"
    cells = [[SEC, SEC, SKIP, OWN],
             [SKIP, OWN, SEC, SEC],
             [OWN, SEC, OWN, SEC],
             [OWN, SKIP, SEC, OWN]]
    style = {OWN: (91, 33, 182, (255, 255, 255)), SEC: (196, 181, 253, NAVY), SKIP: (243, 244, 246, MUTED)}
    gx, gy, cw, ch = 400, 260, 280, 135
    for j, c in enumerate(cols):
        ctext(d, (gx + j * cw + cw / 2, gy - 30), c, F("s", 30), INK, anchor="ms")
    for i, r in enumerate(rows):
        y = gy + i * ch
        ctext(d, (gx - 30, y + ch / 2), r, F("s", 31), INK, anchor="rm")
        for j in range(4):
            v = cells[i][j]
            bg = style[v][:3]; fg = style[v][3]
            x = gx + j * cw
            d.rounded_rectangle([x + 8, y + 8, x + cw - 8, y + ch - 8], radius=18, fill=bg)
            ctext(d, (x + cw / 2, y + ch / 2), v, F("b", 30), fg, anchor="mm")
    ly = gy + 4 * ch + 50
    lx = 130
    for v in (OWN, SEC, SKIP):
        bg = style[v][:3]
        d.rounded_rectangle([lx, ly, lx + 44, ly + 44], radius=10, fill=bg, outline=(200, 200, 210))
        label = {OWN: "Own page: demand plus different specs", SEC: "Section on the parent page", SKIP: "Skip"}[v]
        ctext(d, (lx + 60, ly + 22), label, F("m", 26), INK, anchor="lm")
        lx += 60 + int(d.textlength(label, font=F("m", 26))) + 60
    ctext(d, (70, 955), "Compiled for this guide. Not tool data.", F("r", 22), MUTED)
    return save(im, f"{SLUG}-page-decision-grid.webp")

if __name__ == "__main__":
    for f in (featured, ladder, lollipop, grid):
        print(f())
