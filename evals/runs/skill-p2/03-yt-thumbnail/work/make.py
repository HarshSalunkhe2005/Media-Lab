from PIL import Image, ImageDraw, ImageFont
import random
W,H=1280,720
F=lambda s:ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf",s)
im=Image.new("RGB",(W,H),(17,20,28)); d=ImageDraw.Draw(im)
def mock(x,y,w,h,bg):
    d.rounded_rectangle((x,y,x+w,y+h),16,fill=bg)
    d.rounded_rectangle((x,y,x+w,y+34),16,fill=(40,46,60)); d.rectangle((x,y+20,x+w,y+34),fill=(40,46,60))
    for i in range(3): d.ellipse((x+14+i*20,y+11,x+24+i*20,y+21),fill=(120,126,140))
# left: cluttered
lx,ly,lw,lh=40,200,560,430
mock(lx,ly,lw,lh,(30,34,46))
random.seed(3)
cols=[(90,98,120),(100,90,110),(84,104,112),(110,100,90)]
keep={0,6,13,19}
for i in range(20):
    r,c=divmod(i,5); cx=lx+20+c*107; cy=ly+54+r*93
    col=(70,76,92) if i not in keep else (255,196,61)
    d.rounded_rectangle((cx,cy,cx+98,cy+82),8,fill=col if i in keep else random.choice(cols))
    if i not in keep:
        d.line((cx+10,cy+10,cx+88,cy+72),fill=(235,70,70),width=6)
        d.line((cx+88,cy+10,cx+10,cy+72),fill=(235,70,70),width=6)
# arrow
d.polygon([(625,385),(625,445),(655,445),(655,470),(700,415),(655,360),(655,385)],fill=(255,255,255))
# right: clean
rx=720
mock(rx,ly,520,lh,(244,246,250))
d.text((rx+30,ly+52),"MY WORK",font=F(26),fill=(30,34,46))
cc=[(255,196,61),(61,190,255),(120,220,140),(255,120,160)]
for i in range(4):
    r,c=divmod(i,2); cx=rx+30+c*242; cy=ly+100+r*160
    d.rounded_rectangle((cx,cy,cx+226,cy+146),14,fill=cc[i])
# headline
t="DELETED 80%"; f=F(120); tw=d.textlength(t,font=f)
x=(W-tw)/2
for dx,dy in [(-3,0),(3,0),(0,3),(0,-3)]: d.text((x+dx,25+dy),t,font=f,fill=(0,0,0))
d.text((x,25),t,font=f,fill=(255,255,255))
d.text((x+d.textlength("DELETED ",font=f),25),"80%",font=f,fill=(255,196,61))
im.save("../thumb.png")
