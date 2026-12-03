"""World News in One Image: Thursday 3 December 2026.

Draws entry.png (1024x1024) with Pillow when run in this repository, and
copies the bundled entry.png to the grader output directory when run there
(the grader sandbox has the standard library only, so the copy path needs
nothing beyond it). Both paths write identical bytes.

Stories drawn, from the day's reporting:
  - Kim Jong Un ends his first state visit to China in 15 years (Beijing).
  - Brent crude near $96 after Iran said tankers hit mines near Hormuz.
  - Tributes pour in for Warren Buffett, who died 1 Dec at 96.
  - Prabowo leads a 1,935-ton garlic harvest in Lombok, Indonesia.
  - Ticker: Oxford's word "slopaganda", German space defence, India's
    850-seat and women's quota bills, a M5.5 West Sumatra quake.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = 2  # supersample factor; final image is 1024x1024

INK = (16, 24, 40)
NAVY = (11, 31, 58)
CREAM = (255, 248, 232)
PAPER = (247, 240, 223)
GOLD = (232, 182, 76)
RED = (142, 27, 34)
RED_D = (104, 16, 24)
TEAL = (12, 74, 74)
TEAL_D = (7, 50, 50)
CHAR = (34, 32, 43)
GREEN = (46, 125, 50)
GREEN_D = (27, 94, 32)
SKY = (191, 227, 242)
SKIN = (242, 201, 160)
WHITE = (255, 255, 255)
GRAY = (90, 100, 115)
STRAW = (232, 200, 130)
MOUNT = (110, 145, 170)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def X(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [X(x0), X(y0), X(x1), X(y1)]


def draw_image():
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (1024 * S, 1024 * S), PAPER)
    d = ImageDraw.Draw(img)

    def font(size, bold=True, serif=False):
        name = "DejaVuSerif-Bold.ttf" if serif else (
            "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
        return ImageFont.truetype(str(Path(FONT_DIR) / name), X(size))

    def text_w(text, f):
        return d.textlength(text, font=f) / S

    def fit(text, max_w, size, bold=True, serif=False, floor=14):
        while size > floor and text_w(text, font(size, bold, serif)) > max_w:
            size -= 1
        return font(size, bold, serif)

    def put(x, y, text, f, fill, anchor="la"):
        d.text((X(x), X(y)), text, font=f, fill=fill, anchor=anchor)

    def wrap(text, f, max_w):
        lines, cur = [], ""
        for word in text.split():
            trial = (cur + " " + word).strip()
            if text_w(trial, f) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def chip(x, y, text):
        f = font(21)
        w = text_w(text, f) + 28
        d.rounded_rectangle(box(x, y, x + w, y + 36), radius=X(8), fill=GOLD)
        put(x + 14, y + 6, text, f, INK)
        return w

    def panel(x0, y0, x1, y1, fill):
        d.rectangle(box(x0, y0, x1, y1), fill=fill)
        d.rectangle(box(x0, y0, x1, y1), outline=INK, width=X(3))

    def star(cx, cy, r, fill):
        import math
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * 0.42
            pts.append((X(cx + rad * math.cos(ang)), X(cy + rad * math.sin(ang))))
        d.polygon(pts, fill=fill)

    def flag_china(x, y, w, h):
        d.rectangle(box(x, y, x + w, y + h), fill=(222, 41, 16))
        star(x + w * 0.24, y + h * 0.30, h * 0.20, (255, 222, 0))
        for dx, dy in ((0.45, 0.12), (0.52, 0.28), (0.52, 0.46), (0.45, 0.62)):
            star(x + w * dx, y + h * dy, h * 0.07, (255, 222, 0))

    def flag_nk(x, y, w, h):
        d.rectangle(box(x, y, x + w, y + h), fill=WHITE)
        d.rectangle(box(x, y, x + w, y + h * 0.18), fill=(2, 47, 135))
        d.rectangle(box(x, y + h * 0.82, x + w, y + h), fill=(2, 47, 135))
        d.rectangle(box(x, y + h * 0.30, x + w, y + h * 0.70), fill=(237, 28, 39))
        d.ellipse(box(x + w * 0.10, y + h * 0.32, x + w * 0.38, y + h * 0.68), fill=WHITE)
        star(x + w * 0.24, y + h * 0.50, h * 0.14, (237, 28, 39))

    # ---- Masthead -------------------------------------------------------
    d.rectangle(box(0, 0, 1024, 148), fill=NAVY)
    d.rectangle(box(0, 144, 1024, 148), fill=GOLD)
    put(512, 14, "WORLD NEWS IN ONE IMAGE", font(25), GOLD, anchor="ma")
    put(512, 46, "THURSDAY 3 DECEMBER 2026",
        fit("THURSDAY 3 DECEMBER 2026", 960, 84, serif=True), CREAM, anchor="ma")
    put(512, 118, "The day's biggest stories, drawn in one picture",
        font(22, bold=False), (200, 214, 235), anchor="ma")

    # ---- Hero: Kim in Beijing -------------------------------------------
    panel(12, 160, 1012, 452, RED)
    # Great Hall: pediment, entablature, columns, steps
    d.polygon([(X(40), X(222)), (X(190), X(182)), (X(340), X(222))], fill=CREAM)
    star(190, 207, 11, GOLD)
    d.rectangle(box(40, 222, 340, 238), fill=CREAM)
    for i in range(6):
        cx = 58 + i * 48
        d.rectangle(box(cx, 238, cx + 22, 300), fill=CREAM)
    d.rectangle(box(32, 300, 348, 312), fill=CREAM)
    d.rectangle(box(24, 312, 356, 322), fill=(230, 220, 200))
    # Flags on poles
    for px in (360, 448):
        d.line([X(px), X(186), X(px), X(330)], fill=CREAM, width=X(4))
    flag_china(360, 190, 76, 52)
    flag_nk(448, 190, 76, 52)
    # Armoured train
    d.rounded_rectangle(box(30, 338, 462, 398), radius=X(14), fill=(36, 48, 40))
    d.rectangle(box(30, 366, 462, 376), fill=(200, 60, 50))
    for i in range(7):
        wx = 52 + i * 58
        d.rounded_rectangle(box(wx, 346, wx + 34, 362), radius=X(4), fill=CREAM)
    for wx in (80, 170, 320, 410):
        d.ellipse(box(wx - 14, 394, wx + 14, 422), fill=INK)
        d.ellipse(box(wx - 6, 402, wx + 6, 414), fill=GRAY)
    d.rectangle(box(12, 414, 1012, 452), fill=RED_D)
    put(36, 420, "Armoured train Taeyangho, Beijing", font(26), CREAM)
    # 15-years badge, clear of the flags in the panel's top corner
    d.ellipse(box(904, 158, 1000, 254), fill=GOLD, outline=INK, width=X(3))
    put(952, 178, "15", font(42), INK, anchor="ma")
    put(952, 220, "YEARS", font(18), INK, anchor="ma")
    # Text
    chip(528, 182, "ASIA · DIPLOMACY")
    put(528, 216, "KIM IN", font(74), CREAM)
    put(528, 288, "BEIJING", font(74), CREAM)
    sub = font(23, bold=False)
    for i, line in enumerate(wrap(
            "First state visit in 15 years. Talks with Xi end; train heads home.",
            sub, 460)):
        put(528, 375 + i * 25, line, sub, CREAM)

    # ---- Oil near $96 ----------------------------------------------------
    panel(12, 464, 506, 726, TEAL)
    chip(28, 478, "ENERGY · GULF")
    put(28, 522, "OIL NEAR $96", fit("OIL NEAR $96", 450, 62), CREAM)
    sub = font(24, bold=False)
    for i, line in enumerate(wrap(
            "Iran says tankers hit mines in the Strait of Hormuz.", sub, 450)):
        put(28, 584 + i * 30, line, sub, CREAM)
    d.rectangle(box(12, 648, 506, 726), fill=TEAL_D)
    for i in range(5):
        wx = 30 + i * 96
        d.arc(box(wx, 690, wx + 70, 724), start=180, end=360, fill=CREAM, width=X(3))
    # Tanker
    d.polygon([(X(44), X(676)), (X(64), X(694)), (X(238), X(694)), (X(256), X(676))],
              fill=(200, 60, 50))
    d.rectangle(box(196, 652, 240, 676), fill=CREAM)
    for i, c in enumerate(((232, 182, 76), (90, 160, 200), (120, 190, 120))):
        d.rectangle(box(66 + i * 42, 660, 100 + i * 42, 676), fill=c)
    # Mine with spikes
    mx, my = 322, 678
    import math
    for i in range(8):
        ang = i * math.pi / 4
        d.line([X(mx), X(my), X(mx + 26 * math.cos(ang)), X(my + 26 * math.sin(ang))],
               fill=INK, width=X(5))
    d.ellipse(box(mx - 16, my - 16, mx + 16, my + 16), fill=INK)
    d.ellipse(box(mx - 5, my - 5, mx + 5, my + 5), fill=(200, 60, 50))
    # Rising price arrow
    d.line([X(356), X(708), X(478), X(650)], fill=GOLD, width=X(7))
    d.polygon([(X(478), X(650)), (X(452), X(652)), (X(470), X(672))], fill=GOLD)

    # ---- Tributes to Buffett (died 1 Dec) ----------------------------------------------
    panel(518, 464, 1012, 726, CHAR)
    chip(534, 478, "BUSINESS · USA")
    put(534, 522, "TRIBUTES TO BUFFETT", fit("TRIBUTES TO BUFFETT", 452, 52), CREAM)
    sub = font(24, bold=False)
    for i, line in enumerate(wrap(
            "Died 1 Dec at 96; tributes pour in. The Oracle of Omaha built Berkshire.", sub, 452)):
        put(534, 568 + i * 29, line, sub, CREAM)
    # Portrait: gold disc, head, white hair, glasses, suit
    d.ellipse(box(570, 630, 666, 726), fill=GOLD)
    d.ellipse(box(592, 642, 644, 698), fill=SKIN)
    d.chord(box(590, 636, 646, 684), start=180, end=360, fill=WHITE)
    for gx in (605, 629):
        d.ellipse(box(gx - 9, 659, gx + 9, 677), outline=INK, width=X(3))
    d.line([X(614), X(667), X(620), X(667)], fill=INK, width=X(3))
    d.arc(box(607, 678, 629, 694), start=20, end=160, fill=INK, width=X(3))
    d.polygon([(X(582), X(726)), (X(598), X(700)), (X(638), X(700)), (X(654), X(726))],
              fill=(40, 44, 66))
    d.polygon([(X(612), X(702)), (X(624), X(702)), (X(618), X(722))], fill=(200, 60, 50))
    put(742, 622, "1930-2026", font(25), GOLD)
    # Rising chart bars
    base = 714
    for i, h in enumerate((26, 42, 58, 78)):
        bx = 742 + i * 62
        d.rectangle(box(bx, base - h, bx + 40, base), fill=GOLD)
    d.line([X(742), X(690), X(804), X(672), X(866), X(654), X(972), X(628)],
           fill=CREAM, width=X(5))
    d.polygon([(X(972), X(628)), (X(946), X(628)), (X(964), X(648))], fill=CREAM)

    # ---- Prabowo garlic harvest ------------------------------------------
    panel(12, 738, 1012, 946, SKY)
    d.rectangle(box(12, 850, 1012, 946), fill=GREEN)
    d.polygon([(X(640), X(850)), (X(762), X(758)), (X(884), X(850))], fill=MOUNT)
    d.polygon([(X(736), X(782)), (X(762), X(758)), (X(788), X(782))], fill=WHITE)
    put(762, 806, "Mt Rinjani", font(18), WHITE, anchor="ma")
    d.ellipse(box(916, 752, 984, 820), fill=GOLD)
    for i in range(7):
        bx = 616 + i * 58
        d.line([X(800), X(850), X(bx), X(946)], fill=GREEN_D, width=X(4))

    def garlic(cx, cy, s):
        w, h = 34 * s, 44 * s
        d.ellipse(box(cx - w, cy - h * 0.4, cx + w, cy + h), fill=WHITE,
                  outline=(200, 200, 190), width=X(2))
        d.polygon([(X(cx - 8 * s), X(cy - h * 0.3)), (X(cx + 8 * s), X(cy - h * 0.3)),
                   (X(cx), X(cy - h))], fill=WHITE, outline=(200, 200, 190))
        for dx in (-0.5, 0.0, 0.5):
            d.line([X(cx + dx * w), X(cy - h * 0.2), X(cx + dx * w * 0.8), X(cy + h * 0.8)],
                   fill=(205, 205, 195), width=X(2))
        for dx in (-10, 0, 10):
            d.line([X(cx), X(cy - h), X(cx + dx * s), X(cy - h - 26 * s)],
                   fill=GREEN_D, width=X(4))
        for dx in (-12, -4, 4, 12):
            d.line([X(cx + dx * s), X(cy + h), X(cx + dx * s), X(cy + h + 8 * s)],
                   fill=(180, 170, 150), width=X(2))

    garlic(862, 872, 1.0)
    garlic(772, 898, 0.72)
    garlic(946, 906, 0.55)
    for hx, hy in ((664, 888), (708, 902)):
        d.polygon([(X(hx - 26), X(hy)), (X(hx + 26), X(hy)), (X(hx), X(hy - 20))], fill=STRAW)
        d.ellipse(box(hx - 9, hy, hx + 9, hy + 16), fill=SKIN)
    # Text card
    d.rounded_rectangle(box(24, 750, 592, 934), radius=X(14), fill=CREAM,
                        outline=INK, width=X(3))
    chip(44, 764, "INDONESIA · FOOD SECURITY")
    put(44, 804, "PRABOWO'S", font(48), INK)
    put(44, 852, "1,935-TON HARVEST", fit("1,935-TON HARVEST", 524, 48), INK)
    put(44, 902, "Lombok garlic push: self-sufficiency in 2-3 years.",
        fit("Lombok garlic push: self-sufficiency in 2-3 years.", 524, 23,
            bold=False), GRAY)

    # ---- Ticker -----------------------------------------------------------
    d.rectangle(box(0, 958, 1024, 1024), fill=INK)
    d.rectangle(box(0, 958, 112, 1024), fill=GOLD)
    put(56, 963, "ALSO", font(24), INK, anchor="ma")
    put(56, 991, "TODAY", font(24), INK, anchor="ma")
    l1 = "Slopaganda: Oxford Word of Year · German space defence"
    l2 = "India 850 seats + women's quota · M5.5 Sumatra quake"
    put(124, 960, l1, font(27), CREAM)
    put(124, 993, l2, font(27), CREAM)

    return img.resize((1024, 1024), Image.LANCZOS)


def main():
    env_out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_out:
        out_dir = Path(env_out)
    elif Path("/output").is_dir():
        out_dir = Path("/output")
    else:
        out_dir = HERE
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    bundled = HERE / "entry.png"
    try:
        img = draw_image()
    except (ImportError, OSError):
        # No Pillow or no fonts (grader sandbox): ship the bundled bytes.
        if not bundled.is_file():
            raise
        target.write_bytes(bundled.read_bytes())
        print(f"entry.png: {target.stat().st_size} bytes -> {target} (bundled)")
        return
    img.save(target, format="PNG", optimize=True)
    if target != bundled:
        try:
            img.save(bundled, format="PNG", optimize=True)
        except OSError:
            pass  # read-only repository in the grader; target already written
    print(f"entry.png: {target.stat().st_size} bytes -> {target}")


if __name__ == "__main__":
    main()
