from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math
W,H=1080,1350
F="C:/Windows/Fonts/"
bg_top=(24,38,36); bg_bot=(14,24,24)
img=Image.new("RGB",(W,H))
px=img.load()
for y in range(H):
    t=y/H
    c=tuple(int(bg_top[i]*(1-t)+bg_bot[i]*t) for i in range(3))
    for x in range(W): px[x,y]=c
# soft glow near the horizon line
glow=Image.new("L",(W,H),0); g=ImageDraw.Draw(glow)
g.ellipse((140,820,940,1180),fill=70)
glow=glow.filter(ImageFilter.GaussianBlur(120))
img=Image.composite(Image.new("RGB",(W,H),(70,92,80)),img,glow)
# grain
random.seed(5)
n=Image.effect_noise((W,H),14).convert("L")
img=Image.blend(img,Image.merge("RGB",(n,n,n)),0.04)
d=ImageDraw.Draw(img)
cream=(236,226,205); dim=(168,160,140); accent=(214,170,110)
big=ImageFont.truetype(F+"georgiai.ttf",68)
small=ImageFont.truetype(F+"georgia.ttf",26)
lines=["We were never lost,","only early for a place","that had not built itself yet."]
lh=104
total=lh*3
y0=(H-total)//2-70
# top mark
d.line((W//2-36,150,W//2+36,150),fill=accent,width=2)
for i,l in enumerate(lines):
    w=d.textlength(l,font=big)
    d.text(((W-w)/2,y0+i*lh),l,font=big,fill=cream)
# horizon line + dot ("place not built yet")
yy=y0+total+70
d.line((W//2-120,yy,W//2+120,yy),fill=accent,width=2)
d.ellipse((W//2-6,yy-6,W//2+6,yy+6),fill=accent)
# credit
cr="— from a notebook"
sp=3
cw=sum(d.textlength(ch,font=small)+sp for ch in cr)-sp
x=(W-cw)/2; cy=yy+60
for ch in cr:
    d.text((x,cy),ch,font=small,fill=dim); x+=d.textlength(ch,font=small)+sp
img.save("quote.png")
print(img.size)
