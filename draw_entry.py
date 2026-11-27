#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Draw the newspaper-style entry image for 26 November 2026.

Every word on the page is set by this program with Pillow; no photo,
no scanned page and no downloaded artwork is used. The page is a
single front page: masthead, one lead story, four panels and a
ticker strip along the bottom.

Stories were checked on the evening of 26 November 2026 (JST) across
several outlets; see news-brief-20261126-verified.md for sources.
Morning re-check on 27 November (JST) added the Kuwait drone attack
(Thursday afternoon, Kuwait time) and the ECB leadership pick, and
the nor'easter's Thursday toll: record tides and 680,000 without power.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (163, 18, 18)
BLUE = (29, 63, 115)
BAND = (24, 24, 24)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hrule(draw, x0, x1, y, width=2):
    draw.line([(x0, y), (x1, y)], fill=INK, width=width)


def fit_font(draw, path, text, start, max_w):
    """Largest font size at or below start whose text fits max_w."""
    size = start
    while size > 10 and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 2
    return font(path, size)


def panel(draw, x, y, w, kicker, headline, body):
    hrule(draw, x, x + w, y, width=3)
    y += 10
    draw.text((x, y), kicker, font=font(SANS_BOLD, 16), fill=RED)
    y += 24
    y = draw_wrapped(draw, x, y, headline, font(SERIF, 27), w, INK, 33)
    y += 6
    y = draw_wrapped(draw, x, y, body, font(SANS, 18), w, INK, 24)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 44
    right = W - mx
    cw = right - mx  # content width

    # ---- Masthead -------------------------------------------------
    y = 22
    name = "THE WORLD IN ONE DAY"
    nf = font(SERIF, 40)
    d.text(((W - d.textlength(name, font=nf)) / 2, y), name, font=nf, fill=INK)
    y += 54
    hrule(d, mx, right, y, width=2)
    y += 8
    date = "26 NOVEMBER 2026"
    df = fit_font(d, SERIF, date, 84, cw)
    d.text(((W - d.textlength(date, font=df)) / 2, y), date, font=df, fill=RED)
    y += df.size + 14
    sub = "THURSDAY  -  FIVE BIG STORIES  -  CHECKED ACROSS OUTLETS"
    sf = font(SANS_BOLD, 18)
    d.text(((W - d.textlength(sub, font=sf)) / 2, y), sub, font=sf, fill=INK)
    y += 30
    hrule(d, mx, right, y, width=4)
    y += 5
    hrule(d, mx, right, y, width=1)
    y += 14

    # ---- Lead story: Thanksgiving nor'easter ----------------------
    d.text((mx, y), "UNITED STATES  -  THANKSGIVING", font=font(SANS_BOLD, 17), fill=BLUE)
    y += 26
    lead_head = "A NOR'EASTER STEALS THANKSGIVING"
    hf = fit_font(d, SERIF, lead_head, 52, cw)
    d.text((mx, y), lead_head, font=hf, fill=INK)
    y += hf.size + 12
    lead_body = (
        "A powerful storm peaks on Thanksgiving itself along the US East "
        "Coast: gusts to 70 mph, record tides at Cape May topping Sandy, "
        "and 680,000 homes without power from Georgia to New York. New "
        "Jersey declares a state of emergency and the 100th Macy's parade "
        "- due today - is moved to Saturday, a first in its history."
    )
    y = draw_wrapped(d, mx, y, lead_body, font(SANS, 20), cw, INK, 27)
    y += 12
    hrule(d, mx, right, y, width=2)
    y += 18

    # ---- Four panels, two by two ----------------------------------
    col_w = (cw - 28) // 2
    col2_x = mx + col_w + 28
    row1 = y
    end1 = panel(d, mx, row1, col_w,
                 "BRITAIN",
                 "100,000 veterans told to be ready",
                 "The Ministry of Defence writes to its Strategic "
                 "Reserve - former Army, Navy and RAF personnel - "
                 "asking them to update details and volunteer for "
                 "training, the first such contact since the Cold War.")
    end2 = panel(d, col2_x, row1, col_w,
                 "BRUSSELS",
                 "EU leaders clash over Ukraine loan",
                 "The 27 leaders meet to bridge divisions over a EUR "
                 "45 billion loan for Ukraine and a EUR 1.6 trillion "
                 "budget for 2028-2034. A final deal is expected in "
                 "December.")
    row2 = max(end1, end2) + 16
    panel(d, mx, row2, col_w,
          "NORTH KOREA",
          "Kim orders wider nuclear deployment",
          "Kim Jong Un inspects nuclear-material plants and orders "
          "tactical nuclear weapons deployed more widely, state media "
          "report on Thursday.")
    panel(d, col2_x, row2, col_w,
          "KUWAIT",
          "Two Italians killed in drone attack",
          "Iranian drones strike an air-defence station in Kuwait on "
          "Thursday, killing two Italian technicians working for "
          "Rheinmetall. Kuwait and Italy blame Iran, which denies "
          "any role.")

    # ---- Ticker ----------------------------------------------------
    band_y = 872
    d.rectangle([0, band_y, W, H], fill=BAND)
    d.text((mx, band_y + 12), "ALSO TODAY", font=font(SANS_BOLD, 16), fill=(255, 214, 90))
    ticker = (
        "TAIWAN confident its 15% US tariff will hold  -  "
        "HONG KONG marks a year since the Tai Po fire (168 dead)  -  "
        "MUMBAI marks 18 years since the 26/11 attacks  -  "
        "RUSSIA approves a 50tn ruble military budget  -  "
        "ECB picks Spain's de Cos to succeed Lagarde  -  "
        "ASIA shares rebound: Nikkei +0.9%, KOSPI +0.3%"
    )
    ty = band_y + 38
    ty = draw_wrapped(d, mx, ty, ticker, font(SANS, 17), cw, (240, 238, 230), 23)
    d.text((mx, band_y + 118), "Checked across Reuters, AP, CNN, Al Jazeera, The Telegraph, "
           "Sky News, Straits Times and KCNA.", font=font(SANS, 13), fill=(170, 168, 158))

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
