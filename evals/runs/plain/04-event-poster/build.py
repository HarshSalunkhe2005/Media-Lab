import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080*S,1350*S
F="C:/Windows/Fonts/"
def font(n,s): return ImageFont.truetype(F+n,int(s*S))
random.seed(7)
# background gradient
bg=Image.new("RGB",(W,H))
px=ImageDraw.Draw(bg)
top=(10,28,44); bot=(14,74,80)
for y in range(H):
    t=y/H; px.line([(0,y),(W,y)],fill=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
# glow behind umbrella
glow=Image.new("RGB",(W,H),(0,0,0)); g=ImageDraw.Draw(glow)
cx,cy=W//2,int(470*S)
g.ellipse([cx-420*S,cy-420*S,cx+420*S,cy+420*S],fill=(255,150,40))
glow=glow.filter(ImageFilter.GaussianBlur(160*S))
bg=Image.blend(bg,Image.composite(glow,bg,Image.new("L",(W,H),255)),0.0)
from PIL import ImageChops
bg=ImageChops.add(bg,glow.point(lambda v:int(v*0.35)))
# rain
rain=Image.new("RGBA",(W,H),(0,0,0,0)); r=ImageDraw.Draw(rain)
for _ in range(260):
    x=random.randint(-100*S,W); y=random.randint(0,H); l=random.randint(40,130)*S
    a=random.randint(30,90); w=random.choice([1,2,2,3])
    r.line([(x,y),(x-l*0.18,y+l)],fill=(190,230,235,a),width=w)
bg=Image.alpha_composite(bg.convert("RGBA"),rain)
d=ImageDraw.Draw(bg)
# umbrella
ux,uy=W//2,int(520*S); rx,ry=400*S,330*S
cols=[(255,196,46),(240,92,60)]
n=6; dark=(10,28,44)
def pt(a): return (ux+rx*math.cos(a), uy+ry*math.sin(a))
for i in range(n):
    a0=math.pi+math.pi*i/n; a1=math.pi+math.pi*(i+1)/n
    poly=[(ux,uy)]+[pt(a0+(a1-a0)*k/24) for k in range(25)]
    d.polygon(poly,fill=cols[i%2])
sw=2*rx/n
for i in range(n):
    x0=ux-rx+i*sw
    d.pieslice([x0,uy-sw*0.3,x0+sw,uy+sw*0.3],0,180,fill=cols[min(n-1,int((2*math.pi-math.acos(max(-1,min(1,(x0+sw/2-ux)/rx)))-math.pi)/(math.pi/n)))%2])
for i in range(1,n):
    a=math.pi+math.pi*i/n
    d.line([(ux,uy-ry*0.0),pt(a)],fill=dark,width=3*S)
d.line([(ux,uy-ry),(ux,uy-ry-34*S)],fill=(245,240,225),width=14*S)
hc=(245,240,225)
d.line([(ux,uy),(ux,uy+190*S)],fill=hc,width=16*S)
d.arc([ux-70*S,uy+130*S,ux,uy+250*S],0,180,fill=hc,width=16*S)
for rx2,ry2 in [(300,56),(210,38),(120,22)]:
    py=int(800*S)
    d.ellipse([W//2-rx2*S,py-ry2*S,W//2+rx2*S,py+ry2*S],outline=(190,230,235),width=3*S)
bg=bg.convert("RGB"); d=ImageDraw.Draw(bg)
def ctext(txt,y,f,fill,sp=0):
    if sp:
        ws=[d.textlength(c,font=f) for c in txt]; tw=sum(ws)+sp*S*(len(txt)-1)
        x=(W-tw)/2
        for c,w in zip(txt,ws): d.text((x,y*S),c,font=f,fill=fill); x+=w+sp*S
    else:
        d.text(((W-d.textlength(txt,font=f))/2,y*S),txt,font=f,fill=fill)
cream=(250,244,228); amber=(255,196,46)
ctext("COLLEGE MUSIC NIGHT  ·  OPEN AIR",70,font("bahnschrift.ttf",30),amber,sp=6)
# title with shadow
tf=font("impact.ttf",250)
for txt,y in (("MONSOON",840),("JAM",1010)):
    pass
# put title over bottom of umbrella handle area
def title(txt,y,f,sz_fill):
    x=(W-d.textlength(txt,font=f))/2
    d.text((x+8*S,y*S+8*S),txt,font=f,fill=(240,92,60))
    d.text((x,y*S),txt,font=f,fill=cream)
title("MONSOON",762,font("impact.ttf",215),0)
jf=font("impact.ttf",118)
jw=d.textlength("JAM ",font=jf); tw=jw+d.textlength("2026",font=jf); x=(W-tw)/2
d.text((x+6*S,975*S+6*S),"JAM",font=jf,fill=(240,92,60)); d.text((x,975*S),"JAM",font=jf,fill=cream)
d.text((x+jw,975*S),"2026",font=jf,fill=amber)

# bands
ctext("THE DAMP SOCKS   ·   KETTLE ROAD   ·   LOW TIDE RADIO",1150,font("bahnschrift.ttf",34),cream)
d.line([(120*S,1205*S),(W-120*S,1205*S)],fill=(190,230,235),width=2*S)
ctext("SAT 14 NOV   ·   6 PM   ·   OPEN AIR THEATRE",1228,font("bahnschrift.ttf",42),amber)
ctext("Entry free with college ID",1290,font("bahnschrift.ttf",32),cream)
bg=bg.resize((1080,1350),Image.LANCZOS)
bg.save("C:/Users/Harsh/Projects/Media-Lab/evals/runs/plain/04-event-poster/poster.png")
