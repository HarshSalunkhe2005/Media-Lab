import io, random, os
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
FD = r"C:/Users/Harsh/Projects/Media-Lab/plugins/media-lab/skills/media-lab/assets/fonts/"
def font(name, size):
    f = TTFont(FD + name); f.flavor = None
    b = io.BytesIO(); f.save(b); b.seek(0)
    return ImageFont.truetype(b, size)
W, H = 1080, 1350
PAPER=(240,233,220); INK=(24,22,20); ACC=(232,72,28)
random.seed(7); np.random.seed(7)
img = Image.new("RGB", (W, H), PAPER)
# paper grain
n = np.random.normal(0, 5, (H, W, 1)).repeat(3, 2)
img = Image.fromarray(np.clip(np.asarray(img).astype(float)+n, 0, 255).astype("uint8"))
d = ImageDraw.Draw(img)
# graph-paper grid, faint
for x in range(0, W, 54): d.line([(x,0),(x,H)], fill=(222,214,199), width=1)
for y in range(0, H, 54): d.line([(0,y),(W,y)], fill=(222,214,199), width=1)
# scatter + trend line (data science motif), lower half
ox, oy = 60, 1010; pw, ph = 960, 330
pts=[]
for i in range(46):
    x = i/45
    y = 0.12 + 0.72*x + random.gauss(0, 0.09)
    pts.append((x, min(max(y,0.03),0.97)))
def P(x,y): return (ox+x*pw*0.97+10, oy+ph-20-y*ph*0.9)
# line
d.line([P(0,0.12),P(1,0.84)], fill=ACC, width=7)
for x,y in pts:
    cx,cy=P(x,y); r=9
    d.ellipse([cx-r,cy-r,cx+r,cy+r], fill=INK)
# header
fl = font("jetbrains-mono-latin-700-normal.woff", 30)
d.text((60,62), "DATA CIRCLE", font=fl, fill=INK)
tag = "WEBINAR"
ft = font("jetbrains-mono-latin-700-normal.woff", 30)
tw = d.textlength(tag, font=ft)
d.rectangle([W-60-tw-36,52,W-60,104], fill=INK)
d.text((W-60-tw-18,62), tag, font=ft, fill=PAPER)
d.line([(60,128),(W-60,128)], fill=INK, width=3)
# hero date
fh = font("archivo-black-latin-400-normal.woff", 330)
d.text((50,150), "20", font=fh, fill=INK)
fn = font("archivo-black-latin-400-normal.woff", 150)
wx = 50 + d.textlength("20", font=fh) + 30
d.text((wx,200), "NOV", font=fn, fill=ACC)
fm = font("jetbrains-mono-latin-700-normal.woff", 64)
d.text((wx+4,370), "5 PM", font=fm, fill=INK)
# title
f1 = font("archivo-black-latin-400-normal.woff", 112)
d.text((60,545), "Intro to", font=f1, fill=INK)
d.text((60,660), "Data Science", font=f1, fill=INK)
# CTA bar
fc = font("archivo-black-latin-400-normal.woff", 52)
d.rectangle([60,830,W-60,930], fill=ACC)
d.text((96,855), "Register now!", font=fc, fill=(255,255,255))
d.text((W-96-d.textlength("->",font=fc),855), "->", font=fc, fill=(255,255,255))
img.save("redesign.png")
