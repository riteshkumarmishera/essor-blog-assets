"""Images for Essor post p097 "seo for glass manufacturers" (PIL + matplotlib).

Builds:
  seo-for-glass-manufacturers-featured.webp      badge-cluster featured image, glass-edge green lane (~110 deg)
  seo-for-glass-manufacturers-spec-chain.webp    three-node flow diagram (spec -> bid -> order) with return arrow
  seo-for-glass-manufacturers-product-searches.webp  packed bubbles, area ~ US monthly searches

KW-VOL-002 pre-render check (bubble data points, all customer-side product terms,
none is the dashboard / agency-shopping term): spandrel glass 3,600; curtain wall
glass 1,600; bird friendly glass 480; acoustic laminated glass 480
(Ubersuggest US, A01 2026-12-30).

Usage: python seo_for_glass_manufacturers_images.py <out_dir>
"""
import math
import os
import random
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch
from PIL import Image, ImageDraw, ImageFilter

W, H = 1536, 864
SS = 2
FONT_DIR = "/usr/share/fonts/opentype/inter/"

BG1 = (66, 164, 50)     # glass-edge green, hue ~110
BG2 = (34, 120, 30)
DARK = (24, 84, 24)     # icon primary
LIGHT = (180, 230, 166)  # icon secondary (pale green)
WHITE = (255, 255, 255)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(w, h):
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    for x in range(w):
        d.line([(x, 0), (x, h)], fill=lerp(BG1, BG2, x / w))
    return im


def icon_pane(d, box):
    """Window pane: dark frame, four pale panes, white diagonal glints (reads as glass)."""
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    d.rounded_rectangle([P(4, 4), P(96, 96)], radius=int(s * 0.10), fill=DARK)
    for (u, v) in ((13, 13), (53, 13), (13, 53), (53, 53)):
        d.rounded_rectangle([P(u, v), P(u + 34, v + 34)], radius=int(s * 0.04), fill=LIGHT)
    w = int(s * 0.06)
    d.line([P(18, 40), P(40, 18)], fill=WHITE, width=w)
    d.line([P(58, 80), P(80, 58)], fill=WHITE, width=w)
    d.line([P(24, 44), P(44, 24)], fill=WHITE, width=int(w * 0.5))


def icon_clipboard(d, box):
    """Clipboard with clip and a large check mark (the estimator's quote check)."""
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    d.rounded_rectangle([P(14, 10), P(86, 98)], radius=int(s * 0.10), fill=DARK)
    d.rounded_rectangle([P(22, 22), P(78, 90)], radius=int(s * 0.05), fill=WHITE)
    d.rounded_rectangle([P(34, 2), P(66, 20)], radius=int(s * 0.06), fill=LIGHT)
    d.ellipse([P(45, 5), P(55, 15)], fill=DARK)
    d.line([P(32, 56), P(46, 72), P(70, 40)], fill=(230, 140, 20), width=int(s * 0.10), joint="curve")
    for (u, v) in ((32, 56), (46, 72), (70, 40)):
        cx, cy = P(u, v)
        r = s * 0.05
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(230, 140, 20))


def icon_truck(d, box):
    """Delivery truck: tall cargo box with a pane on its side, cab, two wheels."""
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    d.rounded_rectangle([P(2, 18), P(62, 74)], radius=int(s * 0.05), fill=DARK)
    for (u0, du) in ((8, 0), (30, 0)):   # two leaning glass lites on a rack
        d.polygon([P(u0, 66), P(u0 + 12, 26), P(u0 + 26, 26), P(u0 + 14, 66)], fill=LIGHT)
        d.line([P(u0 + 13, 54), P(u0 + 19, 36)], fill=WHITE, width=int(s * 0.03))
    d.rounded_rectangle([P(61, 36), P(98, 74)], radius=int(s * 0.07), fill=DARK)
    d.rounded_rectangle([P(71, 42), P(91, 56)], radius=int(s * 0.03), fill=LIGHT)
    for u in (20, 80):
        cx, cy = P(u, 78)
        R, r = s * 0.13, s * 0.055
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=DARK)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LIGHT)


def badge(icon_fn, size):
    pad = int(size * 0.35)
    full = size + 2 * pad
    layer = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    sh = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    off = int(size * 0.06)
    sd.rounded_rectangle([pad + off * 0.3, pad + off, pad + size + off * 0.3, pad + size + off],
                         radius=int(size * 0.22), fill=(10, 50, 10, 160))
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
    bd.ellipse([1060 * SS, -340 * SS, 1800 * SS, 400 * SS], fill=(255, 255, 255, 34))
    bd.ellipse([-320 * SS, 460 * SS, 440 * SS, 1220 * SS], fill=(255, 255, 255, 26))
    im.alpha_composite(blobs)
    random.seed(97)
    dots = ImageDraw.Draw(im)
    placed = 0
    while placed < 26:
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 170 < x < 1370 and 100 < y < 770:
            continue
        r = random.choice([3, 4, 5, 6])
        c = random.choice([(255, 255, 255, 230), (210, 245, 200, 230), (255, 214, 120, 220)])
        dots.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=c)
        placed += 1
    size = 330 * SS
    specs = [(icon_pane, 400, 470, -7), (icon_clipboard, 768, 340, 6), (icon_truck, 1136, 490, 8)]
    for i in [1, 0, 2]:
        fn, cx, cy, rot = specs[i]
        b = badge(fn, size).rotate(rot, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(b, (int(cx * SS - b.width / 2), int(cy * SS - b.height / 2)))
    im = im.convert("RGB").resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)


