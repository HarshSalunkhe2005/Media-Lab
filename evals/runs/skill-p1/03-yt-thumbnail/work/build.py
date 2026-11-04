from PIL import Image, ImageDraw, ImageFont
import random
random.seed(4)
F="C:/Windows/Fonts/"
W,H=1280,720
bg=Image.new("RGB",(W,H),(15,17,21))
# window layer
ww,wh=600,520
win=Image.new("RGBA",(ww,wh),(0,0,0,0)); d=ImageDraw.Draw(win)
d.rounded_rectangle((0,0,ww-1,wh-1),18,fill=(236,238,242))
d.rounded_rectangle((0,0,ww-1,64),18,fill=(205,209,217)); d.rectangle((0,40,ww-1,64),fill=(205,209,217))
for i,c in enumerate([(255,95,86),(255,189,46),(39,201,63)]): d.ellipse((20+i*30,22,40+i*30,42),fill=c)
d.rounded_rectangle((130,14,ww-24,52),19,fill=(245,246,248))
d.text((152,19),"my-portfolio.dev",font=ImageFont.truetype(F+"arialbd.ttf",26),fill=(70,76,88))
cw,ch,gx,gy=120,72,14,14
x0=(ww-(4*cw+3*gx))//2; y0=88
keep={1,6,11,18}
tf=ImageFont.truetype(F+"arialbd.ttf",18)
cols=[(46,160,90),(60,110,230),(230,150,30),(150,80,210)]
k=0
for i in range(20):
    r,c=divmod(i,4); x=x0+c*(cw+gx); y=y0+r*(ch+gy)
    if i in keep:
        d.rounded_rectangle((x,y,x+cw,y+ch),10,fill=cols[k%4]); d.rectangle((x+12,y+14,x+80,y+24),fill=(255,255,255)); d.rectangle((x+12,y+34,x+100,y+42),fill=(255,255,255,170)); k+=1
        d.rounded_rectangle((x,y,x+cw,y+ch),10,outline=(30,200,90),width=5) if False else None
    else:
        d.rounded_rectangle((x,y,x+cw,y+ch),10,fill=(190,194,203))
        d.rectangle((x+12,y+14,x+70,y+22),fill=(160,165,175)); d.rectangle((x+12,y+32,x+95,y+38),fill=(165,170,180))
        d.line((x+8,y+8,x+cw-8,y+ch-8),fill=(228,40,40),width=9)
        d.line((x+cw-8,y+8,x+8,y+ch-8),fill=(228,40,40),width=9)
win=win.rotate(-4,resample=Image.BICUBIC,expand=True)
sh=Image.new("RGBA",win.size,(0,0,0,0)); sh.paste((0,0,0,150),mask=win.split()[3])
from PIL import ImageFilter
sh=sh.filter(ImageFilter.GaussianBlur(18))
px,py=640,70
bg.paste(sh,(px+8,py+14),sh); bg.paste(win,(px,py),win)
d=ImageDraw.Draw(bg)
def T(xy,s,f,size,fill,stroke=0):
    d.text(xy,s,font=ImageFont.truetype(F+f,size),fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
T((40,40),"80%","ariblk.ttf",250,(255,214,10))
T((46,300),"GONE","ariblk.ttf",160,(255,255,255))
d.rounded_rectangle((46,540,400,626),14,fill=(228,40,40))
T((72,550),"48 HOURS","ariblk.ttf",52,(255,255,255))
bg.save("../thumb.png")
bg.resize((160,90),Image.LANCZOS).resize((640,360),Image.NEAREST).save("small-view.png")
