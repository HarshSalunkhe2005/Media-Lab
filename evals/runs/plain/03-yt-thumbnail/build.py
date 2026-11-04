from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
random.seed(7)
W,H=1280,720
F="C:/Windows/Fonts/"
imp=lambda s:ImageFont.truetype(F+"impact.ttf",s)
mono=lambda s:ImageFont.truetype(F+"consolab.ttf",s)
img=Image.new("RGB",(W,H),(14,16,24))
d=ImageDraw.Draw(img)
# background grid of cluttered "page" cards (the 80% that got deleted)
cols=[(70,80,110),(60,70,100),(80,60,95)]
for i in range(26):
    x=random.randint(-20,W-150); y=random.randint(-10,H-100)
    w=random.randint(110,230); h=random.randint(70,140)
    c=random.choice(cols)
    d.rounded_rectangle([x,y,x+w,y+h],10,fill=(24,27,40),outline=c,width=2)
    d.rectangle([x+8,y+10,x+w*0.5,y+18],fill=c)
    for k in range(3):
        d.rectangle([x+8,y+28+k*14,x+w-12-random.randint(0,50),y+34+k*14],fill=(40,45,64))
# darken left for text legibility, red slash overlay
ov=Image.new("RGBA",(W,H),(0,0,0,0)); o=ImageDraw.Draw(ov)
for x in range(W):
    a=int(215*max(0,1-x/ (W*0.95)))+25
    o.line([(x,0),(x,H)],fill=(10,11,18,min(a,235)))
img=Image.alpha_composite(img.convert("RGBA"),ov)
# clean surviving card, right
card=Image.new("RGBA",(W,H),(0,0,0,0)); c=ImageDraw.Draw(card)
cx,cy,cw,ch=770,130,430,460
sh=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([cx,cy+14,cx+cw,cy+ch+14],26,fill=(0,0,0,200))
sh=sh.filter(ImageFilter.GaussianBlur(22)); img=Image.alpha_composite(img,sh)
glow=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(glow).rounded_rectangle([cx-6,cy-6,cx+cw+6,cy+ch+6],30,fill=(60,255,160,120))
img=Image.alpha_composite(img,glow.filter(ImageFilter.GaussianBlur(26)))
c.rounded_rectangle([cx,cy,cx+cw,cy+ch],26,fill=(245,247,250))
c.rounded_rectangle([cx,cy,cx+cw,cy+46],26,fill=(228,232,238)); c.rectangle([cx,cy+30,cx+cw,cy+46],fill=(228,232,238))
for i,col in enumerate([(255,95,87),(254,188,46),(40,200,64)]):
    c.ellipse([cx+20+i*26,cy+15,cx+34+i*26,cy+29],fill=col)
c.text((cx+36,cy+80),"Hi, I'm Dev.",font=imp(54),fill=(20,24,34))
c.text((cx+36,cy+148),"I build things.",font=imp(54),fill=(20,24,34))
c.rounded_rectangle([cx+36,cy+245,cx+36+200,cy+295],25,fill=(30,200,120))
c.text((cx+60,cy+252),"See work",font=imp(32),fill=(255,255,255))
for k,wd in enumerate([330,270,300]):
    c.rounded_rectangle([cx+36,cy+330+k*30,cx+36+wd,cy+342+k*30],6,fill=(214,219,228))
img=Image.alpha_composite(img,card)
d=ImageDraw.Draw(img)
def stroke(xy,t,f,fill,sw=8,anchor="la"):
    d.text(xy,t,font=f,fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor=anchor)
stroke((50,70),"DELETED",imp(190),(255,70,70))
stroke((50,255),"80%",imp(300),(255,236,60),sw=10)
# strike on a "100%"
stroke((50,590),"of my portfolio",imp(58),(255,255,255),sw=6)
# weekend badge
d.rounded_rectangle([1000,34,1244,100],14,fill=(255,236,60),outline=(0,0,0),width=4)
d.text((1122,67),"1 WEEKEND",font=imp(40),fill=(14,16,24),anchor="mm")
# arrow from clutter to clean
d.text((690,440),"→",font=imp(120),fill=(60,255,160),anchor="mm",stroke_width=6,stroke_fill=(0,0,0))
img.convert("RGB").save("thumb.png")
