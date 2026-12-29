"""Images for Essor post p095 "seo for manufacturing companies" (PIL + matplotlib).

Builds:
  seo-for-manufacturing-companies-featured.webp        badge-cluster featured image, amber lane (~38 deg)
  seo-for-manufacturing-companies-buyer-searches.webp  scatter: US monthly volume vs CPC, 6 buyer-side searches
  seo-for-manufacturing-companies-ai-overview-share.webp  dot-on-scale: Conductor AIO share, 3 segments

KW-VOL-002 pre-render check (chart 1 data points, all buyer-side, none is a
dashboard / agency-shopping term): injection molding companies, custom metal
fabrication near me, electronic contract manufacturer, contract manufacturers
near me, precision machining near me, cnc machining quote.

Usage: python seo_for_manufacturing_images.py <out_dir>
"""
import os
import random
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFilter

W, H = 1536, 864
SS = 2
FONT_DIR = "/usr/share/fonts/opentype/inter/"

# ---------------------------------------------------------------- featured
BG1 = (236, 156, 22)    # amber, hue ~38
BG2 = (196, 112, 8)     # deeper amber, same hue family
DARK = (122, 64, 4)     # icon primary (dark amber-brown)
LIGHT = (250, 204, 120)  # icon secondary (pale amber)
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


def icon_factory(d, box):
    """Factory: sawtooth roof, tall chimney with smoke puff, square windows, door."""
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    # chimney (behind body)
    d.rectangle([P(70, 8), P(84, 50)], fill=DARK)
    # smoke puffs
    for (u, v, r) in ((80, 2, 5), (90, -4, 4)):
        cx, cy = P(u, v)
        d.ellipse([cx - r * s / 100, cy - r * s / 100, cx + r * s / 100, cy + r * s / 100], fill=LIGHT)
    # body
    d.rectangle([P(4, 50), P(96, 96)], fill=DARK)
    # sawtooth roof: three teeth rising to the right
    for i in range(3):
        a = 4 + i * 22
        d.polygon([P(a, 50), P(a, 30), P(a + 22, 50)], fill=DARK)
    # square windows (two rows of three, offset from a stripe pattern)
    for u in (12, 30, 48):
        d.rectangle([P(u, 58), P(u + 11, 69)], fill=LIGHT)
    # door
    d.rectangle([P(68, 66), P(86, 96)], fill=LIGHT)
    d.rectangle([P(12, 76), P(23, 87)], fill=LIGHT)
    d.rectangle([P(30, 76), P(41, 87)], fill=LIGHT)


def icon_gear(d, box):
    """Gear: 8 rectangular teeth, solid body, light hub ring, white bore."""
    import math
    x0, y0, s = box
    cx, cy = x0 + s / 2, y0 + s / 2
    R = s * 0.37
    tooth_w, tooth_h = s * 0.19, s * 0.12
    for k in range(8):
        ang = k * math.pi / 4
        # tooth as rotated rectangle polygon
        dx, dy = math.cos(ang), math.sin(ang)
        px_, py_ = -dy, dx
        inner, outer = R * 0.85, R + tooth_h
        pts = []
        for (r, side) in ((inner, -1), (outer, -1), (outer, 1), (inner, 1)):
            pts.append((cx + dx * r + px_ * side * tooth_w / 2, cy + dy * r + py_ * side * tooth_w / 2))
        d.polygon(pts, fill=DARK)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=DARK)
    r2 = R * 0.5
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=LIGHT)
    r3 = R * 0.28
    d.ellipse([cx - r3, cy - r3, cx + r3, cy + r3], fill=WHITE)


