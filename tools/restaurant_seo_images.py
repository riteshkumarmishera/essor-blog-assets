"""Images for Essor post p092 'local seo for restaurants' (PIL + matplotlib only).
Builds: featured badge-cluster image, outdoor-seating line chart, weeknight specials calendar grid.
All data from the A04 brief (Ubersuggest, US, pulled 2026-12-27)."""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_restaurant")
os.makedirs(OUT, exist_ok=True)
W, H = 1536, 864
S = 2  # supersample

# ---------------- featured image ----------------
DARK = (150, 33, 16)
ACC = (247, 132, 96)

def icon_moon(d, s):
    # late-night clock: clock face with hands near 11, small crescent moon on the rim (late kitchen)
    def P(x, y): return (x * s, y * s)
    d.ellipse([P(4, 10), P(86, 92)], fill=DARK)
    d.ellipse([P(15, 21), P(75, 81)], fill=(255, 255, 255))
    for k in range(12):
        ang = k * math.pi / 6
        cx, cy = 45 + 24 * math.cos(ang), 51 + 24 * math.sin(ang)
        d.ellipse([P(cx - 2.6, cy - 2.6), P(cx + 2.6, cy + 2.6)], fill=DARK)
    d.line([P(45, 51), P(36, 33)], fill=DARK, width=int(7 * s))
    d.line([P(45, 51), P(60, 51)], fill=DARK, width=int(6 * s))
    d.ellipse([P(40, 46), P(50, 56)], fill=DARK)
    # crescent moon (accent) overlapping the upper right of the clock
    d.ellipse([P(60, 2), P(98, 40)], fill=ACC)
    d.ellipse([P(70, -4), P(104, 30)], fill=(255, 255, 255))

def icon_umbrella(d, s):
    def P(x, y): return (x * s, y * s)
    # canopy: half disc with scalloped bottom
    d.pieslice([P(8, 8), P(92, 92)], 180, 360, fill=DARK)
    for i in range(4):
        x0 = 8 + i * 21
        d.ellipse([P(x0, 42), P(x0 + 21, 58)], fill=(255, 255, 255))
    d.rectangle([P(8, 50), P(92, 51)], fill=(255, 255, 255))
    d.ellipse([P(45, 2), P(55, 12)], fill=ACC)
    # pole
    d.rounded_rectangle([P(46, 46), P(54, 72)], radius=3 * s, fill=DARK)
    # round bistro table: wide top, center pedestal, foot (accent)
    d.rounded_rectangle([P(14, 68), P(86, 78)], radius=5 * s, fill=ACC)
    d.rounded_rectangle([P(46, 76), P(54, 94)], radius=3 * s, fill=ACC)
    d.rounded_rectangle([P(32, 90), P(68, 97)], radius=3 * s, fill=ACC)