INK = "#1F2328"
MUTED = "#5B636E"
ACCENT = "#3A33B8"
TINT = "#ECEBFF"
TINT2 = "#D6D3FF"
SURFACE = "#FFFFFF"


def setup_fonts():
    for f in ("Inter-Regular.otf", "Inter-Medium.otf", "Inter-SemiBold.otf", "Inter-Bold.otf"):
        p = FONT_DIR + f
        if os.path.exists(p):
            font_manager.fontManager.addfont(p)
    plt.rcParams["font.family"] = "Inter"


def spec_chain(out_png):
    """Horizontal 3-node flow, large type for 380px phones."""
    fig = plt.figure(figsize=(12, 8), dpi=110)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 120)
    ax.set_ylim(0, 80)
    ax.axis("off")
    fig.patch.set_facecolor(SURFACE)
    nodes = [
        (20, "Architect or\nspecifier", "Writes the\nglass spec", "Makeup data,\ncertifications"),
        (60, "Glazing\ncontractor", "Bids, then\nsubmits", "Capability\nmatrix"),
        (100, "Fabricator or\nmanufacturer", "Fills orders\nand reorders", "Project and\nreplacement\npages"),
    ]
    ax.text(60, 75.5, "The specification chain", ha="center", va="center", fontsize=26,
            fontweight="bold", color=INK)
    for i, (x, name, does, page) in enumerate(nodes):
        ax.add_patch(FancyBboxPatch((x - 15, 52), 30, 16, boxstyle="round,pad=0,rounding_size=2.5",
                                    facecolor=ACCENT, edgecolor="none"))
        ax.text(x, 60, name, ha="center", va="center", fontsize=21, fontweight="bold",
                color="white", linespacing=1.15)
        ax.text(x, 44, does, ha="center", va="center", fontsize=19, color=INK, linespacing=1.2)
        ax.add_patch(FancyBboxPatch((x - 15, 17), 30, 18, boxstyle="round,pad=0,rounding_size=2",
                                    facecolor=TINT, edgecolor=TINT2, linewidth=2))
        ax.text(x, 32.3, "YOUR PAGE", ha="center", va="center", fontsize=12.5, fontweight="bold",
                color=ACCENT)
        ax.text(x, 24.5, page, ha="center", va="center", fontsize=18, color=INK, linespacing=1.15)
        if i < 2:
            ax.add_patch(FancyArrowPatch((x + 15.8, 60), (x + 24.2, 60), arrowstyle="-|>",
                                         mutation_scale=34, linewidth=4, color=INK))
    # return arrow: from node 3 bottom box, along the bottom, up to node 1
    ax.add_patch(FancyArrowPatch((100, 16.2), (20, 16.2), connectionstyle="arc3,rad=-0.16",
                                 arrowstyle="-|>", mutation_scale=30, linewidth=3.5,
                                 color=ACCENT, linestyle=(0, (4, 2))))
    ax.text(60, 4.6, "Project pages feed the next spec", ha="center", va="center", fontsize=19,
            fontweight="bold", color=ACCENT)
    fig.savefig(out_png, facecolor=SURFACE)
    plt.close(fig)


BUBBLES = [  # term, US monthly searches (Ubersuggest US, 2026-12-30, via A01)
    ("spandrel glass", 3600),
    ("curtain wall glass", 1600),
    ("bird friendly glass", 480),
    ("acoustic laminated glass", 480),
]


def bubbles(out_png):
    """Proportional bubbles on one baseline: area matches US monthly searches."""
    fig = plt.figure(figsize=(12, 7.2), dpi=110)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 120)
    ax.set_ylim(3, 75)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_facecolor(SURFACE)
    k = 22 / math.sqrt(3600)
    base = 17
    x = 5.0
    fills = [ACCENT, "#6A63D9", "#9C97EA", "#9C97EA"]
    labels = ["spandrel glass", "curtain wall\nglass", "bird friendly\nglass", "acoustic\nlaminated glass"]
    vsize = [30, 25, 19, 19]
    gaps = [2.2, 2.2, 3.4]
    centers = []
    for i, (t, v) in enumerate(BUBBLES):
        r = k * math.sqrt(v)
        cx, cy = x + r, base + r
        centers.append((cx, cy, r))
        ax.add_patch(Circle((cx, cy), r, facecolor=fills[i], edgecolor="white", linewidth=3))
        ax.text(cx, cy, f"{v:,}", ha="center", va="center", fontsize=vsize[i], fontweight="bold",
                color="white")
        ax.text(cx, base - 2.2, labels[i], ha="center", va="top", fontsize=18 if i < 2 else 16,
                color=INK, fontweight="medium", linespacing=1.15)
        x = cx + r + (gaps[i] if i < 3 else 0)
    ax.text(3, 71, "US monthly searches for glass product terms", ha="left", va="center", fontsize=24,
            fontweight="bold", color=INK)
    ax.text(3, 66.2, "Bubble area matches search volume", ha="left", va="center", fontsize=16, color=MUTED)
    fig.savefig(out_png, facecolor=SURFACE)
    plt.close(fig)
    return centers


def to_webp(png, webp):
    Image.open(png).convert("RGB").save(webp, "WEBP", quality=90, method=6)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    setup_fonts()
    featured(os.path.join(out, "seo-for-glass-manufacturers-featured.webp"))
    p1 = os.path.join(out, "spec-chain.png")
    spec_chain(p1)
    to_webp(p1, os.path.join(out, "seo-for-glass-manufacturers-spec-chain.webp"))
    p2 = os.path.join(out, "bubbles.png")
    print(bubbles(p2))
    to_webp(p2, os.path.join(out, "seo-for-glass-manufacturers-product-searches.webp"))
