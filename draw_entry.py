#!/usr/bin/env python3
"""Draw the entry image for make.fun bounty news-image-20261129.

A one-page newspaper front page summing up the world news of Sunday
29 November 2026, drawn with Pillow from the headlines reported that day.
Deterministic: same input, same bytes. No network.

Output: 1024x1024 PNG, well under the 1 MiB gate.
Run:  python3 draw_entry.py [out-path]
"""
import math
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (176, 32, 32)
NAVY = (27, 58, 92)
GOLD = (201, 162, 39)
GRAY = (96, 92, 84)
WHITE = (255, 253, 247)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, x1, y, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, x, y, text, color=RED, size=23):
    f = font(SANS_B, size)
    draw.text((x, y), text, font=f, fill=color)
    return y + size + 9


def headline(draw, x, y, text, size, max_w, color=INK):
    f = font(SERIF, size)
    leading = int(size * 1.06)
    for line in wrap(draw, text, f, max_w):
        draw.text((x, y), line, font=f, fill=color)
        y += leading
    return y


def ballot_box(draw, x, y, s):
    """A ballot box with a ballot sliding in and a big tick. s = box width."""
    bx, by = x, y + int(s * 0.42)
    bw, bh = s, int(s * 0.58)
    draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=8, fill=NAVY, outline=INK, width=3)
    draw.rectangle([bx + bw * 0.28, by + 8, bx + bw * 0.72, by + 16], fill=PAPER)
    draw.polygon([(bx + bw * 0.36, by - 6), (bx + bw * 0.66, by - 26),
                  (bx + bw * 0.78, by - 2), (bx + bw * 0.48, by + 14)],
                 fill=WHITE, outline=INK)
    draw.line([(bx + bw * 0.50, by - 8), (bx + bw * 0.56, by + 2), (bx + bw * 0.70, by - 16)],
              fill=RED, width=5)
    draw.line([(bx + bw * 0.28, by + bh * 0.55), (bx + bw * 0.44, by + bh * 0.78),
               (bx + bw * 0.74, by + bh * 0.28)], fill=WHITE, width=9)


def starburst(draw, cx, cy, r, color=RED):
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color, outline=INK)
    draw.ellipse([cx - r * 0.30, cy - r * 0.30, cx + r * 0.30, cy + r * 0.30], fill=GOLD, outline=INK)


def tennis_ball(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(190, 214, 48), outline=INK, width=3)
    draw.arc([cx - r, cy - r, cx + r, cy + r], start=300, end=60, fill=WHITE, width=5)
    draw.arc([cx - r, cy - r, cx + r, cy + r], start=120, end=240, fill=WHITE, width=5)


def chessboard(draw, x, y, s):
    cell = s // 4
    for r in range(4):
        for c in range(4):
            col = INK if (r + c) % 2 == 0 else WHITE
            draw.rectangle([x + c * cell, y + r * cell, x + (c + 1) * cell, y + (r + 1) * cell],
                           fill=col, outline=INK, width=1)
    draw.rectangle([x, y, x + s, y + s], outline=INK, width=3)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 40  # margin

    # ---- top red bar + masthead (0..214) ----
    d.rectangle([0, 0, W, 12], fill=RED)
    d.text((W // 2, 26), "THE WORLD TODAY", font=font(SERIF, 86), fill=INK, anchor="ma")
    d.text((W // 2, 118), "ONE DAY  ·  ONE PAGE  ·  EVERY STORY THAT MATTERED",
           font=font(SANS_B, 21), fill=GRAY, anchor="ma")
    rule(d, M, W - M, 152, INK, 3)
    d.text((W // 2, 164), "SUNDAY, 29 NOVEMBER 2026", font=font(SERIF, 34), fill=RED, anchor="ma")
    rule(d, M, W - M, 214, INK, 2)

    # ---- lead story: two nations vote (232..500) ----
    y = 232
    y = kicker(d, M, y, "ELECTION DAY  —  EUROPE & ASIA")
    y = headline(d, M, y + 2, "TWO NATIONS VOTE", 78, W - 2 * M)
    # deck (left) + ballot-box panel (right) share the row below the headline
    row_y = y + 10
    para(d, M, row_y,
         "Spaniards elect a new parliament in a general election "
         "watched across Europe; in Taiwan, voters decide a referendum "
         "as China steps up pressure.",
         font(SANS, 24), 600, 31)
    d.rectangle([680, row_y, W - M, row_y + 138], fill=WHITE, outline=INK, width=3)
    ballot_box(d, 782, row_y + 28, 100)

    rule(d, M, W - M, 516, INK, 2)

    # ---- middle row: Israel + California (534..770) ----
    y = 534
    y = kicker(d, M, y, "ISRAEL")
    y = headline(d, M, y + 2, "NETANYAHU OFFERS RIVAL THE TOP JOB", 36, 440)
    para(d, M, y + 6,
         "PM proposes a unity government; rival Gadi Eisenkot would "
         "serve first as PM.",
         font(SANS, 22), 440, 29)
    y = 534
    y = kicker(d, 540, y, "EARTHQUAKE")
    y = headline(d, 540, y + 2, "5.0 QUAKE RATTLES LOS ANGELES", 36, 444)
    para(d, 540, y + 6,
         "A magnitude 5.0 tremor strikes off the California coast; "
         "shaking is felt across Los Angeles.",
         font(SANS, 22), 444, 29)

    rule(d, M, W - M, 786, INK, 2)

    # ---- bottom row: three stories (804..970) ----
    cols = [
        (M, "AFGHANISTAN", "SCHOOL BLAST KILLS 10",
         "An explosion at a school in the east leaves at least 10 dead "
         "and more than 100 injured.", "burst"),
        (360, "SPORT", "ALCARAZ PUTS SPAIN IN DAVIS CUP FINAL",
         "Carlos Alcaraz powers Spain past Britain 2–0 to reach the final.",
         "tennis"),
        (680, "CHESS", "GUKESH, SINDAROV LEVEL AT 2–2",
         "A fourth straight draw in the world championship match.",
         "chess"),
    ]
    for x, kick, head, deck, icon in cols:
        w = 304
        y = 804
        if icon == "burst":
            starburst(d, x + w - 22, y + 14, 22)
        elif icon == "tennis":
            tennis_ball(d, x + w - 22, y + 14, 22)
        else:
            chessboard(d, x + w - 46, y, 44)
        y = kicker(d, x, y, kick, size=21)
        y = headline(d, x, y + 2, head, 27, w - 52)
        para(d, x, y + 6, deck, font(SANS, 18), w, 24)

    rule(d, M, W - M, 984, INK, 1)
    d.text((W // 2, 994),
           "ALSO: NEW ZEALAND ELECTION DEADLOCKED  ·  UK MIGRATION LOWEST SINCE 1997  ·  HOUTHIS CLAIM STRIKES ON RIYADH",
           font=font(SANS, 14), fill=GRAY, anchor="ma")

    img.save(out, "PNG", optimize=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
