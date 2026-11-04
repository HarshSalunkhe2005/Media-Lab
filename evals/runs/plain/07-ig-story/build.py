from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math
W,H=1080,1920; S=2
F="C:/Windows/Fonts/"
CREAM=(244,233,215); ESP=(52,32,24); TERRA=(214,88,52); MILK=(240,222,190)
COFFEE=(92,52,32); COFFEE2=(140,84,52); BLUE=(70,100,112); SAND=(232,216,190)
def font(n,s): return ImageFont.truetype(F+n,s*S)
img=Image.new("RGB",(W*S,H*S),CREAM); d=ImageDraw.Draw(img)
def R(b): return [v*S for v in b]
def text(xy,t,f,fill,anchor="la",sp=0):
    if sp:
        w=sum(d.textlength(c,font=f) for c in t)+sp*S*(len(t)-1)
        x,y=xy[0]*S,xy[1]*S
        if anchor[0]=="m": x-=w/2
        for c in t:
            d.text((x,y),c,font=f,fill=fill,anchor="l"+anchor[1]); x+=d.textlength(c,font=f)+sp*S
    else: d.text((xy[0]*S,xy[1]*S),t,font=f,fill=fill,anchor=anchor)
# paper grain
random.seed(3)
for _ in range(9000):
    x,y=random.randrange(W*S),random.randrange(H*S); c=random.randint(-9,0)
    d.point((x,y),fill=(CREAM[0]+c,CREAM[1]+c,CREAM[2]+c))
# big terracotta arch behind glasses
d.pieslice(R((110,630,970,1490)),180,360,fill=TERRA)
d.rectangle(R((110,1060,970,1085)),fill=TERRA)
d.rounded_rectangle(R((110,1060,970,1115)),radius=44*S,fill=TERRA)
# wordmark with three shelves icon (safe zone starts ~250)
d.ellipse(R((96,288,120,312)),fill=TERRA)
text((140,300),"THIRD SHELF CAFÉ",font("georgiab.ttf",32),ESP,"lm",sp=5)
# headline
text((540,405),"Two",font("georgiab.ttf",140),ESP,"mm")
text((540,522),"for one.",font("georgiai.ttf",140),TERRA,"mm")
# glasses
def glass(cx,base,wt,wb,h,tilt=0):
    top=base-h
    L=Image.new("RGBA",(W*S,H*S),(0,0,0,0)); g=ImageDraw.Draw(L)
    poly=[((cx-wt/2)*S,top*S),((cx+wt/2)*S,top*S),((cx+wb/2)*S,base*S),((cx-wb/2)*S,base*S)]
    mask=Image.new("L",L.size,0); ImageDraw.Draw(mask).polygon(poly,fill=255)
    fill=Image.new("RGBA",L.size,(0,0,0,0)); f=ImageDraw.Draw(fill)
    # layers: foam/milk top, coffee body
    liq=top+h*0.10
    f.rectangle([0,liq*S,W*S,base*S],fill=COFFEE+(255,))
    f.rectangle([0,(liq+h*0.30)*S,W*S,(liq+h*0.62)*S],fill=COFFEE2+(255,))
    f.rectangle([0,(liq+h*0.22)*S,W*S,(liq+h*0.36)*S],fill=MILK+(255,))
    # blend bands softly
    fill=fill.filter(ImageFilter.GaussianBlur(10*S))
    base_fill=Image.new("RGBA",L.size,(255,255,255,70)); 
    L.paste(base_fill,(0,0),mask)
    L.paste(fill,(0,0),mask)
    # ice cubes
    rnd=random.Random(int(cx))
    for k in range(7):
        ix=cx+rnd.uniform(-wt*0.34,wt*0.34); iy=liq+h*rnd.uniform(0.05,0.55); s=rnd.uniform(52,70); a=rnd.uniform(-25,25)
        cube=Image.new("RGBA",(int(s*S*1.6),int(s*S*1.6)),(0,0,0,0)); cd=ImageDraw.Draw(cube)
        o=int(s*S*0.3); cd.rounded_rectangle([o,o,o+s*S,o+s*S],radius=12*S,fill=(255,255,255,105),outline=(255,255,255,190),width=3*S)
        cd.line([o+12*S,o+14*S,o+s*S*0.5,o+14*S],fill=(255,255,255,200),width=4*S)
        cube=cube.rotate(a,resample=Image.BICUBIC)
        tmp=Image.new("RGBA",L.size,(0,0,0,0)); tmp.paste(cube,(int(ix*S-cube.width/2),int(iy*S-cube.height/2)))
        a_=tmp.split()[3]; a_=Image.composite(a_,Image.new("L",L.size,0),mask)
        tmp.putalpha(a_); L=Image.alpha_composite(L,tmp)
    g=ImageDraw.Draw(L)
    g.polygon(poly,outline=(255,255,255,235),width=7*S)
    # highlight streak
    g.line([((cx-wt/2+34)*S,(top+26)*S),((cx-wb/2+44)*S,(base-60)*S)],fill=(255,255,255,170),width=10*S)
    # straw
    sx=cx+wt*0.12
    g.line([(sx*S,(top-70)*S),((sx-wt*0.10)*S,(base-40)*S)],fill=TERRA if False else (245,240,228,255),width=20*S)
    for yy in range(int(top-50),int(base-60),34):
        t=(yy-(top-70))/((base-40)-(top-70)); xx=sx-wt*0.10*t
        g.line([((xx-10)*S,yy*S),((xx+10)*S,(yy+14)*S)],fill=(214,88,52,255),width=7*S)
    # rim ellipse
    g.ellipse([(cx-wt/2)*S,(top-9)*S,(cx+wt/2)*S,(top+9)*S],outline=(255,255,255,235),width=5*S)
    # shadow
    sh=Image.new("RGBA",L.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse([(cx-wb/2-20)*S,(base-8)*S,(cx+wb/2+30)*S,(base+26)*S],fill=(52,32,24,90))
    sh=sh.filter(ImageFilter.GaussianBlur(8*S))
    return sh,L
global_img=img
for cx,base,wt,wb,h in ((365,1065,300,230,400),(715,1065,300,230,400)):
    sh,L=glass(cx,base,wt,wb,h)
    global_img=Image.alpha_composite(global_img.convert("RGBA"),sh)
    global_img=Image.alpha_composite(global_img,L)
img=global_img.convert("RGB"); d=ImageDraw.Draw(img)
# details pill
d.rounded_rectangle(R((120,1160,960,1260)),radius=50*S,fill=ESP)
text((540,1210),"THIS FRIDAY  ·  3–6 PM",font("georgiab.ttf",46),CREAM,"mm",sp=3)
text((540,1305),"Cold coffee, buy one get one free.",font("georgiai.ttf",34),ESP,"mm")
# poll zone: intentionally empty soft band (poll sticker goes ~y1470-1760)
# footer (kept above bottom safe zone ~y1580 not needed): leave blank
img=img.resize((W,H),Image.LANCZOS)
img.save("story.png")
