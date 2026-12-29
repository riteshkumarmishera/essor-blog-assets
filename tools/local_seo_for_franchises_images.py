"""Images for Essor post p094 "local seo for franchises" (PIL + matplotlib).

Builds:
  local-seo-for-franchises-featured.webp      badge-cluster featured image, emerald lane (~150 deg)
  local-seo-for-franchises-customer-searches.webp  log-scale dot plot, 5 customer searches (Set A only)
  local-seo-for-franchises-unit-sale-swimlane.webp swimlane of the "unit is sold" profile steps,
                                                   built from Google Business Profile Help pages

Usage: python local_seo_for_franchises_images.py <out_dir>
"""
import random
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1536, 864
SS = 2
FONT_DIR = "/usr/share/fonts/opentype/inter/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


# ---------------------------------------------------------------- featured
BG1 = (22, 168, 96)     # emerald, hue ~150
BG2 = (10, 112, 66)
DARK = (8, 92, 54)      # icon primary
LIGHT = (140, 226, 178)  # icon secondary (mint)
WHITE = (255, 255, 255)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(w, h):
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            px[x, y] = lerp(BG1, BG2, x / w * 0.6 + y / h * 0.4)
    return im


def icon_store(d, box):
    """Storefront: scalloped awning over a shop with a door and window."""
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    # building body
    d.rectangle([P(12, 40), P(88, 94)], fill=LIGHT)
    # awning band
    d.rectangle([P(4, 12), P(96, 34)], fill=DARK)
    # scallops under the awning (half circles, alternating colors)
    n = 5
    for i in range(n):
        u0 = 4 + i * 92 / n
        u1 = u0 + 92 / n
        c = DARK if i % 2 == 0 else (24, 140, 84)
        d.pieslice([P(u0, 24), P(u1, 46)], 0, 180, fill=c)
    # door
    d.rounded_rectangle([P(56, 56), P(78, 94)], radius=s * 0.03, fill=DARK)
    # window
    d.rounded_rectangle([P(20, 56), P(46, 78)], radius=s * 0.03, fill=WHITE)
    d.rounded_rectangle([P(20, 56), P(46, 78)], radius=s * 0.03, outline=DARK, width=int(s * 0.035))


def icon_pin(d, box):
    """Map pin with a round head and a pointed tip, plus a soft ground shadow."""
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    d.ellipse([P(26, 84), P(74, 98)], fill=LIGHT)
    d.polygon([P(22, 42), P(50, 92), P(78, 42)], fill=DARK)
    d.ellipse([P(20, 4), P(80, 64)], fill=DARK)
    d.ellipse([P(36, 20), P(64, 48)], fill=WHITE)
    d.ellipse([P(43, 27), P(57, 41)], fill=LIGHT)


def icon_network(d, box):
    """One hub node linked by diagonal spokes to three outer nodes (brand to units)."""
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    hub = (50, 30)
    outs = [(15, 82), (50, 88), (85, 82)]
    for (u, v) in outs:
        d.line([P(*hub), P(u, v)], fill=DARK, width=int(s * 0.07))
    R = 17
    d.ellipse([P(hub[0] - R, hub[1] - R), P(hub[0] + R, hub[1] + R)], fill=DARK)
    d.ellipse([P(hub[0] - 7, hub[1] - 7), P(hub[0] + 7, hub[1] + 7)], fill=LIGHT)
    r = 12
    for (u, v) in outs:
        d.ellipse([P(u - r, v - r), P(u + r, v + r)], fill=LIGHT)
        d.ellipse([P(u - r, v - r), P(u + r, v + r)], outline=DARK, width=int(s * 0.04))


