"""Pebble 15 s launch video (1080x1920). Renders frames with Pillow, pipes to ffmpeg.
Photos are procedural (made here), UI is mocked. Audio is synthesised with numpy."""
import math, random, subprocess, wave, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, DUR = 1080, 1920, 30, 15
N = FPS * DUR
FD = "C:/Windows/Fonts/"
BOLD, REG, SEMI = "segoeuib.ttf", "segoeui.ttf", "seguisb.ttf"
if not os.path.exists(FD + SEMI): SEMI = BOLD
def font(name, s): return ImageFont.truetype(FD + name, s)

BG = (20, 22, 30)
INK = (245, 243, 238); MUTED = (150, 156, 175)
ACC = (255, 138, 76); MINT = (110, 220, 180)

def ease(t): t = max(0, min(1, t)); return t*t*(3-2*t)
def eo(t): t = max(0, min(1, t)); return 1-(1-t)**3
def seg(t, a, b): return (t-a)/(b-a)
def lerp(a, b, k): return a+(b-a)*k

# ---------- procedural photos ----------
PALS = [((255,170,90),(120,60,110),(40,30,70)), ((120,200,240),(60,110,190),(30,50,90)),
        ((250,210,120),(230,110,90),(80,40,80)), ((150,230,190),(50,140,140),(20,60,80)),
        ((240,150,180),(150,80,170),(50,40,110)), ((200,220,120),(90,160,90),(30,70,60))]
def make_photo(seed, size=240):
    r = random.Random(seed); top, mid, bot = [np.array(c, float) for c in PALS[seed % len(PALS)]]
    a = np.linspace(0, 1, size)[:, None, None]
    img = np.where(a < .6, top*(1-a/.6)+mid*(a/.6), mid*(1-(a-.6)/.4)+bot*((a-.6)/.4))
    im = Image.fromarray(np.broadcast_to(img, (size, size, 3)).astype(np.uint8)); d = ImageDraw.Draw(im)
    sx, sy, sr = r.randint(40, size-40), r.randint(40, 110), r.randint(22, 36)
    d.ellipse([sx-sr, sy-sr, sx+sr, sy+sr], fill=(255, 245, 220))
    for i in range(3):
        base = size*(0.62+0.1*i); col = tuple(int(c*(0.55-0.12*i)) for c in bot); ph = r.random()*6
        pts = [(0, size)] + [(x, base+math.sin(x/38+ph+i)*14) for x in range(0, size+1, 12)] + [(size, size)]
        d.polygon(pts, fill=col)
    for _ in range(r.randint(2, 4)):
        x = r.randint(30, size-30); h = r.randint(36, 60)
        d.ellipse([x-8, size-h-34, x+8, size-h-18], fill=(18, 14, 28))
        d.rounded_rectangle([x-11, size-h-16, x+11, size-6], 8, fill=(18, 14, 28))
    return im
def rounded(im, rad):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0]-1, im.size[1]-1], rad, fill=255)
    o = im.convert("RGBA"); o.putalpha(m); return o

NP = 18
PH_R = [rounded(make_photo(i*7+3), 26) for i in range(NP)]

