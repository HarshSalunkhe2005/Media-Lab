# Pebble launch video builder: Pillow frames piped to ffmpeg, then muxed with work/audio.wav (make_audio.py).
import subprocess, math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD = "C:/Users/Harsh/Projects/Media-Lab/plugins/media-lab/skills/media-lab/assets/fonts/"
def F(w, s): return ImageFont.truetype(FD + f"inter-latin-{w}-normal.woff", s)
W, H, FPS, DUR = 1080, 1920, 30, 15
PAPER = (244, 239, 230); INK = (27, 26, 23); ACC = (226, 85, 45); GREY = (120, 114, 104); CARD = (252, 250, 245); LINE = (222, 214, 200)
rng = np.random.RandomState(3)
GRAIN = (rng.randn(H, W, 1) * 4).astype(np.int16)

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def inout(x): x = max(0, min(1, x)); return 3 * x * x - 2 * x ** 3

# flat illustrated "photos"; index = true capture order
SORTED = [("Sat", "10:05 AM", 0.15), ("Sat", "1:40 PM", 0.5), ("Sat", "4:10 PM", 0.8),
          ("Sun", "9:30 AM", 0.2), ("Sun", "12:15 PM", 0.45), ("Sun", "7:45 PM", 1.0),
          ("Mon", "8:20 AM", 0.1), ("Mon", "11:00 AM", 0.4), ("Mon", "2:30 PM", 0.7)]
