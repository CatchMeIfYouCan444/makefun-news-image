#!/usr/bin/env python3
"""
Sum up the world's news in one image - make.fun bounty entry program.

Deterministic, offline program (Python 3, Pillow only) that draws a
newspaper-style front page summing up one day's world news and writes it
as a PNG of at most 1024x1024 px and at most 1 MiB, as the bounty requires.

Usage:
    python3 main.py                 # writes news_2026-12-04.png and news_2026-12-05.png
    python3 main.py 2026-12-05      # writes only that day's image
    python3 main.py 2026-12-05 /output/entry.png   # writes to a chosen path

Running it twice produces byte-identical output: no randomness, no clock,
no network - all content is fixed data in this file.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- fonts
FONT_DIR = Path("/usr/share/fonts/truetype")
SERIF_BOLD = FONT_DIR / "liberation/LiberationSerif-Bold.ttf"
SERIF = FONT_DIR / "liberation/LiberationSerif-Regular.ttf"
SANS = FONT_DIR / "liberation/LiberationSans-Regular.ttf"
SANS_BOLD = FONT_DIR / "liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(str(path), size)


# ---------------------------------------------------------------- colours
PAPER = (247, 243, 234)
INK = (24, 26, 32)
MUTED = (96, 98, 104)
RULE = (24, 26, 32)

W = H = 1024
MARGIN = 48


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap using real text metrics."""
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, fill, max_width, leading=1.18, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, fnt, max_width)
    if max_lines:
        lines = lines[:max_lines]
    step = int(fnt.size * leading)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += step
    return y


# ---------------------------------------------------------------- icons
def icon_atom(d, cx, cy, r, colour):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=colour, width=4)
    for ang in (0, 60, 120):
        import math
        a = math.radians(ang)
        x1 = cx + r * 1.5 * math.cos(a); y1 = cy + r * 0.62 * math.sin(a)
        x2 = cx - r * 1.5 * math.cos(a); y2 = cy - r * 0.62 * math.sin(a)
        d.line([x1, y1, cx, cy], fill=colour, width=3)
        d.line([x2, y2, cx, cy], fill=colour, width=3)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=colour)


def icon_burst(d, cx, cy, r, colour):
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=colour)


def icon_bubbles(d, cx, cy, r, colour):
    d.rounded_rectangle([cx - r, cy - r * 0.7, cx + r * 0.3, cy + r * 0.45],
                        radius=12, outline=colour, width=5)
    d.rounded_rectangle([cx - r * 0.25, cy - r * 0.25, cx + r, cy + r * 0.8],
                        radius=12, outline=colour, width=5)


def icon_shield(d, cx, cy, r, colour):
    d.polygon([(cx - r * 0.8, cy - r), (cx + r * 0.8, cy - r), (cx + r * 0.8, cy + r * 0.1),
               (cx, cy + r), (cx - r * 0.8, cy + r * 0.1)], outline=colour, width=5)
    d.line([cx - r * 0.4, cy, cx - r * 0.1, cy + r * 0.3], fill=colour, width=5)
    d.line([cx - r * 0.1, cy + r * 0.3, cx + r * 0.45, cy - r * 0.35], fill=colour, width=5)


def icon_flame(d, cx, cy, r, colour):
    d.polygon([(cx, cy - r), (cx + r * 0.62, cy + r * 0.25), (cx + r * 0.42, cy + r * 0.85),
               (cx - r * 0.42, cy + r * 0.85), (cx - r * 0.62, cy + r * 0.25)],
              fill=colour)
    d.ellipse([cx - r * 0.22, cy + r * 0.25, cx + r * 0.22, cy + r * 0.85],
              fill=(255, 214, 120))


def icon_rocket(d, cx, cy, r, colour):
    d.polygon([(cx, cy - r), (cx + r * 0.42, cy + r * 0.3), (cx - r * 0.42, cy + r * 0.3)],
              fill=colour)
    d.rectangle([cx - r * 0.42, cy + r * 0.3, cx + r * 0.42, cy + r * 0.55], fill=colour)
    d.polygon([(cx - r * 0.18, cy + r * 0.55), (cx + r * 0.18, cy + r * 0.55),
               (cx, cy + r)], fill=(255, 150, 60))


def icon_drone(d, cx, cy, r, colour):
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x, y = cx + dx * r * 0.62, cy + dy * r * 0.62
        d.ellipse([x - r * 0.34, y - r * 0.16, x + r * 0.34, y + r * 0.16],
                  outline=colour, width=4)
        d.line([cx, cy, x, y], fill=colour, width=4)
    d.rounded_rectangle([cx - r * 0.3, cy - r * 0.22, cx + r * 0.3, cy + r * 0.22],
                        radius=8, fill=colour)


