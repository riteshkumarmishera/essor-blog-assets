"""Images for Essor post p091 'seo for hotels' (PIL + matplotlib only).
Outputs to ./out_hotel/ : featured, guest-search horizontal bar chart, flow diagram."""
import os, random, math
from PIL import Image, ImageDraw, ImageFilter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_hotel")
os.makedirs(OUT, exist_ok=True)
W, H, SS = 1536, 864, 3
DARK, MID, LIGHT = (11, 62, 76), (32, 160, 168), (150, 222, 222)

# ---------------- featured image ----------------
def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def icon_bed(d, s):  # 100-unit viewbox scaled by s
    S = lambda *v: [x * s for x in v]
    d.rounded_rectangle(S(4, 14, 22, 90), radius=6 * s, fill=DARK)          # headboard
    d.rounded_rectangle(S(4, 58, 98, 78), radius=6 * s, fill=DARK)          # frame
    d.rounded_rectangle(S(82, 70, 98, 90), radius=5 * s, fill=DARK)         # foot leg
    d.rounded_rectangle(S(26, 34, 50, 56), radius=9 * s, fill=MID)          # pillow
    d.rounded_rectangle(S(52, 38, 98, 60), radius=9 * s, fill=MID)          # blanket

def icon_paw(d, s):
    S = lambda *v: [x * s for x in v]
    d.ellipse(S(22, 44, 78, 94), fill=DARK)                                  # main pad
    for cx, cy in [(13, 40), (34, 16), (66, 16), (87, 40)]:
        d.ellipse(S(cx - 12, cy - 15, cx + 12, cy + 15), fill=MID)

def icon_pin(d, s):
    S = lambda *v: [x * s for x in v]
    cx, cy, r, ay = 50, 38, 33, 97
    dd = ay - cy
    th = math.acos(r / dd)
    p1 = (cx - r * math.sin(th), cy + r * math.cos(th)); p2 = (cx + r * math.sin(th), cy + r * math.cos(th))
    d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=DARK)
    d.polygon(S(p1[0], p1[1], p2[0], p2[1], cx, ay), fill=DARK)
    d.ellipse(S(cx - 14, cy - 14, cx + 14, cy + 14), fill=MID)

def badge_tile(icon, rot):
    size = 310 * SS
    pad = 120 * SS
    tile = Image.new("RGBA", (size + 2 * pad, size + 2 * pad), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.rounded_rectangle([pad, pad, pad + size, pad + size], radius=int(size * 0.22), fill=(255, 255, 255, 255))
    ic = Image.new("RGBA", (205 * SS, 205 * SS), (0, 0, 0, 0))
    icon(ImageDraw.Draw(ic), 2.05 * SS)
    off = pad + (size - 205 * SS) // 2
    tile.alpha_composite(ic, (off, off))
    tile = tile.rotate(rot, resample=Image.BICUBIC, expand=False)
    a = tile.split()[3]
    shadow = Image.new("RGBA", tile.size, (3, 25, 32, 0))
    shadow.putalpha(a.point(lambda v: int(v * 0.45)).filter(ImageFilter.GaussianBlur(26 * SS)))
    return tile, shadow, pad

def featured():
    random.seed(91)
    cw, ch = W * SS, H * SS
    top, bot = (16, 98, 116), (8, 56, 68)
    bg = Image.new("RGB", (cw, ch))
    bd = ImageDraw.Draw(bg)
    for y in range(ch):
        bd.line([(0, y), (cw, y)], fill=lerp(top, bot, y / ch))
    bg = bg.convert("RGBA")
    blobs = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    bl = ImageDraw.Draw(blobs)
    bl.ellipse([-260 * SS, -300 * SS, 420 * SS, 380 * SS], fill=(120, 210, 210, 46))
    bl.ellipse([1080 * SS, 470 * SS, 1820 * SS, 1210 * SS], fill=(120, 210, 210, 40))
    bg.alpha_composite(blobs.filter(ImageFilter.GaussianBlur(40 * SS)))
    # confetti outside badge zone
    cd = ImageDraw.Draw(bg)
    colors = [(255, 255, 255, 235), (150, 222, 222, 235), (255, 200, 120, 235)]
    n = 0
    while n < 30:
        x, y = random.randint(24, W - 24), random.randint(24, H - 24)
        if 170 < x < 1370 and 90 < y < 780:
            continue
        r = random.choice([5, 6, 7, 8])
        cd.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=random.choice(colors))
        n += 1
    placements = [(icon_bed, 250, 400, 9), (icon_paw, 615, 190, -5), (icon_pin, 985, 380, -10)]
    tiles = [(badge_tile(ic, rot), x, y) for ic, x, y, rot in placements]
    order = [1, 0, 2]
    for i in order:
        (tile, shadow, pad), x, y = tiles[i]
        px, py = x * SS - pad, y * SS - pad
        bg.alpha_composite(shadow, (px, py + 26 * SS))
        bg.alpha_composite(tile, (px, py))
    im = bg.convert("RGB").resize((W, H), Image.LANCZOS)
    p = os.path.join(OUT, "seo-for-hotels-featured.png")
    im.save(p)
    im.save(p.replace(".png", ".webp"), quality=90)
    return p

