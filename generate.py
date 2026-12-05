#!/usr/bin/env python3
"""Build the one-image summary of world news for Saturday 5 December 2026.

Renders a fixed 1024x1024 PNG to output/entry.png. The layout and every
string are hard-coded, so repeated runs produce the same file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

# Canvas
W, H = 1024, 1024

# Palette
NAVY = (10, 26, 51)
NAVY_SOFT = (16, 38, 70)
GOLD = (232, 182, 76)
CARD = (247, 248, 250)
INK = (16, 32, 56)
BODY = (58, 68, 84)
MUTED = (128, 138, 152)
WHITE = (255, 255, 255)
FOOT_NOTE = (176, 186, 200)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_KICKER = load("DejaVuSans-Bold.ttf", 17)
F_DATE = load("DejaVuSans-Bold.ttf", 40)
F_TAG = load("DejaVuSans-Bold.ttf", 15)
F_HEAD = load("DejaVuSans-Bold.ttf", 26)
F_BODY = load("DejaVuSans.ttf", 19)
F_SRC = load("DejaVuSans.ttf", 14)
F_SPORT_TAG = load("DejaVuSans-Bold.ttf", 20)
F_SPORT = load("DejaVuSans.ttf", 20)
F_NOTE = load("DejaVuSans.ttf", 15)

# Six stories, in the order they appear on the page.
STORIES = [
    {
        "tag": "RUSSIA",
        "accent": (178, 34, 34),
        "headline": "Blast kills five at Sarov nuclear centre",
        "body": (
            "A powder charge blew up at Russia's main nuclear-weapons "
            "research site on Thursday evening. Officials say it hit a "
            "munitions workshop and radiation stayed normal."
        ),
        "source": "Source: AP",
    },
    {
        "tag": "UKRAINE",
        "accent": (37, 99, 235),
        "headline": "Russian strikes kill 25 across Ukraine",
        "body": (
            "Ten died in Kyiv as drones hit the historic centre, shattering "
            "windows at the German embassy and the National Opera House, "
            "where an 80-year-old musician was killed."
        ),
        "source": "Source: BBC",
    },
    {
        "tag": "ASIA",
        "accent": (13, 148, 136),
        "headline": "Kim ends first state visit to China",
        "body": (
            "Kim Jong Un returned home on Friday after his first state visit "
            "to China, 1\u20133 December. Talks with Xi Jinping in Beijing "
            "ended with pledges to lift ties to a new height."
        ),
        "source": "Source: AP",
    },
    {
        "tag": "INDONESIA",
        "accent": (234, 88, 12),
        "headline": "Papua riots leave at least 62 dead",
        "body": (
            "Two days of unrest over self-rule killed 62 and injured 69, "
            "police said on Friday. Over 11,000 people fled, most from "
            "Wamena, as troops moved in to restore order."
        ),
        "source": "Source: Al Jazeera",
    },
    {
        "tag": "GAZA",
        "accent": (124, 58, 237),
        "headline": "Storm floods Gaza camps; boy, 5, drowns",
        "body": (
            "Heavy rain swamped displacement camps, flooding or damaging "
            "over 20,000 tents. Five-year-old Samir Al-Najjar drowned in a "
            "rainwater pond near Khan Younis."
        ),
        "source": "Source: Al Jazeera",
    },
    {
        "tag": "CLIMATE",
        "accent": (22, 163, 74),
        "headline": "Strongest El Ni\u00f1o on record to last into 2027",
        "body": (
            "The WMO says the strongest El Ni\u00f1o since 1950 will almost "
            "certainly last through March 2027. Pacific waters run 3.7\u00b0C "
            "above normal, and 2027 will be warmer still."
        ),
        "source": "Source: The Hindu",
    },
]

SPORT_LINE = (
    "Baroda v Andhra in the SMAT final; "
    "Suryakumar Yadav passes 10,000 T20 runs."
)

HEADER_H = 122
FOOTER_TOP = 928

# Vertical rhythm inside a card. These numbers leave the last body line
# clear of the source line pinned at the bottom of the card.
HEAD_LEADING = 30
BODY_LEADING = 23


def wrap(draw, text, fnt, width):
    """Split text into lines no wider than width, measured with fnt."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def check_fits(draw, inner):
    """Fail loudly instead of silently clipping any card's text."""
    for story in STORIES:
        head = wrap(draw, story["headline"], F_HEAD, inner)
        body = wrap(draw, story["body"], F_BODY, inner)
        assert len(head) <= 2, "headline too long: %r" % story["headline"]
        assert len(body) <= 4, "body too long: %r" % story["body"]
        # Last body line must end above the source line.
        body_top = 58 + len(head) * HEAD_LEADING + 8
        body_bottom = body_top + (len(body) - 1) * BODY_LEADING + 19
        assert body_bottom < 250 - 30, "body collides with source line"


