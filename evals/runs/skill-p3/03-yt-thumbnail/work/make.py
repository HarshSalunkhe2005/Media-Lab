import random, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
random.seed(7)
FONTS = Path(r"C:/Users/Harsh/Projects/Media-Lab/plugins/media-lab/skills/media-lab/assets/fonts")
OUT = Path(__file__).resolve().parent.parent
S = 2
W, H = 1280*S, 720*S
BG=(14,16,22); YEL=(255,214,10); WHITE=(255,255,255); INK=(10,10,12)
def F(name, px): return ImageFont.truetype(str(FONTS/name), int(px*S))
AB="archivo-black-latin-400-normal.woff"; I8="inter-latin-800-normal.woff"; I6="inter-latin-600-normal.woff"
img = Image.new("RGB",(W,H),BG)
d = ImageDraw.Draw(img)
# flat right-hand stage panel
d.rectangle([640*S,0,W,H], fill=(24,28,38))
def rr(dr, box, r, **k): dr.rounded_rectangle([int(v*S) for v in box], int(r*S), **k)

# ---------- BEFORE: cluttered old portfolio (rotated, dimmed) ----------
bw, bh = 470, 420
lay = Image.new("RGBA",(bw*S,bh*S),(0,0,0,0)); b = ImageDraw.Draw(lay)
rr(b,(0,0,bw,bh),14,fill=(58,64,80))
b.rectangle([0,0,bw*S,36*S],fill=(40,44,56))
for i,c in enumerate([(200,80,80),(210,170,70),(90,170,100)]):
    b.ellipse([(14+i*18)*S,12*S,(26+i*18)*S,24*S],fill=c)
# crowded nav
x=12
for i in range(9):
    w=random.randint(36,50); rr(b,(x,46,x+w,60),4,fill=random.choice([(120,130,160),(150,110,130),(110,150,140)])); x+=w+6
# hero banner + marquee
rr(b,(12,70,bw-12,130),6,fill=(100,70,140)); 
for i in range(4): b.rectangle([(24+i*100)*S,84*S,(100+i*100)*S,92*S],fill=(200,180,230))
b.rectangle([24*S,102*S,(bw-60)*S,108*S],fill=(180,150,210))
# dense grid of project cards
cols=random.sample([(190,100,90),(90,150,190),(190,170,80),(100,180,120),(170,100,170),(220,130,60)],6)
for r in range(3):
    for c in range(6):
        x0=12+c*76; y0=142+r*62
        rr(b,(x0,y0,x0+68,y0+54),5,fill=cols[(r+c)%6])
        b.rectangle([(x0+6)*S,(y0+38)*S,(x0+50)*S,(y0+43)*S],fill=(255,255,255))
# skills bars + widgets + footer clutter
for i in range(6):
    b.rectangle([12*S,(340+i*10)*S,(12+random.randint(90,230))*S,(346+i*10)*S],fill=(130,140,170))
for i in range(5):
    rr(b,(300+i*34,336,328+i*34,364),14,fill=random.choice([(220,90,90),(90,200,160),(230,190,70)]))
rr(b,(300,372,bw-12,408),6,fill=(90,100,125))
lay = lay.rotate(5, resample=Image.BICUBIC, expand=True)
lay = lay.filter(ImageFilter.GaussianBlur(0.8*S))
# dim
a=lay.getchannel("A"); dimc=Image.new("RGBA",lay.size,(14,16,22,255)); lay=Image.composite(Image.blend(lay,dimc,0.22),lay,a)
lay.putalpha(a)
img.paste(lay,(int(672*S),int(110*S)),lay)