# ---------------- guest search horizontal bar chart ----------------
def chart():
    data = [
        ("pet friendly hotels near me", 74000),
        ("extended stay hotels near me", 27100),
        ("dog friendly hotels near me", 22200),
        ("hotels with free parking", 6600),
        ("boutique hotels near me", 6600),
        ("early check in hotels near me", 4400),
        ("hotels near me with truck parking", 4400),
        ("hotels near me with free breakfast", 2400),
        ("hotels near convention center", 1000),
    ]
    data = data[::-1]
    labels = [d[0] for d in data]; vals = [d[1] for d in data]
    fig, ax = plt.subplots(figsize=(16, 9), dpi=96)
    fig.patch.set_facecolor("white")
    colors = ["#0B3E4C" if v >= 20000 else "#1F8F98" for v in vals]
    bars = ax.barh(labels, vals, color=colors, height=0.62)
    for b, v in zip(bars, vals):
        ax.text(v + 900, b.get_y() + b.get_height() / 2, f"{v:,}", va="center", fontsize=17, color="#0B3E4C", fontweight="bold")
    ax.set_xlim(0, 84000)
    ax.tick_params(axis="y", labelsize=17, colors="#1d2b30", length=0)
    ax.tick_params(axis="x", labelsize=13, colors="#5b6b70")
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d3d6")
    ax.grid(axis="x", color="#e4eaec", linewidth=1); ax.set_axisbelow(True)
    fig.text(0.03, 0.94, "What guests search for before they book a hotel", fontsize=26, fontweight="bold", color="#0B3E4C")
    fig.text(0.03, 0.895, "US monthly searches, national totals across all locations (Ubersuggest, December 2026)", fontsize=15, color="#5b6b70")
    plt.subplots_adjust(left=0.27, right=0.96, top=0.85, bottom=0.08)
    p = os.path.join(OUT, "seo-for-hotels-guest-searches.png")
    fig.savefig(p, dpi=96); plt.close(fig)
    Image.open(p).convert("RGB").save(p.replace(".png", ".webp"), quality=90)
    return p

# ---------------- flow diagram ----------------
def flow():
    fig = plt.figure(figsize=(16, 9), dpi=96)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1600); ax.set_ylim(0, 900); ax.axis("off")
    fig.patch.set_facecolor("#F3F8F8")
    ax.text(70, 815, "One guest question, three answers", fontsize=28, fontweight="bold", color="#0B3E4C")
    ax.text(70, 770, "How a pet question gets answered on Google, on your site, and in a booking you can trace", fontsize=15, color="#4d5f64")
    boxes = [
        ("GUEST", "Asks Google:\n\"Can I bring\nmy dog?\"", "#0B3E4C", "white"),
        ("1  GOOGLE LISTING", "Pets amenity set\nin the profile's\nhotel details", "white", "#0B3E4C"),
        ("2  YOUR SITE", "Pet policy page,\nplus petsAllowed\nin Hotel schema", "white", "#0B3E4C"),
        ("3  BOOKING ENGINE", "On another domain;\nGA4 cross-domain\nlink adds _gl", "white", "#0B3E4C"),
        ("RESULT", "Booking credited\nto the right\nsource in GA4", "#1F8F98", "white"),
    ]
    bw, bh, gap, x0, y0 = 252, 330, 50, 60, 260
    for i, (head, body, fc, tc) in enumerate(boxes):
        x = x0 + i * (bw + gap)
        ax.add_patch(FancyBboxPatch((x, y0), bw, bh, boxstyle="round,pad=0,rounding_size=26",
                                    fc=fc, ec="#0B3E4C" if fc == "white" else fc, lw=3))
        ax.text(x + bw / 2, y0 + bh - 52, head, ha="center", va="center", fontsize=14.5, fontweight="bold",
                color=tc if fc != "white" else "#1F8F98")
        ax.plot([x + 30, x + bw - 30], [y0 + bh - 90, y0 + bh - 90], color=tc if fc != "white" else "#cfe3e4", lw=2)
        ax.text(x + bw / 2, y0 + 125, body, ha="center", va="center", fontsize=17.5, color=tc, linespacing=1.5)
        if i < len(boxes) - 1:
            ax.add_patch(FancyArrowPatch((x + bw + 6, y0 + bh / 2), (x + bw + gap - 6, y0 + bh / 2),
                                         arrowstyle="-|>", mutation_scale=30, lw=3.5, color="#1F8F98"))
    ax.text(70, 150, "Same answer in all three places: the pet rule on the listing, the page and the schema must match.",
            fontsize=15.5, color="#0B3E4C")
    ax.text(70, 105, "Sources: Google Business Profile hotel help; schema.org petsAllowed; Google Analytics cross-domain measurement help.",
            fontsize=13, color="#5b6b70")
    p = os.path.join(OUT, "seo-for-hotels-question-flow.png")
    fig.savefig(p, dpi=96, facecolor=fig.get_facecolor()); plt.close(fig)
    Image.open(p).convert("RGB").save(p.replace(".png", ".webp"), quality=90)
    return p


def contact_sheet():
    imgs = [os.path.join(OUT, "seo-for-hotels-featured.png")] + [
        os.path.join(os.path.dirname(OUT), "..", "images", f) for f in
        ("bakery-seo-featured-v2.webp", "catering-seo-featured.webp", "cafe-seo-featured.webp")]
    tw, th = 768, 432
    sheet = Image.new("RGB", (tw * 2 + 30, th * 2 + 30), "white")
    for i, p in enumerate(imgs):
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (10 + (i % 2) * (tw + 10), 10 + (i // 2) * (th + 10)))
    p = os.path.join(OUT, "contact-sheet-hotels.png"); sheet.save(p); return p

if __name__ == "__main__":
    for f in (featured, chart, flow, contact_sheet):
        print(f())
