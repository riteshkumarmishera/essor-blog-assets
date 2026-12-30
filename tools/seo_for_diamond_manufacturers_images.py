"""Images for Essor post p096 "seo for diamond manufacturers" (pure PIL).

Builds (into <out_dir>):
  seo-for-diamond-manufacturers-featured.webp      badge cluster, deep teal (~184 deg)
  seo-for-diamond-manufacturers-scorecard.webp     six-check supplier scorecard (framework, no numbers)
  seo-for-diamond-manufacturers-serp-strip.webp    Google US top 10 for "diamond manufacturers", 2026-12-30 (OpenSEO)
  seo-for-diamond-manufacturers-search-treemap.webp  treemap of customer-side searches (Ubersuggest US, 2026-12-30)

KW-VOL-002 pre-render check (treemap data points; none is the agency/shopping
primary "seo for diamond manufacturers"): gia report check, lab grown loose diamonds,
igi certified lab grown diamonds, wholesale lab grown diamonds, lab grown diamond
wholesale, loose diamonds for wholesale, diamond wholesale near me, diamond wholesale nyc,
natural diamond wholesale, melee diamonds wholesale.

Usage: python seo_for_diamond_manufacturers_images.py <out_dir>
"""
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FD = "/usr/share/fonts/opentype/inter/"


def F(weight, size):
    return ImageFont.truetype(FD + {"r": "Inter-Regular.otf", "m": "Inter-Medium.otf",
                                     "s": "Inter-SemiBold.otf", "b": "Inter-Bold.otf"}[weight], size)


INK = (31, 35, 40)
MUTED = (91, 99, 110)
GRID = (227, 230, 234)
WHITE = (255, 255, 255)

# ---------------------------------------------------------------- featured
W, H, SS = 1536, 864, 2
BG1 = (16, 160, 170)    # deep teal, hue ~184
BG2 = (8, 108, 124)
DARK = (6, 78, 92)
LIGHT = (132, 222, 226)


def gradient(w, h, a, b):
    mid = tuple((x + y) // 2 for x, y in zip(a, b))
    small = Image.new("RGB", (2, 2))
    small.putdata([a, mid, mid, b])
    return small.resize((w, h), Image.BILINEAR)


def icon_gem(d, box):
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    d.polygon([P(4, 36), P(26, 10), P(74, 10), P(96, 36), P(50, 94)], fill=DARK)
    d.polygon([P(4, 36), P(26, 10), P(74, 10), P(96, 36)], fill=LIGHT)
    d.polygon([P(26, 10), P(38, 36), P(50, 10)], fill=DARK)
    d.polygon([P(50, 10), P(62, 36), P(74, 10)], fill=DARK)
    d.polygon([P(38, 36), P(62, 36), P(50, 94)], fill=LIGHT)
    d.line([P(4, 36), P(96, 36)], fill=WHITE, width=max(2, int(s * 0.025)))


def icon_loupe(d, box):
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    d.line([P(62, 62), P(92, 92)], fill=DARK, width=int(s * 0.17))
    cx, cy = P(92, 92)
    r = s * 0.085
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=DARK)
    cx, cy = P(42, 42)
    R, r = s * 0.38, s * 0.27
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=DARK)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LIGHT)
    # small gem inside the lens
    g = s * 0.30
    gx, gy = cx - g / 2, cy - g / 2
    Q = lambda u, v: (gx + u * g / 100, gy + v * g / 100)
    d.polygon([Q(4, 36), Q(26, 8), Q(74, 8), Q(96, 36), Q(50, 96)], fill=DARK)
    d.polygon([Q(26, 8), Q(74, 8), Q(96, 36), Q(4, 36)], fill=WHITE)


def icon_shield(d, box):
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    d.polygon([P(50, 4), P(90, 18), P(88, 52), P(76, 76), P(50, 96), P(24, 76), P(12, 52), P(10, 18)],
              fill=DARK)
    d.polygon([P(50, 4), P(90, 18), P(88, 52), P(76, 76), P(50, 96)], fill=(14, 110, 124))
    d.line([P(30, 50), P(45, 66), P(72, 34)], fill=LIGHT, width=int(s * 0.12), joint="curve")
    for (u, v) in ((30, 50), (45, 66), (72, 34)):
        cx, cy = P(u, v)
        r = s * 0.06
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LIGHT)


