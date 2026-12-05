import math
import os
import random
from PIL import Image, ImageDraw

from species import SPECIES, STAGES, plant_name

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
S = 600

MINT = (221, 241, 232)
LAV = (232, 226, 246)
BUTTER = (251, 238, 201)
ROSE = (250, 228, 230)
WHITE = (255, 255, 255)

BORDER = {
    "mint": (70, 150, 120),
    "lavender": (150, 134, 200),
    "butter": (176, 128, 24),
    "rose": (200, 105, 118),
}
FILL = {"mint": MINT, "lavender": LAV, "butter": BUTTER, "rose": ROSE}
INPUT_BORDER = (130, 142, 165)
CHEVRON = (122, 110, 160)


def gradient(top, bottom):
    img = Image.new("RGB", (S, S))
    d = ImageDraw.Draw(img)
    for y in range(S):
        t = y / S
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (S, y)], fill=c)
    return img


def rounded(img, radius):
    img = img.convert("RGBA")
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], radius, fill=255)
    img.putalpha(mask)
    return img


def save(img, name):
    rounded(img, 56).save(os.path.join(OUT, name))


def shape(name, w, h, radius, fill, border=None, bw=0, chevron=False):
    k = 3
    img = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w * k - 1, h * k - 1], radius * k, fill=fill, outline=border, width=bw * k if border else 0)
    if chevron:
        cx, cy = (w - 70) * k, (h // 2) * k
        d.line([(cx - 14 * k, cy - 28 * k), (cx + 14 * k, cy), (cx - 14 * k, cy + 28 * k)], fill=CHEVRON, width=9 * k, joint="curve")
    img.resize((w, h), Image.LANCZOS).save(os.path.join(OUT, name))


OBSOLETE = ("card_lavender.png", "card_input.png", "card_white.png", "card_rose.png", "plant0.png", "plant1.png", "plant2.png", "plant3.png",
            "card_butter.png", "pill_wide_lavender.png", "input_box_126.png", "input_box_116.png",
            "list_card_176.png", "list_card_200.png")


def cards():
    for old in OBSOLETE:
        path = os.path.join(OUT, old)
        if os.path.exists(path):
            os.remove(path)
    for tag in ("lavender", "butter"):
        shape("pill_%s.png" % tag, 780, 240, 96, FILL[tag], BORDER[tag], 10)
    for tag in ("mint", "lavender", "butter", "rose"):
        shape("btn_%s.png" % tag, 800, 200, 56, FILL[tag], BORDER[tag], 6, chevron=True)
    shape("btn_back.png", 264, 144, 72, LAV, BORDER["lavender"], 6)
    shape("card_mint.png", 800, 240, 48, MINT)
    shape("input_plain.png", 984, 528, 72, WHITE, INPUT_BORDER, 6)
    shape("list_card_160.png", 984, 480, 36, WHITE, INPUT_BORDER, 6)


def sunrise():
    img = gradient((255, 214, 170), (255, 245, 225))
    d = ImageDraw.Draw(img)
    d.ellipse([200, 260, 400, 460], fill=(255, 183, 92))
    for r in range(240, 420, 40):
        d.ellipse([300 - r, 360 - r, 300 + r, 360 + r], outline=(255, 205, 140), width=3)
    d.polygon([(0, 600), (0, 430), (150, 380), (300, 440), (450, 370), (600, 430), (600, 600)], fill=(122, 156, 120))
    d.polygon([(0, 600), (0, 500), (200, 460), (400, 510), (600, 470), (600, 600)], fill=(86, 125, 98))
    save(img, "gallery1.png")


def cracked_bowl():
    img = gradient((232, 226, 248), (250, 245, 238))
    d = ImageDraw.Draw(img)
    d.pieslice([120, 200, 480, 520], 0, 180, fill=(96, 112, 150))
    d.ellipse([120, 335, 480, 385], fill=(120, 136, 176))
    d.ellipse([140, 342, 460, 380], fill=(70, 84, 120))
    d.rectangle([250, 520, 350, 540], fill=(80, 94, 132))
    gold = (222, 170, 60)
    for pts in ([(250, 372), (270, 410), (245, 450), (275, 500)], [(350, 372), (332, 415), (368, 460), (345, 505)], [(270, 410), (332, 415)]):
        d.line(pts, fill=gold, width=7)
    save(img, "gallery2.png")


def flower_in_crack():
    img = gradient((205, 232, 236), (240, 248, 240))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 470, 600, 600], fill=(150, 140, 130))
    d.line([(300, 470), (290, 520), (310, 560), (296, 600)], fill=(60, 50, 45), width=6)
    d.line([(300, 470), (300, 330)], fill=(70, 140, 80), width=8)
    d.ellipse([240, 380, 300, 410], fill=(90, 165, 95))
    d.ellipse([300, 350, 365, 380], fill=(90, 165, 95))
    for a in range(0, 360, 60):
        x = 300 + 42 * math.cos(math.radians(a))
        y = 300 + 42 * math.sin(math.radians(a))
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=(247, 168, 190))
    d.ellipse([280, 280, 320, 320], fill=(255, 210, 90))
    save(img, "gallery3.png")