def icon_magnifier(d, box):
    """Magnifying glass: thick ring, pale lens with glint, long angled handle."""
    x0, y0, s = box
    P = lambda u, v: (x0 + u * s / 100, y0 + v * s / 100)
    # handle first (long, thick, rounded, 45 degrees)
    d.line([P(58, 58), P(92, 92)], fill=DARK, width=int(s * 0.16))
    for (u, v) in ((92, 92),):
        cx, cy = P(u, v)
        r = s * 0.08
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=DARK)
    # ring
    cx, cy = P(40, 40)
    R, r = s * 0.36, s * 0.25
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=DARK)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LIGHT)
    # glint (curved arc in white)
    d.arc([cx - r * 0.7, cy - r * 0.7, cx + r * 0.7, cy + r * 0.7], start=190, end=260,
          fill=WHITE, width=int(s * 0.05))


def badge(icon_fn, size):
    pad = int(size * 0.35)
    full = size + 2 * pad
    layer = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    sh = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    off = int(size * 0.06)
    sd.rounded_rectangle([pad + off * 0.3, pad + off, pad + size + off * 0.3, pad + size + off],
                         radius=int(size * 0.22), fill=(70, 34, 0, 150))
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
    bd.ellipse([1080 * SS, -320 * SS, 1780 * SS, 380 * SS], fill=(255, 255, 255, 36))
    bd.ellipse([-300 * SS, 480 * SS, 420 * SS, 1200 * SS], fill=(255, 255, 255, 28))
    im.alpha_composite(blobs)

    random.seed(95)
    dots = ImageDraw.Draw(im)
    placed = 0
    while placed < 26:
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        if 170 < x < 1370 and 100 < y < 760:
            continue
        r = random.choice([3, 4, 5, 6])
        c = random.choice([(255, 255, 255, 230), (255, 232, 180, 230), (120, 60, 0, 200)])
        dots.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=c)
        placed += 1

    size = 345 * SS
    specs = [
        (icon_factory, 395, 470, -7),
        (icon_gear, 768, 335, 6),
        (icon_magnifier, 1141, 490, 9),
    ]
    for i in [1, 0, 2]:
        fn, cx, cy, rot = specs[i]
        b = badge(fn, size).rotate(rot, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(b, (int(cx * SS - b.width / 2), int(cy * SS - b.height / 2)))
    im = im.convert("RGB").resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)
    return out


# ---------------------------------------------------------------- charts
INK = "#1F2328"
MUTED = "#5B636E"
GRID = "#E3E6EA"
ACCENT = "#B86A00"   # amber-brown series color (one series per chart)
SURFACE = "#FFFFFF"


def setup_fonts():
    for f in ("Inter-Regular.otf", "Inter-Medium.otf", "Inter-SemiBold.otf", "Inter-Bold.otf"):
        p = FONT_DIR + f
        if os.path.exists(p):
            font_manager.fontManager.addfont(p)
    plt.rcParams["font.family"] = "Inter"


SEARCHES = [  # (term, US monthly searches, CPC USD) - Ubersuggest, US, 2026-12-29
    ("injection molding companies", 1900, 24.35),
    ("custom metal fabrication near me", 1600, 6.48),
    ("electronic contract manufacturer", 1600, 11.93),
    ("contract manufacturers near me", 480, 21.87),
    ("precision machining near me", 390, 9.96),
    ("cnc machining quote", 110, 62.32),
]