def badge(icon_fn, size):
    pad = int(size * 0.35)
    full = size + 2 * pad
    layer = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    sh = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    off = int(size * 0.06)
    sd.rounded_rectangle([pad + off * 0.3, pad + off, pad + size + off * 0.3, pad + size + off],
                         radius=int(size * 0.22), fill=(0, 40, 48, 160))
    sh = sh.filter(ImageFilter.GaussianBlur(size * 0.06))
    layer.alpha_composite(sh)
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([pad, pad, pad + size, pad + size], radius=int(size * 0.22), fill=(255, 255, 255, 255))
    isz = size * 0.65
    icon_fn(d, (pad + (size - isz) / 2, pad + (size - isz) / 2, isz))
    return layer


def featured(out):
    w, h = W * SS, H * SS
    im = gradient(w, h, BG1, BG2).convert("RGBA")
    blobs = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blobs)
    bd.ellipse([1060 * SS, -340 * SS, 1800 * SS, 400 * SS], fill=(255, 255, 255, 34))
    bd.ellipse([-320 * SS, 470 * SS, 440 * SS, 1230 * SS], fill=(255, 255, 255, 26))
    im.alpha_composite(blobs)
    random.seed(96)
    dots = ImageDraw.Draw(im)
    placed = 0
    while placed < 28:
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 160 < x < 1380 and 100 < y < 770:
            continue
        r = random.choice([3, 4, 5, 6])
        c = random.choice([(255, 255, 255, 230), (190, 244, 244, 230), (255, 214, 120, 220)])
        dots.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=c)
        placed += 1
    size = 345 * SS
    specs = [(icon_gem, 395, 468, -7), (icon_loupe, 768, 338, 6), (icon_shield, 1141, 488, 9)]
    for i in [1, 0, 2]:
        fn, cx, cy, rot = specs[i]
        b = badge(fn, size).rotate(rot, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(b, (int(cx * SS - b.width / 2), int(cy * SS - b.height / 2)))
    im.convert("RGB").resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=90, method=6)


# ---------------------------------------------------------------- scorecard
ACC = (74, 48, 196)
ACC_SOFT = (238, 234, 255)


def scorecard(out):
    w, h = 1536, 1170
    im = Image.new("RGB", (w, h), (246, 245, 251))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 36, w - 40, h - 36], radius=28, fill=WHITE, outline=GRID, width=2)
    d.text((90, 78), "Supplier site scorecard", font=F("b", 50), fill=INK)
    d.text((90, 142), "Score each check the way a jeweler would before a first memo order.", font=F("r", 28), fill=MUTED)
    hy = 210
    d.text((90, hy), "CHECK", font=F("s", 22), fill=MUTED)
    d.text((610, hy), "WHAT A 2 LOOKS LIKE", font=F("s", 22), fill=MUTED)
    d.text((1232, hy), "SCORE", font=F("s", 22), fill=MUTED)
    rows = [
        ("What you make", "Stages and locations named"),
        ("Stone wording", "Same lab-grown term everywhere"),
        ("Report numbers", "Number as text, lab link"),
        ("Visible stock", "Lines and ranges public"),
        ("Trade terms", "Memo and returns on a page"),
        ("Who vouches", "Listed where jewelers look"),
    ]
    y = 250
    rh = 120
    for i, (name, good) in enumerate(rows):
        if i % 2 == 0:
            d.rectangle([42, y, w - 42, y + rh], fill=(250, 249, 255))
        d.line([(80, y), (w - 80, y)], fill=GRID, width=2)
        cy = y + rh / 2
        d.ellipse([90, cy - 30, 150, cy + 30], fill=ACC)
        num = str(i + 1)
        tw = d.textlength(num, font=F("b", 32))
        d.text((120 - tw / 2, cy - 20), num, font=F("b", 32), fill=WHITE)
        d.text((176, cy - 24), name, font=F("s", 40), fill=INK)
        d.text((610, cy - 19), good, font=F("r", 32), fill=INK)
        for j, lab in enumerate(["0", "1", "2"]):
            bx = 1232 + j * 88
            d.rounded_rectangle([bx, cy - 34, bx + 70, cy + 34], radius=12, outline=ACC, width=4, fill=WHITE)
            tw = d.textlength(lab, font=F("s", 30))
            d.text((bx + 35 - tw / 2, cy - 19), lab, font=F("s", 30), fill=ACC)
        y += rh
    d.line([(80, y), (w - 80, y)], fill=GRID, width=2)
    d.rounded_rectangle([90, y + 34, w - 90, y + 110], radius=16, fill=ACC_SOFT)
    d.text((120, y + 54), "0 = missing     1 = there, but hard to find or verify     2 = clear and checkable",
           font=F("m", 30), fill=INK)
    im.save(out, "WEBP", quality=92, method=6)