def icon_route(d, cx, cy, r, colour):
    import math
    for t in range(0, 21):
        a = math.pi * (0.15 + 0.7 * t / 20)
        x = cx - r + 2 * r * t / 20
        y = cy + r * 0.55 - math.sin(a) * r * 0.95
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=colour)
    d.ellipse([cx - r - 9, cy + r * 0.45, cx - r + 9, cy + r * 0.65], fill=colour)
    d.polygon([(cx + r + 14, cy + r * 0.55), (cx + r - 8, cy + r * 0.32),
               (cx + r - 8, cy + r * 0.78)], fill=colour)


def icon_scales(d, cx, cy, r, colour):
    d.line([cx, cy - r, cx, cy + r * 0.8], fill=colour, width=5)
    d.line([cx - r * 0.85, cy - r * 0.72, cx + r * 0.85, cy - r * 0.72], fill=colour, width=5)
    for s in (-1, 1):
        x = cx + s * r * 0.85
        d.line([x, cy - r * 0.72, x - r * 0.3, cy - r * 0.05], fill=colour, width=4)
        d.line([x, cy - r * 0.72, x + r * 0.3, cy - r * 0.05], fill=colour, width=4)
        d.arc([x - r * 0.34, cy - r * 0.22, x + r * 0.34, cy + r * 0.3], 0, 180,
              fill=colour, width=5)
    d.line([cx - r * 0.45, cy + r * 0.9, cx + r * 0.45, cy + r * 0.9], fill=colour, width=5)


ICONS = {
    "atom": icon_atom, "burst": icon_burst, "bubbles": icon_bubbles,
    "shield": icon_shield, "flame": icon_flame, "rocket": icon_rocket,
    "drone": icon_drone, "route": icon_route, "scales": icon_scales,
}


# ---------------------------------------------------------------- scenes
def scene_sarov(d, box):
    """Lead illustration, 4 Dec: explosion over a nuclear research centre."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(38, 32, 54))
    # factory silhouette
    base = y1 - 90
    d.rectangle([x0 + 30, base - 90, x0 + 150, base], fill=(16, 14, 26))
    d.rectangle([x0 + 165, base - 150, x0 + 205, base], fill=(16, 14, 26))
    d.polygon([(x0 + 205, base - 150), (x0 + 300, base - 60), (x0 + 300, base),
               (x0 + 205, base)], fill=(16, 14, 26))  # cooling-tower slope
    d.rectangle([x0, base, x1, y1], fill=(16, 14, 26))
    # explosion burst + atom
    icon_burst(d, x0 + 250, y0 + 105, 78, (255, 122, 48))
    icon_burst(d, x0 + 250, y0 + 105, 46, (255, 196, 64))
    icon_atom(d, x0 + 250, y0 + 105, 17, (38, 32, 54))
    # smoke dots
    for (sx, sy, sr) in [(90, 70, 20), (130, 48, 26), (180, 60, 18)]:
        d.ellipse([x0 + sx - sr, y0 + sy - sr, x0 + sx + sr, y0 + sy + sr],
                  fill=(92, 88, 110))


def scene_hormuz(d, box):
    """Lead illustration, 5 Dec: jet down at sea, pilot rescued by boat."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(64, 132, 178))
    d.rectangle([x0, y0, x1, y0 + 70], fill=(88, 156, 200))
    # sun
    d.ellipse([x1 - 120, y0 + 26, x1 - 44, y0 + 102], fill=(255, 205, 84))
    # jet silhouette, nose down
    jx, jy = x0 + 105, y0 + 78
    d.polygon([(jx, jy + 74), (jx + 30, jy + 6), (jx + 48, jy), (jx + 44, jy + 30),
               (jx + 96, jy + 62), (jx + 100, jy + 78), (jx + 52, jy + 74),
               (jx + 38, jy + 104), (jx + 26, jy + 104), (jx + 26, jy + 76)],
              fill=(22, 30, 44))
    # dashed descent path
    for t in range(9):
        px = jx + 66 + t * 22
        py = jy + 92 + t * 13
        d.ellipse([px, py, px + 9, py + 9], fill=(255, 255, 255))
    # parachute + pilot
    px, py = x0 + 330, y0 + 128
    d.pieslice([px - 52, py - 34, px + 52, py + 40], 180, 360, fill=(255, 122, 48))
    d.line([px - 48, py + 2, px, py + 58], fill=(255, 255, 255), width=3)
    d.line([px + 48, py + 2, px, py + 58], fill=(255, 255, 255), width=3)
    d.ellipse([px - 9, py + 52, px + 9, py + 70], fill=(22, 30, 44))
    # sea + rescue boat
    sea = y1 - 92
    d.rectangle([x0, sea, x1, y1], fill=(18, 62, 102))
    import math
    for row in range(3):
        for i in range(7):
            wx = x0 + 18 + i * 52 + (row % 2) * 24
            if wx + 34 > x1 - 4:
                continue
            wy = sea + 16 + row * 26
            d.arc([wx, wy, wx + 34, wy + 16], 180, 360, fill=(140, 200, 235), width=3)
    bx, by = x0 + 228, sea + 34
    d.polygon([(bx, by), (bx + 128, by), (bx + 106, by + 28), (bx + 20, by + 28)],
              fill=(238, 240, 244))
    d.rectangle([bx + 44, by - 22, bx + 88, by], fill=(238, 240, 244))
    d.rectangle([bx + 54, by - 34, bx + 64, by - 22], fill=(255, 122, 48))