def lantern():
    img = gradient((46, 54, 96), (92, 82, 128))
    d = ImageDraw.Draw(img)
    random.seed(7)
    for _ in range(60):
        x, y = random.randint(0, 600), random.randint(0, 330)
        d.ellipse([x, y, x + 3, y + 3], fill=(255, 245, 210))
    for r in range(150, 40, -20):
        shade = 255 - (r - 40) // 2
        d.ellipse([300 - r, 320 - r, 300 + r, 320 + r], fill=(255, shade, 150 + (150 - r) // 2))
    d.rectangle([255, 270, 345, 380], fill=(255, 196, 90), outline=(120, 80, 40), width=5)
    d.rectangle([245, 255, 355, 275], fill=(120, 80, 40))
    d.rectangle([245, 378, 355, 398], fill=(120, 80, 40))
    d.line([(300, 255), (300, 180)], fill=(120, 80, 40), width=4)
    save(img, "gallery4.png")


def hands():
    img = gradient((250, 226, 226), (255, 244, 236))
    d = ImageDraw.Draw(img)
    d.ellipse([205, 190, 305, 290], fill=(236, 92, 112))
    d.ellipse([295, 190, 395, 290], fill=(236, 92, 112))
    d.polygon([(212, 255), (388, 255), (300, 370)], fill=(236, 92, 112))
    d.pieslice([130, 300, 330, 480], 0, 180, fill=(226, 170, 134))
    d.pieslice([270, 300, 470, 480], 0, 180, fill=(208, 150, 116))
    d.arc([130, 300, 330, 480], 0, 180, fill=(170, 112, 84), width=4)
    d.arc([270, 300, 470, 480], 0, 180, fill=(170, 112, 84), width=4)
    save(img, "gallery5.png")


def plant(stage):
    img = gradient((221, 241, 232), (221, 241, 232))
    d = ImageDraw.Draw(img)
    d.polygon([(230, 440), (370, 440), (350, 540), (250, 540)], fill=(196, 110, 80))
    d.rectangle([220, 425, 380, 450], fill=(214, 128, 94))
    green = (74, 160, 92)
    if stage == 0:
        d.ellipse([285, 405, 315, 430], fill=(110, 84, 60))
    if stage >= 1:
        d.line([(300, 430), (300, 360)], fill=green, width=7)
        d.ellipse([300, 345, 345, 372], fill=green)
        d.ellipse([255, 350, 300, 377], fill=green)
    if stage >= 2:
        d.line([(300, 360), (300, 270)], fill=green, width=9)
        d.ellipse([300, 290, 375, 325], fill=green)
        d.ellipse([225, 290, 300, 325], fill=green)
        d.ellipse([300, 250, 360, 280], fill=(94, 178, 108))
    if stage >= 3:
        d.line([(300, 270), (300, 190)], fill=green, width=10)
        for a in range(0, 360, 60):
            x = 300 + 38 * math.cos(math.radians(a))
            y = 165 + 38 * math.sin(math.radians(a))
            d.ellipse([x - 24, y - 24, x + 24, y + 24], fill=(250, 170, 196))
        d.ellipse([282, 147, 318, 183], fill=(255, 212, 92))
    save(img, "plant%d.png" % stage)


K = 3
BG = (221, 241, 232)
GREEN = (74, 160, 92)
DARK = (56, 138, 80)
LIGHT = (96, 176, 84)
SOIL = (110, 84, 60)


def pts(seq):
    return [(x * K, y * K) for x, y in seq]


def poly(d, seq, fill):
    d.polygon(pts(seq), fill=fill)


def ell(d, box, fill):
    d.ellipse([v * K for v in box], fill=fill)


def circ(d, cx, cy, r, fill):
    ell(d, [cx - r, cy - r, cx + r, cy + r], fill)


def stroke(d, seq, fill, w):
    d.line(pts(seq), fill=fill, width=int(w * K), joint="curve")
    for x, y in (seq[0], seq[-1]):
        circ(d, x, y, w / 2, fill)


def arc(d, cx, cy, r, a0, a1, fill, w):
    d.arc([(cx - r) * K, (cy - r) * K, (cx + r) * K, (cy + r) * K], a0, a1, fill=fill, width=int(w * K))


def cubic(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def lens(d, base, tip, width, fill):
    bx, by = base
    tx, ty = tip
    dx, dy = tx - bx, ty - by
    length = math.hypot(dx, dy)
    nx, ny = -dy / length, dx / length
    up, dn = [], []
    for i in range(21):
        t = i / 20
        w = width / 2 * math.sin(math.pi * t) ** 0.75
        cx, cy = bx + dx * t, by + dy * t
        up.append((cx + nx * w, cy + ny * w))
        dn.append((cx - nx * w, cy - ny * w))
    poly(d, up + dn[::-1], fill)


def petal(d, cx, cy, ang, start, length, width, fill):
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    lens(d, (cx + ux * start, cy + uy * start), (cx + ux * (start + length), cy + uy * (start + length)), width, fill)


def canvas():
    img = Image.new("RGB", (S * K, S * K), BG)
    d = ImageDraw.Draw(img)
    circ(d, 300, 330, 214, (230, 246, 239))
    ell(d, [214, 528, 386, 552], (205, 230, 218))
    poly(d, [(230, 440), (370, 440), (350, 540), (250, 540)], (196, 110, 80))
    ell(d, [224, 416, 376, 440], SOIL)
    return img, d


def finish(img, d, name):
    poly(d, [(222, 432), (378, 432), (378, 452), (222, 452)], (214, 128, 94))
    out = img.resize((S, S), Image.LANCZOS)
    rounded(out, 56).save(os.path.join(OUT, name))


def sparkle(d, cx, cy, r, fill):
    k = r * 0.28
    poly(d, [(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k),
             (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], fill)


def sprout(d, stage):
    glow = (255, 236, 160)
    if stage == 0:
        ell(d, [250, 404, 350, 440], (128, 98, 70))
        ell(d, [270, 392, 330, 430], (158, 118, 84))
        ell(d, [280, 397, 304, 410], (186, 148, 110))
        sparkle(d, 226, 330, 20, glow)
        sparkle(d, 372, 292, 26, glow)
        sparkle(d, 318, 214, 16, glow)
        sparkle(d, 252, 220, 11, glow)
    else:
        stroke(d, cubic((300, 438), (300, 400), (302, 360), (300, 326), 20), GREEN, 10)
        lens(d, (300, 372), (372, 336), 48, GREEN)
        lens(d, (300, 384), (228, 346), 48, GREEN)
        lens(d, (300, 336), (300, 292), 26, LIGHT)
        sparkle(d, 236, 258, 18, glow)
        sparkle(d, 366, 232, 24, glow)


def draw_rose(d, stage):
    if stage == 2:
        stroke(d, [(300, 436), (300, 266)], DARK, 9)
        lens(d, (300, 372), (232, 336), 36, DARK)
        lens(d, (300, 336), (366, 302), 36, DARK)
        poly(d, [(300, 392), (314, 388), (300, 402)], DARK)
        poly(d, [(300, 350), (286, 346), (300, 360)], DARK)
        lens(d, (300, 270), (290, 188), 46, (214, 60, 90))
        lens(d, (300, 270), (312, 196), 36, (236, 92, 118))
        lens(d, (300, 272), (264, 238), 16, DARK)
        lens(d, (300, 272), (338, 238), 16, DARK)
    else:
        stroke(d, [(300, 436), (300, 226)], DARK, 9)
        lens(d, (300, 380), (226, 344), 38, DARK)
        lens(d, (300, 340), (372, 304), 38, DARK)
        lens(d, (300, 300), (232, 268), 34, GREEN)
        lens(d, (300, 292), (366, 262), 34, GREEN)
        poly(d, [(300, 396), (314, 392), (300, 406)], DARK)
        lens(d, (300, 226), (250, 240), 18, DARK)
        lens(d, (300, 226), (350, 240), 18, DARK)
        circ(d, 300, 166, 60, (233, 84, 112))
        circ(d, 292, 172, 47, (214, 60, 90))
        circ(d, 308, 162, 36, (238, 104, 130))
        circ(d, 296, 170, 24, (196, 46, 82))
        circ(d, 304, 164, 12, (236, 100, 126))
        arc(d, 292, 172, 47, 150, 300, (170, 32, 66), 4)
        arc(d, 308, 162, 36, 330, 140, (200, 60, 94), 4)
        arc(d, 296, 170, 24, 20, 200, (150, 28, 60), 3)


def draw_sunflower(d, stage):
    if stage == 2:
        stroke(d, [(300, 436), (300, 262)], DARK, 13)
        lens(d, (300, 380), (216, 332), 66, LIGHT)
        lens(d, (300, 344), (386, 296), 66, LIGHT)
        for a in range(0, 360, 40):
            petal(d, 300, 232, a, 20, 40, 16, (252, 196, 48))
        circ(d, 300, 232, 34, DARK)
        circ(d, 300, 232, 25, LIGHT)
    else:
        stroke(d, [(300, 436), (300, 232)], DARK, 13)
        lens(d, (300, 390), (212, 344), 70, LIGHT)
        lens(d, (300, 350), (388, 302), 70, LIGHT)
        for a in range(0, 360, 30):
            petal(d, 300, 150, a, 30, 66, 30, (245, 166, 30))
        for a in range(15, 375, 30):
            petal(d, 300, 150, a, 30, 56, 28, (252, 196, 48))
        circ(d, 300, 150, 42, (110, 72, 40))
        circ(d, 300, 150, 32, (92, 58, 32))
        for i in range(16):
            r = 4 + 26 * math.sqrt(i / 16)
            a = i * 2.39996
            circ(d, 300 + r * math.cos(a), 150 + r * math.sin(a), 3, (140, 96, 56))


def draw_tulip(d, stage):
    leaf = (66, 156, 96)
    if stage == 2:
        lens(d, (296, 440), (246, 280), 40, leaf)
        lens(d, (304, 440), (354, 286), 40, leaf)
        stroke(d, [(300, 436), (300, 258)], DARK, 8)
        ell(d, [274, 186, 326, 266], (240, 98, 86))
        lens(d, (306, 262), (310, 196), 22, (255, 134, 120))
    else:
        lens(d, (296, 440), (240, 268), 44, leaf)
        lens(d, (304, 440), (362, 276), 44, leaf)
        stroke(d, [(300, 436), (300, 226)], DARK, 9)
        lens(d, (294, 226), (260, 108), 56, (222, 76, 70))
        lens(d, (306, 226), (340, 108), 56, (222, 76, 70))
        ell(d, [266, 160, 334, 232], (240, 98, 86))
        lens(d, (300, 226), (300, 92), 62, (240, 98, 86))
        lens(d, (312, 222), (318, 120), 20, (255, 134, 120))


def draw_lavender(d, stage):
    stem = (110, 160, 120)
    leaf = (120, 170, 130)
    V1, V2 = (142, 124, 195), (176, 156, 222)
    for tip in ((250, 350), (350, 350), (268, 316), (332, 316)):
        lens(d, (300, 436), tip, 10, leaf)
    if stage == 2:
        for end, bend in (((280, 296), (292, 360)), ((300, 276), (300, 360)), ((320, 296), (308, 360))):
            stroke(d, cubic((300, 436), bend, bend, end, 20), stem, 5)
            circ(d, end[0], end[1] - 4, 9, V1)
            circ(d, end[0], end[1] + 10, 7, V2)
            circ(d, end[0], end[1] + 22, 6, V1)
    else:
        for end, ctrl in (((262, 262), (262, 372)), ((338, 262), (338, 372)), ((300, 226), (300, 330))):
            stroke(d, cubic((300, 436), ctrl, ctrl, end, 24), stem, 5)
        for cx, top, bottom in ((262, 150, 262), (338, 150, 262), (300, 96, 226)):
            y = bottom
            i = 0
            while y >= top:
                side = 7 if i % 2 == 0 else -7
                circ(d, cx + side, y, 11, V1 if i % 2 == 0 else V2)
                y -= 13
                i += 1
            circ(d, cx, top - 6, 9, V1)


def bell(d, x, y, s, ped):
    blue, deep, light = (79, 134, 222), (58, 108, 200), (130, 176, 244)
    stroke(d, [(x, y), (x, y + ped)], DARK, 4)
    y = y + ped
    poly(d, [(x - 8 * s, y), (x + 8 * s, y), (x + 14 * s, y + 28 * s), (x + 24 * s, y + 48 * s),
             (x - 24 * s, y + 48 * s), (x - 14 * s, y + 28 * s)], blue)
    ell(d, [x - 26 * s, y + 40 * s, x + 26 * s, y + 56 * s], deep)
    lens(d, (x - 6 * s, y + 8 * s), (x - 12 * s, y + 42 * s), 8 * s, light)


def draw_bluebell(d, stage):
    blue = (79, 134, 222)
    if stage == 2:
        lens(d, (298, 440), (246, 296), 18, GREEN)
        lens(d, (302, 440), (358, 322), 18, GREEN)
        stroke(d, cubic((300, 436), (298, 330), (300, 250), (348, 256), 30), DARK, 7)
        ell(d, [336, 256, 366, 300], blue)
        lens(d, (346, 262), (344, 290), 8, (130, 176, 244))
    else:
        lens(d, (298, 440), (240, 292), 20, GREEN)
        lens(d, (302, 440), (366, 316), 20, GREEN)
        stem = cubic((300, 436), (300, 300), (300, 180), (300, 150), 30)
        arch = cubic((300, 150), (300, 96), (410, 90), (452, 180), 40)
        stroke(d, stem + arch, DARK, 8)
        for idx, s, ped in ((10, 0.8, 14), (19, 0.8, 34), (28, 0.8, 14), (36, 0.75, 30), (40, 0.65, 12)):
            x, y = arch[idx]
            bell(d, x, y, s, ped)


DRAW = {
    "rose": draw_rose,
    "sunflower": draw_sunflower,
    "tulip": draw_tulip,
    "lavender": draw_lavender,
    "bluebell": draw_bluebell,
}


def flowers():
    for key in SPECIES:
        for stage in range(STAGES):
            img, d = canvas()
            if stage < 2:
                sprout(d, stage)
            else:
                DRAW[key](d, stage)
            finish(img, d, plant_name(key, stage))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for fn in (sunrise, cracked_bowl, flower_in_crack, lantern, hands):
        fn()
    flowers()
    cards()