def buyer_scatter(out_png):
    fig, ax = plt.subplots(figsize=(12, 6.75), dpi=128)
    fig.patch.set_facecolor(SURFACE)
    xs = [v for _, v, _ in SEARCHES]
    ys = [c for _, _, c in SEARCHES]
    ax.scatter(xs, ys, s=170, color=ACCENT, edgecolor=SURFACE, linewidth=2, zorder=3)
    offsets = {
        "injection molding companies": (-10, 12, "right"),
        "custom metal fabrication near me": (14, -8, "left"),
        "electronic contract manufacturer": (-12, 8, "right"),
        "contract manufacturers near me": (12, 6, "left"),
        "precision machining near me": (12, -14, "left"),
        "cnc machining quote": (14, -4, "left"),
    }
    for term, v, c in SEARCHES:
        dx, dy, ha = offsets[term]
        ax.annotate(f"{term}\n{v:,}/mo, ${c:.2f}", (v, c), xytext=(dx, dy), textcoords="offset points",
                    ha=ha, va="center", fontsize=11, color=INK, linespacing=1.3)
    ax.set_xlim(0, 2150)
    ax.set_ylim(0, 70)
    ax.set_xlabel("US monthly searches", fontsize=12, color=MUTED, labelpad=10)
    ax.set_ylabel("Estimated cost per click (USD)", fontsize=12, color=MUTED, labelpad=10)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"${v:.0f}"))
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=11, length=0)
    fig.text(0.07, 0.95, "Buyer searches: volume vs. what advertisers pay per click",
             fontsize=18, fontweight="semibold", color=INK)
    fig.text(0.07, 0.905, "Six searches a manufacturer's customers type. The quote-stage search is small but costs the most per click.",
             fontsize=12, color=MUTED)
    fig.text(0.07, 0.03, "Source: Ubersuggest, US monthly search volume and estimated CPC, December 2026",
             fontsize=10.5, color=MUTED)
    fig.subplots_adjust(left=0.09, right=0.97, top=0.85, bottom=0.15)
    fig.savefig(out_png, facecolor=SURFACE)
    plt.close(fig)


AIO = [  # (segment, AIO share of page-one queries %) - Conductor, Sep 15 to Oct 12, 2025
    ("Capital goods", 8.8),
    ("Industrials overall", 18.8),
    ("Commercial & professional services", 23.2),
]


def aio_scale(out_png):
    fig, ax = plt.subplots(figsize=(12, 5.4), dpi=128)
    fig.patch.set_facecolor(SURFACE)
    ys = [2, 1, 0]
    for (label, v), y in zip(AIO, ys):
        ax.plot([0, 30], [y, y], color=GRID, linewidth=6, solid_capstyle="round", zorder=1)
        ax.plot([0, v], [y, y], color="#F2C27A", linewidth=6, solid_capstyle="round", zorder=2)
        ax.scatter([v], [y], s=260, color=ACCENT, edgecolor=SURFACE, linewidth=2.5, zorder=3)
        ax.text(v + 0.9, y + 0.02, f"{v}%", va="center", ha="left", fontsize=15,
                fontweight="semibold", color=INK)
        ax.text(-0.6, y, label, va="center", ha="right", fontsize=13, color=INK)
    ax.set_xlim(-0.2, 30.5)
    ax.set_ylim(-0.6, 2.6)
    ax.set_yticks([])
    ax.set_xticks([0, 5, 10, 15, 20, 25, 30])
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    ax.tick_params(colors=MUTED, labelsize=11, length=0)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    fig.text(0.04, 0.93, "Share of page-one Google queries showing an AI Overview",
             fontsize=18, fontweight="semibold", color=INK)
    fig.text(0.04, 0.865, "Industrials, with the lowest and highest subindustries Conductor reported",
             fontsize=12, color=MUTED)
    fig.text(0.04, 0.035, "Source: Conductor, Industrials 2026 AEO/GEO benchmarks; AI Overview data collected Sep 15 to Oct 12, 2025",
             fontsize=10.5, color=MUTED)
    fig.subplots_adjust(left=0.30, right=0.96, top=0.80, bottom=0.17)
    fig.savefig(out_png, facecolor=SURFACE)
    plt.close(fig)


def to_webp(png, webp):
    Image.open(png).convert("RGB").save(webp, "WEBP", quality=90, method=6)
    os.remove(png)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "images"
    setup_fonts()
    featured(os.path.join(out, "seo-for-manufacturing-companies-featured.webp"))
    p = os.path.join(out, "_tmp_scatter.png")
    buyer_scatter(p)
    to_webp(p, os.path.join(out, "seo-for-manufacturing-companies-buyer-searches.webp"))
    p = os.path.join(out, "_tmp_aio.png")
    aio_scale(p)
    to_webp(p, os.path.join(out, "seo-for-manufacturing-companies-ai-overview-share.webp"))
    print("done")
