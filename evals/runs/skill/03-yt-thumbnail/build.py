# Thumbnail build: 1280x720. Concept: a portfolio grid of 20 blocks, 16 deleted, 4 kept; "-80%" big.
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
random.seed(7)
W,H=1280,720
F="C:/Windows/Fonts/arialbd.ttf"
INK=(17,17,19); PAPER=(244,240,230); RED=(255,59,48); DIM=(52,52,56)
img=Image.new("RGB",(W,H),INK)
d=ImageDraw.Draw(img)
# grid right side
cols,rows=5,4; cw,ch,g=98,98,12
gx=W-cols*cw-(cols-1)*g-60; gy=110
keep={(1,1),(2,1),(2,2),(3,0)}  # 4 kept
kept_pos=[]
for r in range(rows):
    for c in range(cols):
        x=gx+c*(cw+g); y=gy+r*(ch+g)
        if (c,r) in keep or (c,r)==(0,3):
            pass
cells=[(c,r) for r in range(rows) for c in range(cols)]
keepset=set(random.sample(cells,4))
for (c,r) in cells:
    x=gx+c*(cw+g); y=gy+r*(ch+g)
    if (c,r) in keepset:
        d.rounded_rectangle([x,y,x+cw,y+ch],10,fill=PAPER)
        d.rectangle([x+14,y+16,x+cw-40,y+26],fill=INK)
        d.rectangle([x+14,y+36,x+cw-14,y+42],fill=(150,146,136))
        d.rectangle([x+14,y+50,x+cw-30,y+56],fill=(150,146,136))
    else:
        d.rounded_rectangle([x,y,x+cw,y+ch],10,fill=DIM)
        d.rectangle([x+14,y+16,x+cw-40,y+26],fill=(92,92,98))
        d.rectangle([x+14,y+36,x+cw-14,y+42],fill=(76,76,82))
        d.line([x+8,y+ch-8,x+cw-8,y+8],fill=RED,width=6)
# the first-row X lines make clutter read as deleted
# text
big=ImageFont.truetype(F,270)
d.text((36,170),"-80%",font=big,fill=PAPER)
sm=ImageFont.truetype(F,64)
d.text((46,500),"kept 4 of 20",font=sm,fill=RED)
# grain
a=np.array(img).astype(np.int16)
a+=np.random.default_rng(3).normal(0,7,a.shape[:2])[...,None].astype(np.int16)
img=Image.fromarray(np.clip(a,0,255).astype("uint8"))
img.save("thumb.png")
img.resize((160,90)).save("small_check.png")