SCENES = {"sarov": scene_sarov, "hormuz": scene_hormuz}


# ---------------------------------------------------------------- data
DAYS = {
    "2026-12-04": {
        "date_line": "FRIDAY  ·  4 DECEMBER 2026",
        "accent": (166, 38, 38),
        "scene": "sarov",
        "lead_tag": "RUSSIA",
        "lead_headline": "Blast at Russia's nuclear arms centre kills five",
        "lead_sub": ("Explosion at the Sarov federal nuclear centre, Russia's main "
                     "nuclear weapons research site. Officials say radiation levels "
                     "are normal and there is no threat to the public."),
        "cards": [
            ("EUROPE", "bubbles", (38, 84, 150),
             "UK & France brand Kremlin 'transcript' a fake",
             "London and Paris denounce a purported Burnham-Macron call read out by the Kremlin."),
            ("MIDDLE EAST", "shield", (30, 120, 90),
             "Gaza stabilisation force could enter within a month",
             "An international force may deploy in 30-60 days, starting in Rafah, its chief tells AP."),
            ("INDONESIA", "flame", (196, 106, 20),
             "Papua unrest death toll rises to 62",
             "Days of riots leave 69 injured and more than 11,000 people displaced, police say."),
            ("MIDDLE EAST", "rocket", (120, 60, 140),
             "Houthi strike kills Syria's navy commander",
             "The strike on a Saudi base also kills three other Syrian officers, officials tell AP."),
        ],
        "ticker": ("ALSO TODAY:  US economy sheds 6,000 jobs in November  •  Canada "
                   "unveils a new emissions plan on clean-energy incentives  •  "
                   "Europe vows a tougher clampdown on Russia's shadow fleet"),
        "sources": "Sources: Just Security Early Edition (4 Dec) · AP via WSB world wire · Open Chronicle Global News Brief · Journal of Occurrences World Brief",
    },
    "2026-12-05": {
        "date_line": "SATURDAY  ·  5 DECEMBER 2026",
        "accent": (18, 84, 140),
        "scene": "hormuz",
        "lead_tag": "STRAIT OF HORMUZ",
        "lead_headline": "US F-16 goes down near Hormuz - pilot rescued",
        "lead_sub": ("A US fighter jet went down near the Strait of Hormuz on "
                     "Friday. A US drone boat recovered the pilot, who is safe, "
                     "as tensions around the strait stay high."),
        "cards": [
            ("UKRAINE WAR", "drone", (38, 84, 150),
             "Drone strikes cross the border as Kyiv deepens EU defence ties",
             "Civilian lives are lost as Ukraine expands European partnerships to boost drone production."),
            ("DIPLOMACY", "route", (30, 120, 90),
             "US envoys head to Moscow & Dublin after Abu Dhabi talks",
             "Trilateral talks wrap up; mediators move on to meet Putin and Zelensky in person."),
            ("WASHINGTON", "scales", (166, 38, 38),
             "Bolton sentenced to six months in prison",
             "The former national security adviser is jailed for unlawfully retaining classified information."),
            ("INDONESIA", "flame", (196, 106, 20),
             "Papua riots toll climbs to 64",
             "Two days of riots linked to the independence movement displace thousands, police say."),
        ],
        "ticker": ("ALSO TODAY:  Trump rejects an Iran peace deal  •  Russian missiles "
                   "strike homes in Kyiv, killing at least two  •  Venezuela's "
                   "Gonzalez returns from exile  •  US measles cases highest since 1991"),
        "sources": "Sources: Globe TV World in 24 Hours (5 Dec) · Nexus Europa top news (5 Dec, 02:00 UTC) · NewKerala world wire · Inshorts world wire",
    },
}