# ---------------------------------------------------------------- SERP strip
CATS = {
    "off": ((196, 64, 64), "Not a gem-diamond business"),
    "trade": ((22, 128, 92), "Gem-diamond trade seller"),
    "cons": ((196, 124, 18), "Consumer jewelry"),
    "other": ((100, 108, 120), "List or video"),
}
SERP = [  # position, domain, label from snippet, category   (OpenSEO get_serp_results, US, 2026-12-30)
    (1, "diamondman.com", "Perforated-metal fabricator named Diamond Manufacturing", "off"),
    (2, "en.wikipedia.org", "List of synthetic diamond makers, opening with industrial firms", "other"),
    (3, "stuller.com", "Loose lab-grown diamonds for professional jewelers", "trade"),
    (4, "diamondmb.com", "Metalworking firm also named Diamond Manufacturing", "off"),
    (5, "omjewelsinc.com", "Natural and lab-grown diamond manufacturer and wholesaler", "trade"),
    (6, "revenuebase.ai", "Company list of lab-grown diamond manufacturers", "other"),
    (7, "ndrdiamond.com", "Jewelry maker and store, GIA certified diamonds", "cons"),
    (8, "brilliantearth.com", "Consumer store selling loose lab-grown diamonds", "cons"),
    (9, "youtube.com", "Video tour of an industrial diamond facility", "other"),
    (10, "diamondsfactory.com", "Consumer fine-jewelry store", "cons"),
]


def serp_strip(out):
    w, h = 1536, 1360
    im = Image.new("RGB", (w, h), (247, 248, 250))
    d = ImageDraw.Draw(im)
    d.text((70, 52), 'Google US results for "diamond manufacturers"', font=F("b", 48), fill=INK)
    d.text((70, 116), "December 30, 2026. Three of the top four results are not gem-diamond sellers.",
           font=F("r", 30), fill=MUTED)
    lx = 70
    for key in ("off", "trade", "cons", "other"):
        col, lab = CATS[key]
        d.rounded_rectangle([lx, 176, lx + 26, 202], radius=6, fill=col)
        d.text((lx + 38, 174), lab, font=F("m", 24), fill=INK)
        lx += 38 + d.textlength(lab, font=F("m", 24)) + 46
    y = 236
    ch = 100
    for pos, dom, lab, cat in SERP:
        col = CATS[cat][0]
        d.rounded_rectangle([70, y, w - 70, y + ch - 14], radius=16, fill=WHITE, outline=GRID, width=2)
        d.rounded_rectangle([70, y, 84, y + ch - 14], radius=6, fill=col)
        d.rectangle([78, y, 84, y + ch - 14], fill=col)
        cy = y + (ch - 14) / 2
        d.ellipse([108, cy - 28, 164, cy + 28], fill=col)
        t = str(pos)
        tw = d.textlength(t, font=F("b", 28))
        d.text((136 - tw / 2, cy - 18), t, font=F("b", 28), fill=WHITE)
        d.text((192, cy - 23), dom, font=F("s", 34), fill=INK)
        d.text((600, cy - 18), lab, font=F("r", 28), fill=INK)
        y += ch
    d.text((70, y + 18), "Source: live Google US organic results via OpenSEO, December 30, 2026. Labels describe each site from its own search snippet.",
           font=F("r", 22), fill=MUTED)
    im.save(out, "WEBP", quality=92, method=6)


# ---------------------------------------------------------------- treemap
GROUPS = {
    "Verification": (52, 98, 196),
    "Sourcing": (22, 128, 104),
    "Local": (204, 112, 28),
}
TM = [  # term, US monthly searches, group   (Ubersuggest, US locId 2840, 2026-12-30, A01)
    ("gia report check", 8100, "Verification"),
    ("lab grown loose diamonds", 3600, "Sourcing"),
    ("igi certified lab grown diamonds", 2900, "Verification"),
    ("wholesale lab grown diamonds", 1300, "Sourcing"),
    ("lab grown diamond wholesale", 1000, "Sourcing"),
    ("loose diamonds for wholesale", 880, "Sourcing"),
    ("diamond wholesale near me", 590, "Local"),
    ("diamond wholesale nyc", 590, "Local"),
    ("natural diamond wholesale", 320, "Sourcing"),
    ("melee diamonds wholesale", 70, "Sourcing"),
]
PRIMARY = "seo for diamond manufacturers"
assert all(PRIMARY not in t for t, _, _ in TM), "KW-VOL-002: primary keyword in chart data"


def worst(row, w):
    s = sum(row)
    return max(max(w * w * r / (s * s), (s * s) / (w * w * r)) for r in row)