# ---------- AFTER: clean phone ----------
px0,py0,px1,py1 = 905,55,1245,790
sh = Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([(px0-6)*S,(py0+10)*S,(px1+14)*S,(py1+14)*S],48*S,fill=(0,0,0,150))
sh = sh.filter(ImageFilter.GaussianBlur(14*S)); img.paste(sh,(0,0),sh); d=ImageDraw.Draw(img)
rr(d,(px0,py0,px1,py1),44,fill=(8,8,10))
rr(d,(px0+10,py0+10,px1-10,py1-10),36,fill=(250,250,247))
rr(d,((px0+px1)/2-36,py0+22,(px0+px1)/2+36,py0+38),8,fill=(8,8,10))
tx=px0+34
d.text((tx*S,(py0+92)*S),"Alex",font=F(AB,66),fill=INK)
d.text((tx*S,(py0+158)*S),"Rivera",font=F(AB,66),fill=INK)
d.text((tx*S,(py0+250)*S),"I build fast, simple",font=F(I6,25),fill=(60,62,70))
d.text((tx*S,(py0+284)*S),"web apps.",font=F(I6,25),fill=(60,62,70))
rr(d,(tx,py0+350,px1-34,py0+426),20,fill=(20,70,255))
bt="See my work"; f=F(I8,30); tw=d.textlength(bt,font=f)/S
d.text(((tx+(px1-34-tx)/2-tw/2)*S,(py0+370)*S),bt,font=f,fill=WHITE)
# one clean project card, bleeding off bottom
rr(d,(tx,py0+470,px1-34,py0+760),20,fill=(235,236,242))
rr(d,(tx+14,py0+484,px1-48,py0+600),12,fill=(255,214,10))

# ---------- arrow before -> after ----------
ax,ay=770,590
d.polygon([(ax*S,(ay-26)*S),((ax+46)*S,(ay-26)*S),((ax+46)*S,(ay-48)*S),((ax+96)*S,ay*S),((ax+46)*S,(ay+48)*S),((ax+46)*S,(ay+26)*S),(ax*S,(ay+26)*S)],fill=YEL,outline=INK,width=6*S)

# ---------- headline ----------
def fit(text,fname,target_w):
    lo,hi=20,600
    for _ in range(20):
        m=(lo+hi)/2
        w=d.textlength(text,font=F(fname,m))/S
        lo,hi=(m,hi) if w<target_w else (lo,m)
    return lo
def cap(text,font):
    bb=d.textbbox((0,0),text,font=font,anchor="ls"); return -bb[1]/S, bb
meas={}
def headline(text,y_top,target_w,x=48,fill=YEL,key=None):
    size=fit(text,AB,target_w); font=F(AB,size)
    bb=d.textbbox((0,0),text,font=font,anchor="ls")
    h=-bb[1]/S; wpx=(bb[2]-bb[0])/S
    base=y_top+h
    d.text((x*S,base*S),text,font=font,fill=fill,anchor="ls",stroke_width=7*S,stroke_fill=INK)
    meas[key]=dict(width_px=round(wpx),cap_height_px=round(h),size=round(size))
    return base
b1=headline("DELETED",36,694,key="DELETED")
b2=headline("80%",b1+30,694,key="80%",fill=WHITE)
f=F(I8,56); lab="OF MY PORTFOLIO"
d.text((50*S,(b2+20)*S),lab,font=f,fill=WHITE,anchor="lt",stroke_width=5*S,stroke_fill=INK)
labw=d.textlength(lab,font=f)/S
meas["label"]=dict(width_px=round(labw),bottom=round(b2+20+56))
# badge
bf=F(AB,48); bt="ONE WEEKEND"; bw_=d.textlength(bt,font=bf)/S
rr(d,(48,566,48+bw_+56,566+84),16,fill=YEL,outline=INK,width=6*S)
d.text(((48+28)*S,(566+42)*S),bt,font=bf,fill=INK,anchor="lm")
meas["badge"]=dict(box=[48,566,round(48+bw_+56),650])
final=img.resize((1280,720),Image.LANCZOS)
final.save(OUT/"thumb.png")
(OUT/"work"/"measure.json").write_text(json.dumps(meas,indent=1))
print(json.dumps(meas))
