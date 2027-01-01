# Run 103 body visuals, v2 (waffle only re-rendered: collision position 1 reclassified as other, per A07/A10; A12 A1/A3 legibility) (PIL only, phone-first: 1200 px wide canvas, text >= 36 px).
#  1) Isotype pictogram: US monthly searches for five customer searches (Ubersuggest keyword_overview, locId 2840, pulled 2027-01-01).
#  2) Waffle strips: page-one result types for three customer searches (Ubersuggest serp_analysis stored collection 2026-11-07, positions 1-10).
import math
from PIL import Image, ImageDraw, ImageFont

FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
FR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
INK, MUTED, BG = (17, 24, 39), (75, 85, 99), (255, 255, 255)
VIOLET, GHOST = (109, 40, 217), (221, 214, 254)
S = 2  # supersample

def F(path, px): return ImageFont.truetype(path, px * S)

# ---------- icon drawers: draw in a 100x100 box at (ox, oy) with scale k ----------
def _car_body(d, k, ox, oy, col):
    d.polygon([(ox + 22*k, oy + 44*k), (ox + 34*k, oy + 24*k), (ox + 66*k, oy + 24*k), (ox + 80*k, oy + 44*k)], fill=col)
    d.rounded_rectangle([ox + 6*k, oy + 42*k, ox + 94*k, oy + 70*k], radius=int(9*k), fill=col)
    for cx in (28, 72):
        d.ellipse([ox + (cx-12)*k, oy + 60*k, ox + (cx+12)*k, oy + 84*k], fill=col)
        d.ellipse([ox + (cx-5)*k, oy + 67*k, ox + (cx+5)*k, oy + 77*k], fill=BG)

def ic_dent(d, k, ox, oy, col):
    _car_body(d, k, ox, oy, col)
    d.ellipse([ox + 42*k, oy + 46*k, ox + 58*k, oy + 62*k], fill=BG)           # the dent
    d.ellipse([ox + 46*k, oy + 50*k, ox + 54*k, oy + 58*k], fill=col)

def ic_tire(d, k, ox, oy, col):
    d.ellipse([ox + 6*k, oy + 6*k, ox + 94*k, oy + 94*k], fill=col)
    d.ellipse([ox + 26*k, oy + 26*k, ox + 74*k, oy + 74*k], fill=BG)
    d.ellipse([ox + 40*k, oy + 40*k, ox + 60*k, oy + 60*k], fill=col)

def ic_crash(d, k, ox, oy, col):
    _car_body(d, k, ox, oy, col)
    pts = [(88, 6), (76, 22), (92, 24), (78, 42)]                                  # impact bolt
    d.line([(ox + x*k, oy + y*k) for x, y in pts], fill=(239, 68, 68) if col != GHOST else GHOST, width=int(7*k), joint="curve")

def ic_lift(d, k, ox, oy, col):
    d.polygon([(ox + 30*k, oy + 44*k), (ox + 36*k, oy + 14*k), (ox + 62*k, oy + 14*k), (ox + 66*k, oy + 44*k)], fill=col)  # cab
    d.polygon([(ox + 38*k, oy + 40*k), (ox + 41*k, oy + 20*k), (ox + 58*k, oy + 20*k), (ox + 60*k, oy + 40*k)], fill=BG)   # window
    d.rounded_rectangle([ox + 4*k, oy + 40*k, ox + 96*k, oy + 60*k], radius=int(4*k), fill=col)   # body and bed
    for x in (26, 76):
        d.rectangle([ox + (x-3)*k, oy + 58*k, ox + (x+3)*k, oy + 68*k], fill=col)                 # lift blocks
        d.ellipse([ox + (x-17)*k, oy + 62*k, ox + (x+17)*k, oy + 96*k], fill=col)
        d.ellipse([ox + (x-6)*k, oy + 73*k, ox + (x+6)*k, oy + 85*k], fill=BG)

def ic_cpo(d, k, ox, oy, col):
    _car_body(d, k, ox, oy, col)
    d.ellipse([ox + 60*k, oy + 0*k, ox + 98*k, oy + 38*k], fill=(16, 185, 129) if col != GHOST else GHOST)
    d.line([(ox + 69*k, oy + 19*k), (ox + 77*k, oy + 27*k), (ox + 90*k, oy + 11*k)], fill=BG, width=int(6*k), joint="curve")