def squarify(vals, x, y, dx, dy):
    """Squarified treemap. vals sorted desc, already scaled to area dx*dy."""
    rects = []
    vals = list(vals)
    while vals:
        short = min(dx, dy)
        row = [vals[0]]
        i = 1
        while i < len(vals) and worst(row + [vals[i]], short) <= worst(row, short):
            row.append(vals[i])
            i += 1
        vals = vals[i:]
        s = sum(row)
        if dx >= dy:
            cw = s / dy
            cy = y
            for r in row:
                hgt = r / cw
                rects.append((x, cy, cw, hgt))
                cy += hgt
            x += cw
            dx -= cw
        else:
            rh = s / dx
            cx = x
            for r in row:
                wd = r / rh
                rects.append((cx, y, wd, rh))
                cx += wd
            y += rh
            dy -= rh
    return rects


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    lines.append(cur)
    return lines


def treemap(out):
    w, h = 1536, 1080
    im = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(im)
    d.text((60, 44), "What buyers and their customers search around wholesale diamonds", font=F("b", 42), fill=INK)
    d.text((60, 104), "US monthly searches, tile area to scale. Report checks outnumber sourcing searches.",
           font=F("r", 28), fill=MUTED)
    lx = 60
    for g, col in GROUPS.items():
        d.rounded_rectangle([lx, 158, lx + 26, 184], radius=6, fill=col)
        d.text((lx + 38, 156), g, font=F("m", 26), fill=INK)
        lx += 38 + d.textlength(g, font=F("m", 26)) + 50
    d.text((lx + 10, 158), "(grouping for this guide)", font=F("r", 24), fill=MUTED)
    X, Y, DX, DY = 60, 210, w - 120, 690
    total = sum(v for _, v, _ in TM)
    areas = [v * DX * DY / total for _, v, _ in TM]
    rects = squarify(areas, X, Y, DX, DY)
    small = []
    for (term, v, g), (rx, ry, rw, rh) in zip(TM, rects):
        col = GROUPS[g]
        d.rectangle([rx + 2, ry + 2, rx + rw - 2, ry + rh - 2], fill=col)
        placed = False
        for fs in (36, 32, 28, 24, 21, 19):
            f1, f2 = F("s", fs), F("b", int(fs * 1.15))
            pad = 14 if fs > 21 else 9
            lines = wrap(d, term, f1, rw - 2 * pad)
            if any(d.textlength(l, font=f1) > rw - 2 * pad for l in lines):
                continue
            need = len(lines) * (fs + 6) + fs * 1.15 + 18
            if need > rh - 20:
                continue
            ty = ry + pad
            d.text((rx + pad, ty), f"{v:,}", font=f2, fill=WHITE)
            ty += fs * 1.15 + 10
            for l in lines:
                d.text((rx + pad, ty), l, font=f1, fill=WHITE)
                ty += fs + 6
            placed = True
            break
        if not placed:
            small.append((term, v, rx, ry, rw, rh))
    # callouts for tiles too small to label
    cy = Y + DY + 30
    for term, v, rx, ry, rw, rh in small:
        xv = rx + rw / 2
        d.ellipse([xv - 5, ry + rh / 2 - 5, xv + 5, ry + rh / 2 + 5], fill=INK)
        d.line([(xv, ry + rh / 2), (xv, cy + 30)], fill=INK, width=2)
        lab = f"{term}: {v:,}"
        tw = d.textlength(lab, font=F("m", 26))
        x0 = xv - tw - 30
        d.line([(x0 + tw + 10, cy + 30), (xv, cy + 30)], fill=INK, width=2)
        d.text((x0, cy + 15), lab, font=F("m", 26), fill=INK)
        cy += 42
    d.text((60, h - 46), "Source: Ubersuggest, US monthly search volume, December 2026.", font=F("r", 22), fill=MUTED)
    print("unlabeled tiles:", [s[0] for s in small])
    im.save(out, "WEBP", quality=92, method=6)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "images"
    if len(sys.argv) > 2 and sys.argv[2] == "treemap-v2":
        # WR-003/FACT-001 fix: "outnumber" replaces "dwarf"; same data
        treemap(os.path.join(out, "seo-for-diamond-manufacturers-search-treemap-v2.webp"))
        sys.exit(0)
    featured(os.path.join(out, "seo-for-diamond-manufacturers-featured.webp"))
    scorecard(os.path.join(out, "seo-for-diamond-manufacturers-scorecard.webp"))
    serp_strip(os.path.join(out, "seo-for-diamond-manufacturers-serp-strip.webp"))
    treemap(os.path.join(out, "seo-for-diamond-manufacturers-search-treemap.webp"))
    print("done")