# ---------------------------------------------------------------- render
def render(day):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    accent = day["accent"]

    # masthead
    f_kicker = font(SANS_BOLD, 21)
    kicker = "O N E   I M A G E  ·  T H E   D A Y ' S   W O R L D   N E W S"
    d.text(((W - d.textlength(kicker, font=f_kicker)) / 2, 34), kicker,
           font=f_kicker, fill=accent)
    f_title = font(SERIF_BOLD, 63)
    title = "The World in One Image"
    d.text(((W - d.textlength(title, font=f_title)) / 2, 62), title,
           font=f_title, fill=INK)
    f_date = font(SANS_BOLD, 24)
    dl = day["date_line"]
    d.text(((W - d.textlength(dl, font=f_date)) / 2, 138), dl, font=f_date, fill=MUTED)
    d.line([MARGIN, 176, W - MARGIN, 176], fill=RULE, width=5)
    d.line([MARGIN, 184, W - MARGIN, 184], fill=RULE, width=2)

    # lead panel
    lx0, ly0, lx1, ly1 = MARGIN, 202, W - MARGIN, 548
    d.rectangle([lx0, ly0, lx1, ly1], fill=(255, 255, 255), outline=RULE, width=2)
    scene_box = (lx1 - 400, ly0 + 18, lx1 - 18, ly1 - 18)
    SCENES[day["scene"]](d, scene_box)
    tx = lx0 + 26
    tw = (lx1 - 400) - tx - 22
    f_tag = font(SANS_BOLD, 22)
    d.rectangle([tx, ly0 + 24, tx + d.textlength(day["lead_tag"], font=f_tag) + 22,
                 ly0 + 58], fill=accent)
    d.text((tx + 11, ly0 + 29), day["lead_tag"], font=f_tag, fill=(255, 255, 255))
    y = draw_wrapped(d, (tx, ly0 + 76), day["lead_headline"], font(SERIF_BOLD, 43),
                     INK, tw, leading=1.12)
    draw_wrapped(d, (tx, y + 10), day["lead_sub"], font(SANS, 22), (52, 54, 60),
                 tw, leading=1.25)

    # cards 2x2
    gx, gy = MARGIN, 566
    cw, ch, gap = (W - 2 * MARGIN - 18) // 2, 158, 18
    f_ctag = font(SANS_BOLD, 17)
    f_chead = font(SERIF_BOLD, 24)
    f_cbody = font(SANS, 18)
    for i, (tag, icon, icol, head, body) in enumerate(day["cards"]):
        cx0 = gx + (i % 2) * (cw + gap)
        cy0 = gy + (i // 2) * (ch + gap)
        cx1, cy1 = cx0 + cw, cy0 + ch
        d.rectangle([cx0, cy0, cx1, cy1], fill=(255, 255, 255), outline=(196, 190, 175), width=2)
        d.rectangle([cx0, cy0, cx0 + 8, cy1], fill=icol)
        # icon badge
        bcx, bcy, br = cx0 + 58, cy0 + 54, 30
        d.ellipse([bcx - br, bcy - br, bcx + br, bcy + br], fill=icol)
        ICONS[icon](d, bcx, bcy, 17, (255, 255, 255))
        d.text((cx0 + 102, cy0 + 16), tag, font=f_ctag, fill=icol)
        y = draw_wrapped(d, (cx0 + 102, cy0 + 40), head, f_chead, INK,
                         cw - 118, leading=1.08, max_lines=2)
        draw_wrapped(d, (cx0 + 22, max(y + 4, cy0 + 94)), body, f_cbody,
                     (52, 54, 60), cw - 40, leading=1.18, max_lines=2)

    # ticker
    ty0, ty1 = 916, 982
    d.rectangle([MARGIN, ty0, W - MARGIN, ty1], fill=INK)
    draw_wrapped(d, (MARGIN + 18, ty0 + 12), day["ticker"], font(SANS_BOLD, 19),
                 (247, 243, 234), W - 2 * MARGIN - 36, leading=1.22, max_lines=2)

    # footer sources
    f_src = font(SANS, 14)
    s = day["sources"]
    d.text(((W - d.textlength(s, font=f_src)) / 2, 992), s, font=f_src, fill=MUTED)
    return img


def main(argv):
    out_dir = Path(__file__).resolve().parent
    dates = [argv[1]] if len(argv) > 1 else sorted(DAYS)
    for date in dates:
        if date not in DAYS:
            print(f"unknown date: {date} (have {sorted(DAYS)})")
            return 1
        img = render(DAYS[date])
        if len(argv) > 2 and len(dates) == 1:
            out = Path(argv[2])
        else:
            out = out_dir / f"news_{date}.png"
        img.save(out, format="PNG", optimize=True)
        print(f"wrote {out} ({out.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