def draw_globe(draw, cx, cy, r):
    """Small gold globe: ring, squashed ellipse and cross lines."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=3)
    draw.ellipse(
        [cx - r, cy - int(r * 0.42), cx + r, cy + int(r * 0.42)],
        outline=GOLD,
        width=2,
    )
    draw.line([cx - r, cy, cx + r, cy], fill=GOLD, width=2)
    draw.line([cx, cy - r, cx, cy + r], fill=GOLD, width=2)


def draw_header(draw):
    draw.rectangle([0, 0, W, HEADER_H], fill=NAVY_SOFT)
    draw.text((32, 22), "THE WORLD IN ONE IMAGE", font=F_KICKER, fill=GOLD)
    draw.text((32, 48), "Saturday, 5 December 2026", font=F_DATE, fill=WHITE)
    draw_globe(draw, 924, 61, 36)
    draw.rectangle([0, HEADER_H, W, HEADER_H + 4], fill=GOLD)


def draw_card(draw, x, y, w, h, story):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD)
    # Accent bar down the left edge, inset so it clears the rounded corners.
    draw.rectangle([x, y + 14, x + 10, y + h - 14], fill=story["accent"])
    pad = 28
    inner = w - pad - 16  # text width once the accent bar is cleared

    # Tag pill.
    tag = story["tag"]
    tag_w = draw.textlength(tag, font=F_TAG)
    pill_w = int(tag_w) + 24
    pill_x = x + pad
    pill_y = y + 18
    draw.rounded_rectangle(
        [pill_x, pill_y, pill_x + pill_w, pill_y + 28],
        radius=14,
        fill=story["accent"],
    )
    draw.text((pill_x + 12, pill_y + 5), tag, font=F_TAG, fill=WHITE)

    # Headline, at most two lines.
    head_lines = wrap(draw, story["headline"], F_HEAD, inner)[:2]
    hy = y + 58
    for line in head_lines:
        draw.text((x + pad, hy), line, font=F_HEAD, fill=INK)
        hy += HEAD_LEADING

    # Body, at most four lines.
    body_lines = wrap(draw, story["body"], F_BODY, inner)[:4]
    by = hy + 8
    for line in body_lines:
        draw.text((x + pad, by), line, font=F_BODY, fill=BODY)
        by += BODY_LEADING

    # Source line pinned near the bottom of the card.
    draw.text((x + pad, y + h - 26), story["source"], font=F_SRC, fill=MUTED)


def draw_footer(draw):
    draw.rectangle([0, FOOTER_TOP, W, H], fill=NAVY_SOFT)
    draw.rectangle([0, FOOTER_TOP, W, FOOTER_TOP + 4], fill=GOLD)
    label = "SPORT"
    draw.text((32, 946), label, font=F_SPORT_TAG, fill=GOLD)
    label_w = draw.textlength(label, font=F_SPORT_TAG)
    draw.text(
        (32 + int(label_w) + 16, 946), SPORT_LINE, font=F_SPORT, fill=WHITE
    )
    draw.text(
        (32, 978),
        "Sources: AP \u00b7 BBC \u00b7 Al Jazeera \u00b7 The Hindu \u00b7 ANI "
        "\u2014 see README for links.",
        font=F_NOTE,
        fill=FOOT_NOTE,
    )


def main():
    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img)

    check_fits(draw, 476 - 28 - 16)
    draw_header(draw)

    card_w, card_h = 476, 250
    gap_x, gap_y = 16, 12
    grid_top = 140
    for i, story in enumerate(STORIES):
        col = i % 2
        row = i // 2
        x = 28 + col * (card_w + gap_x)
        y = grid_top + row * (card_h + gap_y)
        draw_card(draw, x, y, card_w, card_h, story)

    draw_footer(draw)

    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG")
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