# ---------- layout ----------
PHW, PHH = 780, 1560; PHX, PHY = (W-PHW)//2, 230
TS, GAP = 150, 14
GX = PHX + (PHW - (3*TS+2*GAP))//2
GROUPS = [("4:10 PM", "Haldi"), ("7:30 PM", "Ceremony"), ("10:15 PM", "Dance floor")]
sorted_pos, hdr_pos = [], []
y = PHY + 285
for g in range(3):
    hdr_pos.append(y); y += 62
    for k in range(6):
        sorted_pos.append((GX + (k % 3)*(TS+GAP), y + (k//3)*(TS+GAP)))
    y += 2*(TS+GAP) + 24
rnd = random.Random(11)
scatter = [(rnd.randint(40, W-340), rnd.randint(420, 1450), rnd.uniform(-26, 26), rnd.uniform(0.95, 1.3)) for _ in range(NP)]
order_pos = list(range(NP)); rnd.shuffle(order_pos)
stag = [rnd.random()*0.9 for _ in range(NP)]

def centered(layer, text, y, f, fill, alpha=1.0):
    d = ImageDraw.Draw(layer); w = d.textlength(text, font=f)
    d.text(((W-w)/2, y), text, font=f, fill=fill+(int(255*max(0, min(1, alpha))),))

_glow_cache = {}
def bg_frame(t):
    g = Image.new("RGB", (W//4, H//4), BG); gd = ImageDraw.Draw(g)
    cy = (900 + math.sin(t*0.6)*200)/4
    gd.ellipse([-75, cy-175, W/4+75, cy+175], fill=(38, 36, 60))
    return g.filter(ImageFilter.GaussianBlur(40)).resize((W, H), Image.BILINEAR).convert("RGBA")

F_HERO = font(BOLD, 104); F_SM = font(REG, 34); F_TINY = font(SEMI, 30); F_NUM = font(BOLD, 300); F_HDR = font(BOLD, 40)

def draw_phone(im, a, yoff, sorted_on):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); A = int(255*a)
    x0, y0 = PHX, PHY+yoff
    d.rounded_rectangle([x0-14, y0-14, x0+PHW+14, y0+PHH+14], 92, fill=(8, 9, 14, A))
    d.rounded_rectangle([x0, y0, x0+PHW, y0+PHH], 80, fill=(246, 244, 240, A))
    d.rounded_rectangle([x0+PHW//2-90, y0+22, x0+PHW//2+90, y0+58], 18, fill=(8, 9, 14, A))
    d.ellipse([x0+44, y0+96, x0+104, y0+156], fill=ACC+(A,))
    d.ellipse([x0+60, y0+112, x0+88, y0+140], fill=(255, 235, 215, A))
    d.text((x0+124, y0+92), "Pebble", font=font(BOLD, 44), fill=(28, 28, 36, A))
    d.text((x0+124, y0+146), "Priya & Arjun's wedding  ·  18 photos", font=font(REG, 26), fill=(110, 112, 125, A))
    label = "Sorted by capture date" if sorted_on else "Unsorted"
    col = ACC if sorted_on else (150, 150, 160)
    cw = d.textlength(label, font=F_TINY) + 60; cy = y0+215
    d.rounded_rectangle([x0+44, cy-18, x0+44+cw, cy+34], 30, fill=col+(A,))
    d.text((x0+74, cy-10), label, font=F_TINY, fill=(255, 255, 255, A))
    im.alpha_composite(L)

S_SORT0 = 3.8
def frame(n):
    t = n / FPS
    base = bg_frame(t)
    pin = ease(seg(t, 3.0, 3.9)); pout = ease(seg(t, 8.2, 9.0))
    pa = pin*(1-pout); phone_off = lerp(160, 0, eo(seg(t, 3.0, 3.9))) + lerp(0, -260, pout)
    if pa > 0.001: draw_phone(base, pa, phone_off, t > S_SORT0+0.6)

    tile_alpha = 1 - ease(seg(t, 8.2, 8.9))
    if tile_alpha > 0.01:
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); items = []
        for i in range(NP):
            sx, sy, rot, sc = scatter[i]
            dx = math.sin(t*1.3+i)*14*(1-0); dy = math.cos(t*1.1+i*1.7)*14
            slot = sorted_pos[order_pos[i]]
            k = eo(seg(t, S_SORT0+stag[i]*0.9, S_SORT0+stag[i]*0.9+1.3))
            intro = eo(seg(t, 0.15+i*0.06, 0.65+i*0.06))
            px = lerp(sx+dx, slot[0], k); py = lerp(sy+dy, slot[1]+phone_off, k)
            items.append((k, i, px, py, lerp(300*sc/1.1, TS, k), lerp(rot, 0, k), intro))
        items.sort(key=lambda z: -z[0])
        for k, i, px, py, size, r, intro in items:
            if intro <= 0.01: continue
            s = max(8, int(size*(0.6+0.4*intro)))
            im = PH_R[i].resize((s, s), Image.LANCZOS)
            if abs(r) > 0.3: im = im.rotate(r, expand=True, resample=Image.BICUBIC)
            a = intro*tile_alpha
            ox, oy = int(px-(im.size[0]-s)/2), int(py-(im.size[1]-s)/2)
            if k < 0.9:
                sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v*0.4*a)))
                L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)), (ox+6, oy+16)) if (0 <= ox+6 < W-sh.size[0] and 0 <= oy+16 < H-sh.size[1]) else None
            if a < 1: im.putalpha(im.split()[3].point(lambda v: int(v*a)))
            if ox < 0 or oy < 0 or ox+im.size[0] > W or oy+im.size[1] > H:
                big = Image.new("RGBA", (W+400, H+400), (0, 0, 0, 0)); big.alpha_composite(im, (ox+200, oy+200))
                L.alpha_composite(big.crop((200, 200, W+200, H+200)))
            else:
                L.alpha_composite(im, (ox, oy))
        base.alpha_composite(L)
        T = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(T)
        for g, (tm, ev) in enumerate(GROUPS):
            ha = ease(seg(t, S_SORT0+0.5+g*0.55, S_SORT0+1.2+g*0.55))*tile_alpha
            if ha > 0:
                yy = hdr_pos[g]+phone_off
                td.text((GX, yy), "Sat 14 Jun", font=F_HDR, fill=(28, 28, 36, int(255*ha)))
                wd = td.textlength("Sat 14 Jun", font=F_HDR)
                td.text((GX+wd+16, yy+8), f"{tm}  ·  {ev}", font=font(REG, 28), fill=(235, 100, 40, int(255*ha)))
        base.alpha_composite(T)

    T = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(T)
    a1 = ease(seg(t, 0.3, 1.0))*(1-ease(seg(t, 2.7, 3.3)))
    if a1 > 0.01:
        centered(T, "Event photos.", 90, F_HERO, INK, a1)
        centered(T, "Wrong order.", 215, F_HERO, ACC, a1)
        centered(T, "Sorted by upload time, not when it happened.", 350, F_SM, MUTED, a1)
    a2 = ease(seg(t, 3.1, 3.8))*(1-ease(seg(t, 7.9, 8.4)))
    if a2 > 0.01:
        centered(T, "Pebble reads the", 62, font(BOLD, 62), INK, a2)
        centered(T, "real capture date.", 140, font(BOLD, 62), ACC, a2)
    a2c = ease(seg(t, 6.3, 7.0))*(1-ease(seg(t, 7.9, 8.4)))
    if a2c > 0.01:
        centered(T, "Sorted the moment you upload.", 1842, font(SEMI, 40), INK, a2c)
    # result number
    a3 = ease(seg(t, 8.6, 9.1))*(1-ease(seg(t, 11.3, 11.8)))
    if a3 > 0.01:
        prog = eo(seg(t, 8.7, 10.3)); cnt = int(1248*prog)
        centered(T, "One wedding, sorted", 640, font(SEMI, 48), MUTED, a3)
        centered(T, f"{cnt:,}", 710, F_NUM, INK, a3)
        centered(T, "photos back in order", 1090, font(BOLD, 66), ACC, a3)
        bw = 640; bx = (W-bw)//2
        d.rounded_rectangle([bx, 1240, bx+bw, 1260], 10, fill=(60, 64, 82, int(255*a3)))
        d.rounded_rectangle([bx, 1240, bx+max(20, int(bw*prog)), 1260], 10, fill=MINT+(int(255*a3),))
        centered(T, "Zero dragging. Zero guessing.", 1295, F_SM, MUTED, a3)
    # name
    a4 = ease(seg(t, 11.8, 12.4))
    if a4 > 0.01:
        sc = lerp(0.85, 1.0, eo(seg(t, 11.8, 12.7))); cx, cy = W//2, 640; r = int(150*sc); A = int(255*a4)
        d.ellipse([cx-r, cy-int(r*0.78), cx+r, cy+int(r*0.78)], fill=ACC+(A,))
        d.ellipse([cx-int(r*0.5), cy-int(r*0.58), cx+int(r*0.05), cy-int(r*0.2)], fill=(255, 190, 150, int(200*a4)))
        centered(T, "Pebble", 830, font(BOLD, int(200*sc)), INK, a4)
        centered(T, "Photos in the order it happened.", 1130, font(SEMI, 46), MUTED, ease(seg(t, 12.4, 13.1)))
        pill = ease(seg(t, 13.1, 13.7))
        if pill > 0.01:
            pw = 520; p0 = (W-pw)//2
            d.rounded_rectangle([p0, 1290, p0+pw, 1390], 50, fill=ACC+(int(255*pill),))
            centered(T, "Get Pebble", 1308, font(BOLD, 54), (30, 22, 20), pill)
    base.alpha_composite(T)
    return base.convert("RGB")