def pictogram(out):
    rows = [  # (search, business, value, icon)   all customer-facing searches; no agency terms
        ("paintless dent repair near me", "Dent repair", 27100, ic_dent),
        ("tire installation near me", "Tire shop", 18100, ic_tire),
        ("collision repair shops near me", "Collision center", 14800, ic_crash),
        ("lift kit installation near me", "Accessories store", 6600, ic_lift),
        ("certified pre owned cars near me", "Franchise dealer", 4400, ic_cpo),
    ]
    UNIT = 2500
    W, H = 1200, 1380
    im = Image.new("RGB", (W * S, H * S), BG); d = ImageDraw.Draw(im)
    d.text((48*S, 40*S), "What customers search", font=F(FB, 52), fill=INK)
    d.text((48*S, 108*S), "US monthly searches, one search per type of business", font=F(FR, 36), fill=MUTED)
    # legend
    d.text((48*S, 172*S), "One icon = 2,500 searches a month", font=F(FS, 38), fill=VIOLET)
    y = 262
    ICON, STEP = 76, 84
    for q, biz, val, fn in rows:
        d.text((48*S, y*S), q, font=F(FB, 40), fill=INK)
        d.text((48*S, (y + 50)*S), biz, font=F(FR, 36), fill=MUTED)
        iy = y + 104
        n = val / UNIT
        full, part = int(n), n - int(n)
        for i in range(math.ceil(n)):
            x = 48 + i * STEP
            k = ICON / 100 * S
            fn(d, k, x*S, iy*S, GHOST)
            if i < full:
                fn(d, k, x*S, iy*S, VIOLET)
            else:  # partial icon: paint the colored icon on a temp layer and crop it
                lay = Image.new("RGB", (ICON*S, ICON*S), BG); ld = ImageDraw.Draw(lay)
                fn(ld, k, 0, 0, GHOST)
                lay2 = Image.new("RGB", (ICON*S, ICON*S), BG); ld2 = ImageDraw.Draw(lay2)
                fn(ld2, k, 0, 0, VIOLET)
                cw = max(1, int(ICON*S*part))
                lay.paste(lay2.crop((0, 0, cw, ICON*S)), (0, 0))
                im.paste(lay, (x*S, iy*S))
        vx = 48 + math.ceil(n) * STEP + 14
        d.text((vx*S, (iy + 8)*S), f"{val:,}", font=F(FB, 44), fill=INK)
        y += 208
    d.text((48*S, (H - 64)*S), "Source: Ubersuggest, US national totals, January 2027", font=F(FR, 36), fill=MUTED)
    im = im.resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)

# ---------- waffle strips ----------
CAT = {
    "chain": ((30, 58, 138), BG, "National chain store locator"),
    "dir": ((245, 158, 11), INK, "Directory or review site"),
    "ind": ((16, 150, 105), BG, "Independent shop"),
    "oth": ((203, 213, 225), INK, "Other or unidentified"),
}
SERPS = [  # positions 1-10, from a05_ubersuggest_serp_positions.json (map pack = positions 1-3)
    ("auto parts store near me", ["chain"]*3 + ["dir"]*7),
    ("collision repair near me", ["oth"] + ["ind"]*2 + ["oth", "dir", "dir", "ind", "ind", "dir", "dir"]),  # v2: pos 1 collisionadvice.com = consulting firm, not a shop
    ("tire installation near me", ["ind", "oth", "oth", "dir", "ind", "dir", "ind", "dir", "dir", "dir"]),
]

def waffle(out):
    W, H = 1200, 1640
    im = Image.new("RGB", (W * S, H * S), BG); d = ImageDraw.Draw(im)
    d.text((44*S, 40*S), "Who holds the top ten spots?", font=F(FB, 52), fill=INK)
    d.text((44*S, 108*S), "One stored snapshot per search; results vary by city", font=F(FR, 40), fill=MUTED)
    # legend, one column of four rows (40 px text, A12 A1)
    ly = 184
    for i, key in enumerate(["chain", "dir", "ind", "oth"]):
        col, _, name = CAT[key]
        x = 44; yy = ly + i * 60
        d.rounded_rectangle([x*S, yy*S, (x + 44)*S, (yy + 44)*S], radius=8*S, fill=col)
        d.text(((x + 60)*S, (yy - 1)*S), name, font=F(FS, 40), fill=INK)
    y = 470
    CELL, GAP = 104, 8
    for q, cats in SERPS:
        d.text((44*S, y*S), q, font=F(FB, 42), fill=INK)
        n_ind = cats.count("ind")
        d.text((44*S, (y + 54)*S), f"Independent shops: {n_ind} of 10", font=F(FR, 40), fill=MUTED)
        cy = y + 182
        # map pack bracket over positions 1-3, label centered above it (A12 A3)
        x0, x1 = 44, 44 + 3*CELL + 2*GAP
        d.line([(x0*S, (cy - 18)*S), (x1*S, (cy - 18)*S)], fill=MUTED, width=3*S)
        d.line([(x0*S, (cy - 18)*S), (x0*S, (cy - 6)*S)], fill=MUTED, width=3*S)
        d.line([(x1*S, (cy - 18)*S), (x1*S, (cy - 6)*S)], fill=MUTED, width=3*S)
        lf = F(FS, 36); lw = d.textlength("map pack", font=lf)
        d.text((((x0 + x1)/2)*S - lw/2, (cy - 60)*S), "map pack", font=lf, fill=MUTED)
        for i, c in enumerate(cats):
            col, tc, _ = CAT[c]
            x = 44 + i * (CELL + GAP)
            d.rounded_rectangle([x*S, cy*S, (x + CELL)*S, (cy + CELL)*S], radius=14*S, fill=col)
            t = str(i + 1); f = F(FB, 40)
            tw = d.textlength(t, font=f)
            d.text((x*S + (CELL*S - tw)/2, (cy + 28)*S), t, font=f, fill=tc)
        y += 340
    d.text((44*S, (H - 116)*S), "Numbers are result positions 1 to 10.", font=F(FR, 40), fill=MUTED)
    d.text((44*S, (H - 64)*S), "Source: Ubersuggest SERP snapshot, November 7, 2026", font=F(FR, 40), fill=MUTED)
    im = im.resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)

if __name__ == "__main__":
    import sys
    waffle(sys.argv[1])