def badge(icon_fn, size):
    pad = int(size * 0.35)
    full = size + 2 * pad
    layer = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    sh = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    off = int(size * 0.06)
    sd.rounded_rectangle([pad + off * 0.3, pad + off, pad + size + off * 0.3, pad + size + off],
                         radius=int(size * 0.22), fill=(0, 40, 20, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(size * 0.06))
    layer.alpha_composite(sh)
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([pad, pad, pad + size, pad + size], radius=int(size * 0.22), fill=(255, 255, 255, 255))
    isz = size * 0.65
    icon_fn(d, (pad + (size - isz) / 2, pad + (size - isz) / 2, isz))
    return layer


def featured(out):
    w, h = W * SS, H * SS
    im = gradient(w, h).convert("RGBA")
    blobs = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blobs)
    bd.ellipse([1120 * SS, -320 * SS, 1820 * SS, 340 * SS], fill=(255, 255, 255, 34))
    bd.ellipse([-300 * SS, 480 * SS, 400 * SS, 1180 * SS], fill=(255, 255, 255, 26))
    im.alpha_composite(blobs)

    random.seed(94)
    dots = ImageDraw.Draw(im)
    placed = 0
    while placed < 26:
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 170 < x < 1370 and 100 < y < 760:
            continue
        r = random.choice([3, 4, 5, 6])
        c = random.choice([(255, 255, 255, 230), (190, 245, 215, 230), (255, 214, 102, 230)])
        dots.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=c)
        placed += 1

    size = 345 * SS
    specs = [
        (icon_store, 395, 470, -8),
        (icon_pin, 768, 335, 5),
        (icon_network, 1141, 490, 9),
    ]
    for i in [1, 0, 2]:
        fn, cx, cy, rot = specs[i]
        b = badge(fn, size).rotate(rot, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(b, (int(cx * SS - b.width / 2), int(cy * SS - b.height / 2)))
    im = im.convert("RGB").resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)
    return out


# ---------------------------------------------------------------- dot plot (matplotlib)
SEARCHES = [  # customer searches only (Set A), Ubersuggest US, 2026-12-29
    ("oil change near me", 1_500_000, "unit profile + page"),
    ("jiffy lube near me", 368_000, "unit profile"),
    ("domino's store locator", 49_500, "corporate locator"),
    ("subway store locator", 14_800, "corporate locator"),
    ("great clips near me open now", 1_900, "unit hours + page"),
]


def dot_plot(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    for f in ("Inter-Regular.otf", "Inter-SemiBold.otf", "Inter-Bold.otf", "Inter-Medium.otf"):
        font_manager.fontManager.addfont(FONT_DIR + f)
    plt.rcParams["font.family"] = "Inter"

    ink, sub, grid = "#16241c", "#5b6b62", "#dfe7e2"
    unit_c, corp_c = "#0f8a52", "#7a3fd0"
    fig = plt.figure(figsize=(15.36, 8.64), dpi=100)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0.27, 0.235, 0.62, 0.54])
    ys = list(range(len(SEARCHES)))[::-1]
    for y, (term, vol, owner) in zip(ys, SEARCHES):
        c = corp_c if owner.startswith("corporate") else unit_c
        ax.hlines(y, 1000, vol, color=grid, linewidth=3, zorder=1)
        ax.scatter([vol], [y], s=420, color=c, zorder=3, edgecolor="white", linewidth=2.5)
        ax.text(vol * 1.28, y, f"{vol:,}", va="center", ha="left", fontsize=17, fontweight="bold", color=ink)
    ax.set_xscale("log")
    ax.set_xlim(1000, 6_000_000)
    ax.set_ylim(-0.6, len(SEARCHES) - 0.4)
    ax.set_yticks(ys)
    ax.set_yticklabels([t for t, _, _ in SEARCHES], fontsize=17, color=ink)
    ax.set_xticks([1_000, 10_000, 100_000, 1_000_000])
    ax.set_xticklabels(["1K", "10K", "100K", "1M"], fontsize=14, color=sub)
    ax.tick_params(axis="y", length=0, pad=14)
    ax.tick_params(axis="x", length=0, pad=8)
    ax.grid(axis="x", color=grid, linewidth=1)
    ax.set_axisbelow(True)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xlabel("Monthly US searches (log scale)", fontsize=14, color=sub, labelpad=10)

    fig.text(0.047, 0.90, "Customers search the brand first, then need one location",
             fontsize=30, fontweight="bold", color=ink)
    fig.text(0.047, 0.845, "US monthly searches for five franchise customer searches, by who should win each one",
             fontsize=17, color=sub)
    # legend
    lx, ly = 0.047, 0.088
    fig.text(lx, ly, "\u25CF", fontsize=20, color=unit_c, va="center")
    fig.text(lx + 0.018, ly, "Won by each location's profile and page", fontsize=15, color=ink, va="center")
    fig.text(lx + 0.29, ly, "\u25CF", fontsize=20, color=corp_c, va="center")
    fig.text(lx + 0.308, ly, "Won by the corporate store locator", fontsize=15, color=ink, va="center")
    fig.text(0.047, 0.03, "Source: Ubersuggest, US monthly search volume, December 29, 2026. "
             "\"Near me\" figures are national totals. Brand names are search examples only.",
             fontsize=12.5, color=sub)
    tmp = out + ".png"
    fig.savefig(tmp, dpi=100, facecolor="white")
    plt.close(fig)
    Image.open(tmp).convert("RGB").save(out, "WEBP", quality=90, method=6)
    return out


