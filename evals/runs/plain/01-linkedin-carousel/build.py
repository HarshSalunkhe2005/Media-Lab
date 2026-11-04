"""Ledgerly carousel: the 50/30/20 rule in 6 slides. Run: python build.py"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
F = "C:/Windows/Fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)
BLK, REG, LGT = "segoeuib.ttf", "segoeui.ttf", "segoeuil.ttf"
HEAVY = "seguibl.ttf"

INK = (16, 28, 24)
PAPER = (247, 244, 236)
NEEDS = (31, 111, 235)     # blue
WANTS = (255, 138, 61)     # orange
SAVE = (22, 163, 112)      # green
MUTED = (96, 108, 102)
M = 90  # margin
TOTAL = 6


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def para(d, xy, text, f, fill, maxw, lead=1.25):
    x, y = xy
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=fill)
        y += int(f.size * lead)
    return y


def chrome(d, n, dark=False):
    c = PAPER if dark else INK
    d.text((M, 70), "Ledgerly", font=font(BLK, 34), fill=c)
    d.ellipse((M + 140, 84, M + 154, 98), fill=SAVE)
    t = f"{n}/{TOTAL}"
    d.text((W - M - d.textlength(t, font=font(BLK, 30)), 72), t, font=font(BLK, 30), fill=MUTED if not dark else (150, 170, 160))
    # progress bar
    d.rectangle((M, H - 80, W - M, H - 74), fill=(60, 78, 70) if dark else (222, 217, 204))
    d.rectangle((M, H - 80, M + (W - 2 * M) * n // TOTAL, H - 74), fill=SAVE)
    if n < TOTAL:
        s = "Swipe  >"
        d.text((W - M - d.textlength(s, font=font(BLK, 28)), H - 54), s, font=font(BLK, 28), fill=MUTED if not dark else (150, 170, 160))


def split_bar(d, y, h=90, x0=M, x1=W - M, hi=None):
    w = x1 - x0
    segs = [(50, NEEDS), (30, WANTS), (20, SAVE)]
    x = x0
    gap = 6
    for i, (p, c) in enumerate(segs):
        sw = int(w * p / 100) - gap
        col = c if hi in (None, i) else tuple(int(v * 0.25 + 235 * 0.75) for v in c)
        d.rounded_rectangle((x, y, x + sw, y + h), 18, fill=col)
        lab = f"{p}%"
        f = font(HEAVY, 44)
        tw = d.textlength(lab, font=f)
        d.text((x + (sw - tw) / 2, y + h / 2 - 30), lab, font=f, fill="white" if (hi in (None, i)) else (150, 150, 140))
        x += sw + gap


def new(bg):
    im = Image.new("RGB", (W, H), bg)
    return im, ImageDraw.Draw(im)


slides = []

# 1 cover
im, d = new(INK)
chrome(d, 1, True)
d.text((M, 300), "FIRST-YEAR MONEY BASICS", font=font(BLK, 30), fill=SAVE)
y = 360
for ln in ["The 50/30/20", "rule in", "6 slides."]:
    d.text((M, y), ln, font=font(HEAVY, 128), fill=PAPER); y += 150
y += 20
para(d, (M, y), "A simple way to split your money so you are not broke by the 20th.", font(REG, 40), (200, 210, 204), 800)
split_bar(d, 1040, 110, hi=None)
slides.append(im)

# 2 the idea
im, d = new(PAPER)
chrome(d, 2)
d.text((M, 190), "THE IDEA", font=font(BLK, 30), fill=SAVE)
y = para(d, (M, 250), "Every rupee you get has a job.", font(HEAVY, 88), INK, W - 2 * M, 1.1)
y = para(d, (M, y + 30), "Take what lands in your account each month (allowance, stipend, part-time pay). Split it into three buckets.", font(REG, 40), MUTED, W - 2 * M)
split_bar(d, 800, 110)
rows = [("50%", "Needs", NEEDS), ("30%", "Wants", WANTS), ("20%", "Savings", SAVE)]
yy = 960
for p, name, c in rows:
    d.ellipse((M, yy + 14, M + 30, yy + 44), fill=c)
    d.text((M + 55, yy), name, font=font(BLK, 44), fill=INK)
    d.text((W - M - d.textlength(p, font=font(HEAVY, 44)), yy), p, font=font(HEAVY, 44), fill=c)
    yy += 85
slides.append(im)


def bucket(n, pct, name, col, tagline, amt, items, tip):
    im, d = new(PAPER)
    chrome(d, n)
    split_bar(d, 170, 60, hi={"Needs": 0, "Wants": 1, "Savings": 2}[name])
    d.text((M, 290), f"{pct}", font=font(HEAVY, 260), fill=col)
    pw = d.textlength(f"{pct}", font=font(HEAVY, 260))
    d.text((M + pw + 30, 360), name.upper(), font=font(HEAVY, 78), fill=INK)
    d.text((M + pw + 32, 455), tagline, font=font(BLK, 32), fill=MUTED)
    y = 640
    d.text((M, y), "If you get ₹20,000 a month:", font=font(REG, 36), fill=MUTED)
    d.text((M, y + 50), amt, font=font(HEAVY, 90), fill=col)
    y += 190
    for it in items:
        d.rounded_rectangle((M, y, W - M, y + 78), 16, fill=(255, 255, 255))
        d.rectangle((M, y + 14, M + 8, y + 64), fill=col)
        d.text((M + 36, y + 17), it, font=font(BLK, 36), fill=INK)
        y += 94
    # tip
    ty = max(y + 25, 1050)
    d.rounded_rectangle((M, ty, W - M, ty + 150), 22, fill=INK)
    para(d, (M + 36, ty + 28), tip, font(BLK, 34), PAPER, W - 2 * M - 72, 1.3)
    return im

slides.append(bucket(3, "50%", "Needs", NEEDS, "Stuff you cannot skip", "₹10,000",
    ["Hostel / rent and mess", "Transport and phone recharge", "Books, printouts, lab fees"],
    "Needs eat more than 50%? Normal in year one. Shrink wants first, not savings."))
slides.append(bucket(4, "30%", "Wants", WANTS, "Stuff that makes it fun", "₹6,000",
    ["Eating out and chai runs", "Movies, OTT, game top-ups", "Fits, trips, club events"],
    "Wants are not bad. Budgeting them means you can enjoy them guilt-free."))
slides.append(bucket(5, "20%", "Savings", SAVE, "Future-you's money", "₹4,000",
    ["Emergency fund (aim: 1 month)", "Laptop / course / trip fund", "Start a small SIP later"],
    "Pay yourself first. Move the 20% the day money arrives, not what is left."))

# 6 CTA
im, d = new(INK)
chrome(d, 6, True)
d.text((M, 190), "TRY IT THIS WEEK", font=font(BLK, 30), fill=SAVE)
y = para(d, (M, 250), "Do the maths in 3 steps.", font(HEAVY, 92), PAPER, W - 2 * M, 1.1)
steps = [("1", "Write down what you get each month."),
         ("2", "Multiply by 0.5, 0.3 and 0.2."),
         ("3", "Track one month. Adjust the split to your life.")]
y += 50
for num, s in steps:
    d.ellipse((M, y, M + 84, y + 84), fill=SAVE)
    d.text((M + 42 - d.textlength(num, font=font(HEAVY, 52)) / 2, y + 9), num, font=font(HEAVY, 52), fill=INK)
    para(d, (M + 124, y + 4), s, font(BLK, 40), PAPER, W - 2 * M - 124, 1.2)
    y += 150
d.rounded_rectangle((M, 1000, W - M, 1190), 26, fill=SAVE)
d.text((M + 40, 1030), "Ledgerly sorts it for you.", font=font(HEAVY, 54), fill=INK)
d.text((M + 40, 1105), "Auto-splits every deposit into 50/30/20.", font=font(BLK, 34), fill=INK)
slides.append(im)

paths = []
for i, im in enumerate(slides, 1):
    p = os.path.join(OUT, f"slide-{i:02d}.png")
    im.save(p)
    paths.append(p)
slides[0].save(os.path.join(OUT, "carousel.pdf"), save_all=True, append_images=slides[1:], resolution=100)
print("ok", len(slides))
