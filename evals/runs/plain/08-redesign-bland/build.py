import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F="C:/Windows/Fonts/"
def font(n,s): return ImageFont.truetype(F+n,int(s*S))
BG=(10,14,30); LIME=(198,255,61); CY=(56,189,248); WH=(245,247,252); MUT=(150,160,185)
img=Image.new("RGB",(W*S,H*S),BG)
# glow
g=Image.new("RGB",(W*S,H*S),BG); gd=ImageDraw.Draw(g)
gd.ellipse([520*S,-200*S,1300*S,580*S],fill=(30,60,120))
gd.ellipse([-300*S,900*S,500*S,1600*S],fill=(40,70,20))
g=g.filter(ImageFilter.GaussianBlur(160*S)); img=Image.blend(img,g,0.8)
# scatter layer
random.seed(7)
L=Image.new("RGBA",(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(L)
for gx in range(0,W+1,60):
    d.line([gx*S,0,gx*S,H*S],fill=(255,255,255,10),width=S)
for gy in range(0,H+1,60):
    d.line([0,gy*S,W*S,gy*S],fill=(255,255,255,10),width=S)
for i in range(140):
    t=random.random()
    x=60+t*960; y=1000-t*760+random.gauss(0,70)
    r=random.choice([4,5,6,8])
    c=random.choice([CY,CY,LIME,WH])
    d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=c+(95,))
pts=[(60+t*960,1000-t*760) for t in [i/40 for i in range(41)]]
d.line([(x*S,y*S) for x,y in pts],fill=LIME+(150,),width=3*S)
img=Image.alpha_composite(img.convert("RGBA"),L)
d=ImageDraw.Draw(img)
def T(xy,s,f,fill,anchor="la"): d.text((xy[0]*S,xy[1]*S),s,font=f,fill=fill,anchor=anchor)
# top bar: logo ring + name
cx,cy=96,92
d.ellipse([(cx-26)*S,(cy-26)*S,(cx+26)*S,(cy+26)*S],outline=LIME,width=5*S)
for a,r in [(40,5),(160,5),(280,5)]:
    px=cx+26*math.cos(math.radians(a)); py=cy+26*math.sin(math.radians(a))
    d.ellipse([(px-r-1)*S,(py-r-1)*S,(px+r+1)*S,(py+r+1)*S],fill=CY)
T((140,92),"DATA CIRCLE",font("bahnschrift.ttf",34),WH,"lm")
pf=font("arialbd.ttf",28); tw=d.textlength("WEBINAR",font=pf)/S
px1=W-70; px0=px1-tw-56
d.rounded_rectangle([px0*S,62*S,px1*S,122*S],radius=30*S,fill=LIME)
T(((px0+px1)/2,92),"WEBINAR",pf,BG,"mm")
# headline
T((64,262),"INTRO TO",font("impact.ttf",120),WH,"ls")
T((58,502),"DATA",font("impact.ttf",300),LIME,"ls")
T((58,762),"SCIENCE",font("impact.ttf",250),WH,"ls")
# date card
d.rounded_rectangle([70*S,830*S,W*S-70*S,1075*S],radius=36*S,fill=(255,255,255,255))
d.rounded_rectangle([70*S,830*S,W*S-70*S,1075*S],radius=36*S,fill=WH)
T((110,868),"DATE",font("bahnschrift.ttf",28),(90,100,125))
T((108,1050),"20 NOV",font("impact.ttf",150),BG,"ls")
d.line([640*S,870*S,640*S,1040*S],fill=(200,205,220),width=3*S)
T((700,868),"TIME",font("bahnschrift.ttf",28),(90,100,125))
T((700,1050),"5 PM",font("impact.ttf",150),BG,"ls")
# CTA
d.rounded_rectangle([70*S,1110*S,W*S-70*S,1250*S],radius=70*S,fill=LIME)
T((140,1180),"Register now!",font("arialbd.ttf",62),BG,"lm")
ax=W-150
d.ellipse([(ax-42)*S,1138*S,(ax+42)*S,1222*S],fill=BG)
d.line([(ax-18)*S,1180*S,(ax+16)*S,1180*S],fill=LIME,width=6*S)
d.line([(ax+2)*S,1164*S,(ax+18)*S,1180*S,(ax+2)*S,1196*S],fill=LIME,width=6*S,joint="curve")
img=img.convert("RGB").resize((W,H),Image.LANCZOS)
img.save("C:/Users/Harsh/Projects/Media-Lab/evals/runs/plain/08-redesign-bland/redesign.png")
