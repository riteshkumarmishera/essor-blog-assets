"""Gate 4 re-renders for p096 (round 1 fixes), pure PIL.

  seo-for-diamond-manufacturers-scorecard-v2.webp   1080px portrait card layout, phone-legible (A12 F2),
                                                    labels aligned with the post's <ol> (A12 label drift note)
  seo-for-diamond-manufacturers-serp-strip-v2.webp  row 2 relabeled "Reference list of synthetic diamond makers"
                                                    (A10 F1 / A07 FAIL-1); all other rows unchanged
Usage: python seo_for_diamond_manufacturers_images_r2.py <out_dir>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo_for_diamond_manufacturers_images as base  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

F, INK, MUTED, GRID, WHITE = base.F, base.INK, base.MUTED, base.GRID, base.WHITE
ACC = (74, 48, 196)
ACC_SOFT = (238, 234, 255)

ROWS = [
    ("What you make", "Stages and locations named"),
    ("How each stone is described", "Clearly natural or lab-grown"),
    ("Report numbers", "Number as text, plus lab link"),
    ("Visible stock", "Lines and ranges shown publicly"),
    ("Trade terms", "Memo and returns on a page"),
    ("Who vouches for you", "Listed where jewelers look"),
]


def scorecard_v2(out):
    w = 1080
    M = 44
    card_h, gap = 196, 22
    top = 300
    h = top + len(ROWS) * (card_h + gap) + 170
    im = Image.new("RGB", (w, h), (246, 245, 251))
    d = ImageDraw.Draw(im)
    d.text((M + 8, 56), "Supplier site scorecard", font=F("b", 62), fill=INK)
    sub = base.wrap(d, "Score each check the way a jeweler would before a first memo order.", F("r", 36), w - 2 * M - 16)
    y = 146
    for line in sub:
        d.text((M + 8, y), line, font=F("r", 36), fill=MUTED)
        y += 48
    y = top
    for i, (name, good) in enumerate(ROWS):
        x0, x1 = M, w - M
        d.rounded_rectangle([x0 + 3, y + 6, x1 + 3, y + card_h + 6], radius=26, fill=(226, 222, 240))
        d.rounded_rectangle([x0, y, x1, y + card_h], radius=26, fill=WHITE, outline=GRID, width=2)
        # number tab
        d.rounded_rectangle([x0, y, x0 + 118, y + card_h], radius=26, fill=ACC)
        d.rectangle([x0 + 60, y, x0 + 118, y + card_h], fill=ACC)
        num = str(i + 1)
        tw = d.textlength(num, font=F("b", 64))
        d.text((x0 + 59 - tw / 2, y + card_h / 2 - 40), num, font=F("b", 64), fill=WHITE)
        tx = x0 + 150
        d.text((tx, y + 30), name, font=F("b", 50), fill=INK)
        # second line: what a 2 looks like (left) + score chips (right)
        chip, cg = 66, 12
        chips_w = 3 * chip + 2 * cg
        cx0 = x1 - 30 - chips_w
        fs = 36
        txt = "2 = " + good
        while d.textlength(txt, font=F("m", fs)) > cx0 - tx - 24:
            fs -= 1
        assert fs >= 30, (good, fs)
        d.text((tx, y + 116), txt, font=F("m", fs), fill=MUTED)
        for j, lab in enumerate("012"):
            bx = cx0 + j * (chip + cg)
            by = y + 100
            d.rounded_rectangle([bx, by, bx + chip, by + chip], radius=16, outline=ACC, width=5, fill=WHITE)
            lw = d.textlength(lab, font=F("b", 38))
            d.text((bx + chip / 2 - lw / 2, by + 13), lab, font=F("b", 38), fill=ACC)
        y += card_h + gap
    y += 10
    d.rounded_rectangle([M, y, w - M, y + 128], radius=22, fill=ACC_SOFT)
    d.text((M + 30, y + 18), "0 = missing     2 = clear and checkable", font=F("s", 36), fill=INK)
    d.text((M + 30, y + 70), "1 = there, but hard to find or verify", font=F("s", 36), fill=INK)
    im.save(out, "WEBP", quality=92, method=6)
    return im.size


def serp_strip_v2(out):
    serp = list(base.SERP)
    assert serp[1][0] == 2
    serp[1] = (2, "en.wikipedia.org", "Reference list of synthetic diamond makers", "other")
    base.SERP[:] = serp
    base.serp_strip(out)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "images"
    print(scorecard_v2(os.path.join(out, "seo-for-diamond-manufacturers-scorecard-v2.webp")))
    serp_strip_v2(os.path.join(out, "seo-for-diamond-manufacturers-serp-strip-v2.webp"))
    print("done")