def icon_calendar(d, s):
    def P(x, y): return (x * s, y * s)
    d.rounded_rectangle([P(8, 16), P(92, 94)], radius=12 * s, fill=DARK)
    d.rounded_rectangle([P(15, 36), P(85, 87)], radius=6 * s, fill=(255, 255, 255))
    for x in (28, 66):
        d.rounded_rectangle([P(x, 6), P(x + 7, 26)], radius=3 * s, fill=ACC)
    # 4x3 dot grid of days, one replaced by a star
    for row in range(3):
        for col in range(4):
            cx, cy = 26 + col * 16, 48 + row * 14
            if (row, col) == (1, 2):
                pts = []
                for i in range(10):
                    ang = -math.pi / 2 + i * math.pi / 5
                    rad = 10 if i % 2 == 0 else 4.2
                    pts.append(P(cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
                d.polygon(pts, fill=ACC)
            else:
                d.ellipse([P(cx - 4.5, cy - 4.5), P(cx + 4.5, cy + 4.5)], fill=DARK)

def badge(icon_fn, size=335):
    B = size * S
    pad = 90 * S
    tile = Image.new("RGBA", (B + 2 * pad, B + 2 * pad), (0, 0, 0, 0))
    # shadow
    sh = Image.new("L", tile.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 26 * S, pad + B, pad + B + 26 * S], radius=int(B * 0.22), fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(28 * S))
    shadow = Image.new("RGBA", tile.size, (60, 10, 0, 0))
    shadow.putalpha(sh)
    tile = Image.alpha_composite(tile, shadow)
    d = ImageDraw.Draw(tile)
    d.rounded_rectangle([pad, pad, pad + B, pad + B], radius=int(B * 0.22), fill=(255, 255, 255, 255))
    ic_size = int(B * 0.68)
    ic = Image.new("RGBA", (ic_size, ic_size), (255, 255, 255, 0))
    icon_fn(ImageDraw.Draw(ic), ic_size / 100)
    off = pad + (B - ic_size) // 2
    tile.alpha_composite(ic, (off, off))
    return tile

def featured():
    random.seed(92)
    c1, c2 = (240, 86, 56), (214, 56, 34)
    img = Image.new("RGBA", (W * S, H * S))
    px = img.load()
    for y in range(H * S):
        for x in range(0, W * S):
            t = (x / (W * S) * 0.6 + y / (H * S) * 0.4)
            px[x, y] = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)) + (255,)
    blobs = Image.new("RGBA", img.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(blobs)
    bd.ellipse([-200 * S, -260 * S, 420 * S, 360 * S], fill=(255, 190, 170, 52))
    bd.ellipse([1056 * S, 494 * S, 1756 * S, 1194 * S], fill=(255, 190, 170, 46))
    img = Image.alpha_composite(img, blobs.filter(ImageFilter.GaussianBlur(6 * S)))
    d = ImageDraw.Draw(img)
    conf = [(255, 255, 255), (255, 214, 196), (255, 170, 140)]
    placed = 0
    while placed < 30:
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 150 < x < 1390 and 90 < y < 780:
            continue
        r = random.choice([4, 5, 6, 7])
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=random.choice(conf))
        placed += 1
    specs = [(icon_moon, 382, 470, -9), (icon_calendar, 768, 378, 5), (icon_umbrella, 1154, 470, 10)]
    for fn, cx, cy, rot in [specs[1], specs[0], specs[2]]:
        t = badge(fn).rotate(rot, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(t, (cx * S - t.width // 2, cy * S - t.height // 2))
    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    out.save(os.path.join(OUT, "local-seo-for-restaurants-featured.png"))
    out.save(os.path.join(OUT, "local-seo-for-restaurants-featured.webp"), quality=90)

# ---------------- line chart ----------------
def line_chart():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
    months = ["Nov\n2025", "Dec", "Jan\n2026", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"]
    vals = [33100, 22200, 22200, 49500, 165000, 165000, 201000, 201000, 135000, 135000, 90500, 110000]
    red, ink, mute = "#D2391F", "#1F2328", "#6B7178"
    fig, ax = plt.subplots(figsize=(15.36, 8.64), dpi=100)
    fig.patch.set_facecolor("white")
    x = list(range(len(vals)))
    ax.axvspan(2.55, 3.45, color="#FDE3DB", zorder=0)
    ax.text(3, 228000, "Update the patio\nlisting here", ha="center", va="top", fontsize=15, color="#A82A14", fontweight="bold")
    ax.fill_between(x, vals, color=red, alpha=0.08, zorder=1)
    ax.plot(x, vals, color=red, lw=4, zorder=3, solid_capstyle="round")
    ax.scatter(x, vals, s=60, color="white", edgecolor=red, linewidth=2.5, zorder=4)
    for i, lab, dy in [(1.5, "22,200", 12000), (3, "49,500", -28000), (4, "165,000", 14000), (6, "201,000", 14000), (10, "90,500", -27000)]:
        ax.annotate(lab, (i, vals[int(i)]), xytext=(i, vals[int(i)] + dy), ha="center", fontsize=15, fontweight="bold", color=ink)
    ax.set_xticks(x)
    ax.set_xticklabels(months, fontsize=14, color=mute)
    ax.set_ylim(0, 235000)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{int(v/1000)}K" if v else "0"))
    ax.tick_params(axis="y", labelsize=14, colors=mute, length=0)
    ax.tick_params(axis="x", length=0)
    ax.grid(axis="y", color="#E6E8EB", lw=1)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_axisbelow(True)
    fig.text(0.055, 0.94, "\u201crestaurants with outdoor seating near me\u201d: US monthly searches", fontsize=21, fontweight="bold", color=ink)
    fig.text(0.055, 0.895, "Demand more than doubles from January to February, then triples again in March", fontsize=15, color=mute)
    fig.text(0.055, 0.03, "Source: Ubersuggest, US monthly search volume, Nov 2025 to Oct 2026", fontsize=12, color=mute)
    plt.subplots_adjust(left=0.055, right=0.98, top=0.85, bottom=0.12)
    p = os.path.join(OUT, "local-seo-for-restaurants-patio-season-chart.png")
    fig.savefig(p, dpi=100)
    plt.close(fig)
    Image.open(p).convert("RGB").save(p.replace(".png", ".webp"), quality=90)

# ---------------- weeknight calendar grid ----------------
def calendar():
    from PIL import ImageFont
    def font(sz, bold=False):
        for f in (["DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] if bold else ["DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]):
            try:
                return ImageFont.truetype(f, sz * S)
            except OSError:
                pass
        import matplotlib
        base = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")
        return ImageFont.truetype(os.path.join(base, "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz * S)
    img = Image.new("RGB", (W * S, H * S), (250, 246, 243))
    d = ImageDraw.Draw(img)
    def Q(*v): return [a * S for a in v]
    ink, mute, red = (31, 35, 40), (107, 113, 120), (210, 57, 31)
    d.text(Q(70, 44), "Diners search for specials by the night", font=font(34, True), fill=ink)
    d.text(Q(70, 96), "US monthly searches for each weeknight's specials phrase", font=font(19), fill=mute)
    # calendar page
    x0, y0, x1, y1 = 70, 160, 1466, 770
    sh = Image.new("L", img.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle(Q(x0, y0 + 12, x1, y1 + 12), radius=22 * S, fill=70)
    sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
    img.paste(Image.new("RGB", img.size, (190, 170, 160)), (0, 0), sh)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(Q(x0, y0, x1, y1), radius=22 * S, fill=(255, 255, 255))
    d.rounded_rectangle(Q(x0, y0, x1, y0 + 92), radius=22 * S, fill=red)
    d.rectangle(Q(x0, y0 + 60, x1, y0 + 92), fill=red)
    for rx in range(x0 + 120, x1 - 60, 196):
        d.rounded_rectangle(Q(rx, y0 - 22, rx + 14, y0 + 26), radius=7 * S, fill=(120, 26, 12))
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    cw = (x1 - x0) / 7
    for i, dname in enumerate(days):
        cx = x0 + cw * i + cw / 2
        d.text((cx * S, (y0 + 56) * S), dname, font=font(24, True), fill=(255, 255, 255), anchor="mm")
    data = {
        0: [("monday night", "specials near me", "1,000")],
        1: [("tuesday specials", "near me", "6,600"), ("taco tuesday", "near me", "49,500")],
        2: [("wednesday specials", "near me", "5,400")],
        3: [("thursday night", "specials near me", "880")],
    }
    gy0, gy1 = y0 + 92, y1 - 16
    for i in range(7):
        cx0 = x0 + cw * i
        if i > 0:
            d.line([(cx0 * S, gy0 * S), (cx0 * S, gy1 * S)], fill=(232, 226, 222), width=2 * S)
        if i >= 4:
            d.rectangle([(cx0 + 2) * S, gy0 * S, (cx0 + cw - 2) * S, gy1 * S], fill=(242, 240, 238))
            d.text(((cx0 + cw / 2) * S, ((gy0 + gy1) / 2) * S), "not\nmeasured", font=font(18), fill=(160, 160, 160), anchor="mm", align="center")
            continue
        entries = data[i]
        slot = (gy1 - gy0) / len(entries)
        for k, (l1, l2, vol) in enumerate(entries):
            top = gy0 + slot * k + slot / 2 - 78
            cxm = cx0 + cw / 2
            d.text((cxm * S, (top + 40) * S), vol, font=font(40 if len(entries) == 1 else 34, True), fill=red, anchor="mm")
            d.text((cxm * S, (top + 92) * S), l1, font=font(16), fill=ink, anchor="mm")
            d.text((cxm * S, (top + 116) * S), l2, font=font(16), fill=ink, anchor="mm")
            if len(entries) > 1 and k == 0:
                yy = gy0 + slot
                d.line([((cx0 + 24) * S, yy * S), ((cx0 + cw - 24) * S, yy * S)], fill=(232, 226, 222), width=2 * S)
    d.text(Q(70, 806), "Source: Ubersuggest, US monthly search volume, December 2026.", font=font(16), fill=mute)
    out = img.resize((W, H), Image.LANCZOS)
    p = os.path.join(OUT, "local-seo-for-restaurants-weeknight-specials.png")
    out.save(p)
    out.save(p.replace(".png", ".webp"), quality=90)

if __name__ == "__main__":
    which = sys.argv[1:] or ["featured", "chart", "calendar"]
    if "featured" in which: featured()
    if "chart" in which: line_chart()
    if "calendar" in which: calendar()
    print("done", os.listdir(OUT))