PERM = [5, 0, 7, 2, 8, 3, 1, 6, 4]   # slot -> sorted index (arrival order)
SENT = ["11:42 PM", "11:40 PM", "11:43 PM", "11:41 PM", "11:42 PM", "11:44 PM", "11:40 PM", "11:43 PM", "11:41 PM"]
TS = 252; G = 16; GX = 170; GY = 520
def slot_xy(k): return (GX + (k % 3) * (TS + G), GY + (k // 3) * (TS + G))

def photo(i, tod):
    r = random.Random(i * 7 + 1); S = TS * 2
    if tod > 0.95: sky = (70, 60, 100)
    elif tod < 0.25: sky = (238, 196, 150)
    elif tod < 0.6: sky = (150, 200, 230)
    else: sky = (240, 170, 115)
    im = Image.new("RGB", (S, S), sky); d = ImageDraw.Draw(im)
    sx = int(S * (0.15 + 0.7 * tod)); sy = int(S * (0.55 - 0.35 * math.sin(math.pi * min(tod, 1))))
    d.ellipse([sx - 50, sy - 50, sx + 50, sy + 50], fill=(255, 245, 215) if tod < .95 else (235, 235, 245))
    hc = [(96, 128, 98), (70, 98, 84)] if tod < .95 else [(40, 48, 70), (28, 34, 52)]
    for k, c in enumerate(hc):
        y0 = int(S * (0.62 + 0.12 * k)); pts = [(0, S)]
        for x in range(0, S + 40, 40): pts.append((x, y0 + int(30 * math.sin(x / 90 + i + k * 2))))
        pts.append((S, S)); d.polygon(pts, fill=c)
    for p in range(2 + i % 3):
        x = int(S * (0.2 + 0.6 * r.random())); y = int(S * 0.8) + r.randint(-20, 30); h = r.randint(70, 110)
        col = r.choice([(200, 60, 50), (40, 90, 150), (240, 200, 60), (60, 60, 70), (230, 230, 225)])
        d.rounded_rectangle([x - 18, y - h * 0.65, x + 18, y + h * 0.35], 8, fill=col)
        d.ellipse([x - 17, y - h * 0.65 - 36, x + 17, y - h * 0.65 - 2], fill=r.choice([(120, 80, 60), (190, 140, 110), (90, 60, 45)]))
    a = np.array(im).astype(np.int16) + (np.random.RandomState(i).randn(S, S, 1) * 5).astype(np.int16)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((TS, TS), Image.LANCZOS)
    m = Image.new("L", (TS, TS), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, TS - 1, TS - 1], 22, fill=255)
    out = Image.new("RGBA", (TS, TS)); out.paste(im, (0, 0)); out.putalpha(m); return out
TILES = [photo(i, SORTED[i][2]) for i in range(9)]

def text(d, xy, s, font, fill, anchor="la"): d.text(xy, s, font=font, fill=fill, anchor=anchor)
def chip(d, x, y, s, font, bg, fg, pad=14, h=44):
    w = int(font.getlength(s)) + pad * 2
    d.rounded_rectangle([x, y, x + w, y + h], h // 2, fill=bg); d.text((x + pad, y + h // 2), s, font=font, fill=fg, anchor="lm")

f_h = F(800, 80); f_chip = F(600, 24); f_small = F(600, 28); f_cap = F(800, 44)

def frame(t):
    def scene_main():
        im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
        d.rounded_rectangle([40, 400, 1040, 1360], 44, fill=CARD, outline=LINE, width=3)
        d.ellipse([84, 440, 128, 484], fill=ACC); text(d, (146, 462), "Pebble", F(800, 40), INK, "lm")
        text(d, (1000, 462), "Campus fest, 3 days", f_small, GREY, "rm")
        d.line([70, 500, 1010, 500], fill=LINE, width=2)
        scan_t = lambda i: 3.7 + i * 0.24
        for k in range(9):
            s = PERM[k]
            x0, y0 = slot_xy(k); x1, y1 = slot_xy(s)
            p = inout((t - (6.1 + k * 0.07)) / 0.9)
            x = x0 + (x1 - x0) * p; y = y0 + (y1 - y0) * p
            ent = ease((t - k * 0.04) / 0.5)
            yy = y - (1 - ent) * 60 - math.sin(math.pi * p) * 10
            if ent <= 0: continue
            sh = Image.new("RGBA", (TS + 40, TS + 40), (0, 0, 0, 0))
            ImageDraw.Draw(sh).rounded_rectangle([20, 26, TS + 20, TS + 26], 22, fill=(0, 0, 0, int(40 * ent + 30 * math.sin(math.pi * p))))
            sh = sh.filter(ImageFilter.GaussianBlur(10)); im.paste(sh, (int(x) - 20, int(yy) - 20), sh)
            tl = TILES[s].copy()
            if ent < 1: tl.putalpha(tl.getchannel("A").point(lambda v: int(v * ent)))
            im.paste(tl, (int(x), int(yy)), tl)
            d = ImageDraw.Draw(im)
            if t >= scan_t(k):
                chip(d, int(x) + 12, int(yy) + TS - 56, f"{SORTED[s][0]} {SORTED[s][1]}", f_chip, ACC, (255, 255, 255))
            else:
                chip(d, int(x) + 12, int(yy) + TS - 56, "sent " + SENT[k], f_chip, (60, 56, 50), (235, 230, 220))
        d = ImageDraw.Draw(im)
        if 3.55 < t < 5.95:
            sweep = min(8.99, (t - 3.6) / 2.3 * 9.0); row = int(sweep // 3); col = int(sweep - row * 3)
            bx = GX + col * (TS + G); by = GY + row * (TS + G)
            d.rounded_rectangle([bx - 6, by - 6, bx + TS + 6, by + TS + 6], 26, outline=ACC, width=6)
        ga = ease((t - 7.5) / 0.5)
        if ga > 0.3:
            for r_, dn in enumerate(["SAT", "SUN", "MON"]):
                yc = GY + r_ * (TS + G) + TS // 2
                text(d, (104, yc), dn, F(800, 28), ACC, "mm")
                d.line([GX - 24, yc - TS // 2 + 10, GX - 24, yc + TS // 2 - 10], fill=ACC, width=5)
        return im
    main = scene_main()
    def win(a, b, fi=0.3, fo=0.3): return min(ease((t - a) / fi), ease((b - t) / fo))
    def over(lines, y, a):
        if a <= 0: return
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for j, l in enumerate(lines): od.text((W // 2, y + j * 92), l, font=f_h, fill=INK + (int(255 * a),), anchor="ma")
        main.paste(ov, (0, 0), ov)
    def cap(s, a, n=None):
        if a <= 0: return
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        w = int(f_cap.getlength(s)) + (110 if n else 60); x = (W - w) // 2; y = 1430
        od.rounded_rectangle([x, y, x + w, y + 92], 46, fill=INK + (int(255 * a),))
        tx = x + 30
        if n:
            od.ellipse([x + 16, y + 16, x + 76, y + 76], fill=ACC + (int(255 * a),))
            od.text((x + 46, y + 46), str(n), font=f_cap, fill=(255, 255, 255, int(255 * a)), anchor="mm"); tx = x + 92
        od.text((tx, y + 46), s, font=f_cap, fill=(255, 255, 255, int(255 * a)), anchor="lm")
        main.paste(ov, (0, 0), ov)
    over(["Group chat photos", "never land in order."], 150, win(0.1, 3.3))
    over(["Pebble reads the", "real capture date."], 150, win(3.4, 6.0))
    over(["Then sorts the", "whole day."], 150, win(6.1, 9.2))
    cap("All sent within 5 minutes", win(1.4, 3.3))
    cap("Read the date each photo was shot", win(3.8, 6.0), 1)
    cap("Sort and group by day", win(6.4, 9.2), 2)
    out = main
    if t >= 9.0:
        pr = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(pr)
        n = int(212 * ease((t - 9.5) / 1.4))
        text(d, (W // 2, 700), f"{n}", F(800, 420), ACC, "mm")
        text(d, (W // 2, 960), "photos in real order", F(800, 70), PAPER, "mm")
        sa = ease((t - 10.8) / 0.4)
        if sa > 0:
            c = tuple(int(INK[k] * (1 - sa) + PAPER[k] * sa) for k in range(3))
            d.line([W // 2 - 300, 1080, W // 2 + 300, 1080], fill=(80, 76, 70), width=3)
            text(d, (W // 2, 1170), "in 4 seconds", F(800, 96), c, "mm")
        text(d, (W // 2, 1330), "Demo figures from a sample event", F(600, 30), (150, 144, 134), "mm")
        out = Image.blend(main, pr, ease((t - 9.0) / 0.4))
    if t >= 12.3:
        ct = Image.new("RGB", (W, H), PAPER)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        sc = 0.85 + 0.15 * ease((t - 12.3) / 0.6)
        cx, cy = W // 2, 700; rw, rh = int(190 * sc), int(140 * sc)
        od.ellipse([cx - rw, cy - rh, cx + rw, cy + rh], fill=ACC)
        od.ellipse([cx - rw + 36, cy - rh + 26, cx - rw + 120, cy - rh + 78], fill=(240, 130, 95))
        ct.paste(ov, (0, 0), ov); d = ImageDraw.Draw(ct)
        text(d, (W // 2, 1010), "Pebble", F(800, 210), INK, "mm")
        text(d, (W // 2, 1190), "Sorted by real time.", F(600, 56), GREY, "mm")
        out = Image.blend(out, ct, ease((t - 12.3) / 0.4))
    a = np.array(out).astype(np.int16) + GRAIN
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for t in [1.0, 2.5, 4.6, 5.5, 7.0, 8.5, 11.0, 14.5]: frame(t).save(f"work/s_{t}.jpg", quality=90)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "work/audio.wav",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "launch.mp4"], stdin=subprocess.PIPE)
    for i in range(FPS * DUR): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
