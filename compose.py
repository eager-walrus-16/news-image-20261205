#!/usr/bin/env python3
"""Build the front page for the news-image-20261205 entry.

Composes a 1024x683 newspaper front page from four scene images:
a lead F-16 photo, a Fort Hood photo, a Tehran photo and a Sarov photo,
plus a numbers sidebar and an "also today" ticker. Writes a PNG.

Usage: python3 compose.py [output.png]   (default: entry.png)
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1024, 683

NAVY = (11, 30, 58)
NAVY_LIGHT = (16, 42, 74)
GOLD = (212, 160, 23)
RED = (163, 22, 33)
BLACK = (20, 20, 20)
GREY_DARK = (90, 90, 90)
GREY_MID = (150, 150, 150)
GREY_LINE = (180, 180, 180)
WHITE = (255, 255, 255)
GREY_NOTE = (154, 165, 177)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    """Load a DejaVu font, falling back to PIL's built-in bitmap font."""
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


SERIF_BOLD = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that fit max_width, word by word."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def draw_wrapped(draw, x, y, text, fnt, fill, max_width, leading):
    """Draw wrapped text starting at (x, y); return the y below it."""
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def cover(path, w, h):
    """Open an image and crop it to exactly fill a w x h box."""
    img = Image.open(path).convert("RGB")
    return ImageOps.fit(img, (w, h), method=Image.LANCZOS)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    here = os.path.dirname(os.path.abspath(__file__))
    assets = os.path.join(here, "assets")

    page = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(page)

    # ---- Masthead -------------------------------------------------------
    draw.rectangle([0, 0, W, 80], fill=NAVY)
    title = "THE WORLD IN ONE PICTURE"
    tf = SERIF_BOLD(40)
    tw = draw.textlength(title, font=tf)
    draw.text(((W - tw) / 2, 14), title, font=tf, fill=WHITE)
    date = "SATURDAY, 5 DECEMBER 2026"
    df = SANS_BOLD(19)
    dw = draw.textlength(date, font=df)
    draw.text(((W - dw) / 2, 58), date, font=df, fill=GOLD)
    draw.rectangle([0, 80, W, 83], fill=GOLD)

    # ---- Lead panel (left) ----------------------------------------------
    lx, lw = 12, 656
    ly, lh = 92, 386
    draw.rectangle([lx, ly, lx + lw, ly + lh], outline=GREY_LINE, width=1)
    lead_img = cover(
        os.path.join(
            assets,
            "media-generation-news1205-hormuz-f16-0-0c4c1e33-6445-46db-851f-597fac085560.webp",
        ),
        lw - 16,
        205,
    )
    page.paste(lead_img, (lx + 8, ly + 8))
    tx = lx + 8
    ty = ly + 221
    draw.text((tx, ty), "HORMUZ — LEAD STORY", font=SANS_BOLD(14), fill=RED)
    ty += 24
    headline = "F-16 DOWN IN THE STRAIT — PILOT RESCUED BY DRONE BOAT"
    ty = draw_wrapped(
        draw, tx, ty, headline, SERIF_BOLD(29), BLACK, lw - 16, 34
    )
    ty += 6
    standfirst = (
        "A U.S. F-16 went down near the Strait of Hormuz on Friday; "
        "the pilot ejected and was picked up by an unmanned drone boat, "
        "in good shape. The cause is still under investigation."
    )
    draw_wrapped(draw, tx, ty, standfirst, SERIF(15), BLACK, lw - 16, 20)

    # ---- Numbers sidebar (right) ----------------------------------------
    sx, sw = 680, 332
    sy, sh = 92, 386
    draw.rectangle([sx, sy, sx + sw, sy + sh], fill=NAVY)
    nx = sx + 18
    ny = sy + 12
    draw.text((nx, ny), "THE DAY IN NUMBERS", font=SANS_BOLD(19), fill=GOLD)
    ny += 30
    draw.line([(nx, ny), (sx + sw - 18, ny)], fill=GOLD, width=2)
    ny += 18
    numbers = [
        ("65", "years since the last US military execution"),
        ("13", "killed in the 2009 Fort Hood shooting"),
        ("6", "months: Bolton's prison sentence"),
        ("5", "dead in the Sarov blast"),
    ]
    for num, label in numbers:
        nf = SERIF_BOLD(34)
        draw.text((nx, ny), num, font=nf, fill=WHITE)
        label_x = nx + 58
        draw_wrapped(
            draw, label_x, ny + 6, label, SANS(12), WHITE, sw - 76, 15
        )
        ny += 72
    draw.text(
        (nx, sy + sh - 26),
        "All figures as reported on the day.",
        font=SANS(12),
        fill=GREY_NOTE,
    )

    # ---- Bottom row: three story panels ---------------------------------
    panels = [
        (
            "media-generation-news1205-fort-hood-0-6d866d78-fa05-40de-95f1-6c101e03b389.webp",
            "FIRST U.S. MILITARY EXECUTION IN 65 YEARS",
            "Nidal Hasan, who killed 13 at Fort Hood in 2009, was executed "
            "by firing squad — the first since 1961.",
        ),
        (
            "media-generation-news1205-iran-dialogue-0-b3a3e817-fad2-4dbc-a68e-5f99d0f8d6ad.webp",
            "TEHRAN: READY TO TALK TO WASHINGTON",
            "President Pezeshkian says Iran is ready for dialogue and a "
            "peaceful resolution with the U.S.",
        ),
        (
            "media-generation-news1205-sarov-blast-0-b8fe89fa-5306-4796-841f-d3175e448af4.webp",
            "BLAST AT RUSSIA'S NUCLEAR RESEARCH CENTRE",
            "Five dead after an explosion and fire at the Sarov "
            "nuclear-weapons research centre; no nuclear risk.",
        ),
    ]
    pw, ph = 322, 150
    py = 490
    gap = 17
    for i, (img_name, head, cap) in enumerate(panels):
        px = 12 + i * (pw + gap)
        draw.rectangle([px, py, px + pw, py + ph], outline=GREY_LINE, width=1)
        thumb = cover(os.path.join(assets, img_name), pw - 12, 72)
        page.paste(thumb, (px + 6, py + 5))
        hx = px + 6
        hy = py + 83
        hy = draw_wrapped(
            draw, hx, hy, head, SERIF_BOLD(16), BLACK, pw - 12, 18
        )
        draw_wrapped(draw, hx, hy + 2, cap, SERIF(11), GREY_DARK, pw - 12, 14)

    # ---- Ticker ----------------------------------------------------------
    draw.rectangle([0, 650, W, H], fill=NAVY)
    ticker = (
        "ALSO TODAY: Bolton jailed for 6 months · India raises repo rate "
        "to 6% · Kim ends China visit · Gaza camps flooded · Papua toll 62"
    )
    size = 15
    tf2 = SANS_BOLD(size)
    while draw.textlength(ticker, font=tf2) > W - 24 and size > 11:
        size -= 1
        tf2 = SANS_BOLD(size)
    draw.text((12, 661), ticker, font=tf2, fill=WHITE)

    page.save(out, "PNG")
    print(f"wrote {out} ({W}x{H})")


if __name__ == "__main__":
    main()
