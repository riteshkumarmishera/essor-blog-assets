"""Gate 4 re-render for Essor post p095 "seo for manufacturing companies".

Builds:
  seo-for-manufacturing-companies-ai-overview-rings.webp
    Three ring gauges (full ring = 100% of queries), same Conductor data and
    source line as the retired dot-on-scale chart (media 1883). Replaces the
    horizontal track form, which read too close to run 094's dot plot.

Data (Conductor, Industrials 2026 AEO/GEO benchmarks, AI Overview data
collected Sep 15 to Oct 12, 2025): capital goods 8.8%, industrials overall
18.8%, commercial and professional services 23.2%.
No keyword data on this chart, so KW-VOL-001 does not apply to its labels.

Usage: python seo_for_manufacturing_aio_rings.py <out_dir>
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Wedge
from PIL import Image

FONT_DIR = "/usr/share/fonts/opentype/inter/"
INK = "#1F2328"
MUTED = "#5B636E"
TRACK = "#F3E3CC"     # pale amber track (unfilled part of the ring)
ACCENT = "#B86A00"    # amber-brown, one series color
SURFACE = "#FFFFFF"

AIO = [  # (label line 1, label line 2, share %)
    ("Capital goods", "lowest subindustry", 8.8),
    ("Industrials overall", "all segments", 18.8),
    ("Commercial & professional", "services, highest subindustry", 23.2),
]


def setup_fonts():
    for f in ("Inter-Regular.otf", "Inter-Medium.otf", "Inter-SemiBold.otf", "Inter-Bold.otf"):
        p = FONT_DIR + f
        if os.path.exists(p):
            font_manager.fontManager.addfont(p)
    plt.rcParams["font.family"] = "Inter"


def rings(out_png):
    fig = plt.figure(figsize=(12, 6.75), dpi=128)  # 1536 x 864
    fig.patch.set_facecolor(SURFACE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.75)
    ax.set_aspect("equal")
    ax.axis("off")

    r_out, width = 1.45, 0.42
    cy = 3.35
    for i, (l1, l2, v) in enumerate(AIO):
        cx = 2.15 + i * 3.85
        ax.add_patch(Wedge((cx, cy), r_out, 0, 360, width=width, facecolor=TRACK, edgecolor="none"))
        start = 90 - 360 * v / 100.0
        ax.add_patch(Wedge((cx, cy), r_out, start, 90, width=width, facecolor=ACCENT, edgecolor="none"))
        ax.text(cx, cy + 0.05, f"{v}%", ha="center", va="center", fontsize=34,
                fontweight="bold", color=INK)
        ax.text(cx, cy - 2.0, l1, ha="center", va="center", fontsize=17,
                fontweight="semibold", color=INK)
        ax.text(cx, cy - 2.42, l2, ha="center", va="center", fontsize=14, color=MUTED)

    ax.text(0.45, 6.25, "Share of Google queries showing an AI Overview",
            fontsize=22, fontweight="semibold", color=INK, va="center")
    ax.text(0.45, 5.78, "Industrials, with the lowest and highest subindustries Conductor reported. Full ring = 100% of queries.",
            fontsize=13.5, color=MUTED, va="center")
    ax.text(0.45, 0.32, "Source: Conductor, Industrials 2026 AEO/GEO benchmarks; AI Overview data collected Sep 15 to Oct 12, 2025",
            fontsize=11.5, color=MUTED, va="center")
    fig.savefig(out_png, facecolor=SURFACE)
    plt.close(fig)


def to_webp(png, webp):
    Image.open(png).convert("RGB").save(webp, "WEBP", quality=90, method=6)
    os.remove(png)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "images"
    setup_fonts()
    p = os.path.join(out, "_tmp_rings.png")
    rings(p)
    to_webp(p, os.path.join(out, "seo-for-manufacturing-companies-ai-overview-rings.webp"))
    print("done")