# ---------------------------------------------------------------- swimlane
LANES = [("Corporate", "brand team"), ("Franchisee", "outgoing and new owner")]
STEPS = [  # (lane index, column, title, detail)
    (0, 0, "Keep the same profile", "Edit the existing listing. Google allows one profile per location, and its reviews stay put."),
    (0, 1, "Confirm the primary owner", "The brand's account stays the one primary owner of the profile."),
    (1, 1, "Outgoing owner steps off", "A primary owner can't leave until ownership moves, so the brand should hold it."),
    (0, 2, "Remove old access", "Only owners can add or remove users. Remove the outgoing franchisee."),
    (1, 3, "New owner joins as manager", "Managers can edit the profile but can't add users or remove it."),
    (1, 4, "Update what changed", "New phone, hours or photos. A changed address may need verifying again."),
]


def swimlane(out):
    s = SS
    im = Image.new("RGB", (W * s, H * s), WHITE)
    d = ImageDraw.Draw(im)
    ink, sub = (22, 36, 28), (91, 107, 98)
    green, violet = (15, 138, 82), (122, 63, 208)
    lane_bg = [(243, 238, 252), (234, 247, 240)]
    f_title = font("Inter-Bold.otf", 40 * s)
    f_sub = font("Inter-Medium.otf", 21 * s)
    f_lane = font("Inter-Bold.otf", 24 * s)
    f_lane2 = font("Inter-Medium.otf", 16 * s)
    f_step = font("Inter-Bold.otf", 19 * s)
    f_det = font("Inter-Medium.otf", 15 * s)
    f_num = font("Inter-Bold.otf", 17 * s)
    f_src = font("Inter-Medium.otf", 15 * s)

    d.text((64 * s, 52 * s), "When a franchise location is sold: who does what", font=f_title, fill=ink)
    d.text((64 * s, 108 * s), "Business Profile steps in order, split between the brand team and the unit",
           font=f_sub, fill=sub)

    left, right = 64, W - 64
    lane_label_w = 200
    top, lane_h, gap = 170, 268, 18
    cols = 5
    col_w = (right - left - lane_label_w) / cols
    for i, (a, b) in enumerate(LANES):
        y0 = top + i * (lane_h + gap)
        d.rounded_rectangle([left * s, y0 * s, right * s, (y0 + lane_h) * s], radius=20 * s, fill=lane_bg[i])
        d.text(((left + 24) * s, (y0 + lane_h / 2 - 26) * s), a, font=f_lane, fill=violet if i == 0 else green)
        d.text(((left + 24) * s, (y0 + lane_h / 2 + 8) * s), b, font=f_lane2, fill=sub)

    def wrap(text, f, maxw):
        words, lines, cur = text.split(), [], ""
        for w_ in words:
            t = (cur + " " + w_).strip()
            if d.textlength(t, font=f) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = w_
        lines.append(cur)
        return lines

    boxes = []
    bw, bh = col_w - 22, 210
    for n, (lane, col, title, det) in enumerate(STEPS, start=1):
        x0 = left + lane_label_w + col * col_w + 11
        y0 = top + lane * (lane_h + gap) + (lane_h - bh) / 2
        accent = violet if lane == 0 else green
        d.rounded_rectangle([x0 * s, y0 * s, (x0 + bw) * s, (y0 + bh) * s], radius=16 * s, fill=WHITE,
                            outline=accent, width=3 * s)
        cx, cy, r = x0 + 26, y0 + 28, 15
        d.ellipse([(cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s], fill=accent)
        tw = d.textlength(str(n), font=f_num)
        d.text((cx * s - tw / 2, (cy - 11) * s), str(n), font=f_num, fill=WHITE)
        y = y0 + 52
        for line in wrap(title, f_step, (bw - 32) * s):
            d.text(((x0 + 16) * s, y * s), line, font=f_step, fill=ink)
            y += 25
        y += 6
        for line in wrap(det, f_det, (bw - 32) * s):
            d.text(((x0 + 16) * s, y * s), line, font=f_det, fill=sub)
            y += 21
        boxes.append((x0, y0, bw, bh))

    def arrow(p, q):
        d.line([(p[0] * s, p[1] * s), (q[0] * s, q[1] * s)], fill=(150, 160, 155), width=3 * s)
        import math
        ang = math.atan2(q[1] - p[1], q[0] - p[0])
        L = 12
        a1 = (q[0] - L * math.cos(ang - 0.45), q[1] - L * math.sin(ang - 0.45))
        a2 = (q[0] - L * math.cos(ang + 0.45), q[1] - L * math.sin(ang + 0.45))
        d.polygon([(q[0] * s, q[1] * s), (a1[0] * s, a1[1] * s), (a2[0] * s, a2[1] * s)], fill=(150, 160, 155))

    def mid_r(b):
        return (b[0] + b[2], b[1] + b[3] / 2)

    def mid_l(b):
        return (b[0], b[1] + b[3] / 2)

    def bot(b):
        return (b[0] + b[2] / 2, b[1] + b[3])

    def topc(b):
        return (b[0] + b[2] / 2, b[1])

    arrow(mid_r(boxes[0]), (mid_l(boxes[1])[0] - 2, mid_l(boxes[1])[1]))
    arrow(bot(boxes[1]), (topc(boxes[2])[0], topc(boxes[2])[1] - 2))
    arrow(mid_r(boxes[1]), (mid_l(boxes[3])[0] - 2, mid_l(boxes[3])[1]))
    # step 4 (corporate col 2) down-right to step 5 (unit col 3)
    p = bot(boxes[3]); q = mid_l(boxes[4])
    d.line([(p[0] * s, p[1] * s), (p[0] * s, q[1] * s)], fill=(150, 160, 155), width=3 * s)
    arrow((p[0], q[1]), (q[0] - 2, q[1]))
    arrow(mid_r(boxes[4]), (mid_l(boxes[5])[0] - 2, mid_l(boxes[5])[1]))

    d.text((64 * s, 772 * s),
           "Source: Google Business Profile Help, \"Manage your Business Profile owners & managers,\"",
           font=f_src, fill=sub)
    d.text((64 * s, 798 * s),
           "\"Guidelines for representing your business on Google\" and \"Edit your business address,\" checked December 2026.",
           font=f_src, fill=sub)
    im = im.resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)
    return out


if __name__ == "__main__":
    out_dir = sys.argv[1].rstrip("/")
    print(featured(f"{out_dir}/local-seo-for-franchises-featured.webp"))
    print(dot_plot(f"{out_dir}/local-seo-for-franchises-customer-searches.webp"))
    print(swimlane(f"{out_dir}/local-seo-for-franchises-unit-sale-swimlane.webp"))
