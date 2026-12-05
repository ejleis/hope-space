import math
import os
import random
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
S = 600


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


def card(name, color, w=720, h=240, radius=52, border=None):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius, fill=color, outline=border, width=3 if border else 0)
    img.save(os.path.join(OUT, name))


def cards():
    card("card_white.png", (255, 255, 255))
    card("card_mint.png", (221, 241, 232))
    card("card_lavender.png", (232, 226, 246))
    card("card_butter.png", (251, 238, 201))
    card("card_rose.png", (250, 228, 230))
    card("card_input.png", (255, 255, 255), border=(214, 222, 232))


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


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for fn in (sunrise, cracked_bowl, flower_in_crack, lantern, hands):
        fn()
    for i in range(4):
        plant(i)
    cards()