def make_audio(path):
    sr = 44100; n = sr*DUR; t = np.arange(n)/sr; y = np.zeros(n)
    def note(f, t0, dur, vol):
        m = (t >= t0) & (t < t0+dur); tt = t[m]-t0
        env = np.minimum(tt/0.08, 1)*np.exp(-tt*3.0/dur)
        y[m] += vol*env*(np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt))
    for t0, fs in [(0, [220, 277.2, 329.6]), (3.75, [246.9, 311.1, 370]), (7.5, [196, 247, 294]), (11.25, [220, 277.2, 329.6])]:
        for f in fs: note(f, t0, 3.7, 0.05)
    for i in range(NP): note(880*(1+(i % 6)*0.125), S_SORT0+stag[i]*0.9+1.0, 0.25, 0.05)
    note(523.3, 8.7, 0.8, 0.07); note(784, 11.85, 2.5, 0.08); note(1046.5, 11.9, 2.5, 0.05)
    y *= np.minimum(1, (DUR-t)/0.8)
    y = (y/np.max(np.abs(y))*0.6*32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())

if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)
    wav = os.path.join(OUT, "audio.wav"); make_audio(wav)
    out = os.path.join(OUT, "launch.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
        "-t", str(DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for n in range(N): p.stdin.write(frame(n).tobytes())
    p.stdin.close(); p.wait()
    for name, tt in (("f1", 1.0), ("f2", 7.0), ("f3", 14.0)):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(tt), "-i", out, "-frames:v", "1", "-q:v", "2", os.path.join(OUT, "frames", name+".jpg")])
    os.remove(wav)
