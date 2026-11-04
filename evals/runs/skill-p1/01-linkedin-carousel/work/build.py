from PIL import Image, ImageDraw, ImageFont
import os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, M = 1080, 1350, 80
PAPER, INK, TAN, GREEN = (244,239,230), (20,32,26), (201,183,150), (31,157,107)
MUTED_ON_PAPER, MUTED_ON_INK = (96,104,98), (170,180,172)
FB, FS = "C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/seguisb.ttf"
FR = "C:/Windows/Fonts/segoeui.ttf"
def f(size, w="b"): return ImageFont.truetype({"b":FB,"s":FS,"r":FR}[w], size)
def blend(a,b,t): return tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))
def tw(d,t,font): return d.textlength(t,font=font)
def text(d,xy,t,font,fill,anchor="la"): d.text(xy,t,font=font,fill=fill,anchor=anchor)
def wrap(d,t,font,maxw):
    lines,cur=[],""
    for w in t.split():
        c=(cur+" "+w).strip()
        if tw(d,c,font)<=maxw: cur=c
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def para(d,x,y,t,font,fill,maxw,lh):
    for l in wrap(d,t,font,maxw): text(d,(x,y),l,font,fill); y+=lh
    return y
def rr(d,box,r,fill,outline=None,width=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)

def chrome(d,n,dark):
    fg = PAPER if dark else INK
    rr(d,(M,64,M+44,108),12,GREEN)
    text(d,(M+22,86),"L",f(32),PAPER,"mm")
    text(d,(M+60,86),"Ledgerly",f(38),fg,"lm")
    text(d,(W-M,86),f"{n}/6",f(36,"s"),MUTED_ON_INK if dark else MUTED_ON_PAPER,"rm")
    # progress ticks
    for i in range(6):
        x=M+i*(920//6)
        col = GREEN if i<n else blend(PAPER if dark else INK, INK if dark else PAPER, 0.75)
        d.rounded_rectangle((x,1262,x+140,1270),4,fill=col)
    if n<6: text(d,(W-M,1300),"Swipe  →",f(36,"s"),MUTED_ON_INK if dark else MUTED_ON_PAPER,"ra")
    text(d,(M,1300),"50/30/20 for first-years",f(36,"s"),MUTED_ON_INK if dark else MUTED_ON_PAPER,"la")

COLS = {"n":INK,"w":TAN,"s":GREEN}
def sliced_bar(d,x,y,w,h,active=None,bg=PAPER,labels=False,big=False):
    gap=10; usable=w-2*gap; xs=x
    for k,(key,p) in enumerate((("n",50),("w",30),("s",20))):
        bw=int(usable*p/100); col=COLS[key]
        if key=="n" and bg==INK: col=(78,98,88)
        if active and active!=key: col=blend(col,bg,0.78)
        rr(d,(xs,y,xs+bw,y+h),22,col)
        if labels:
            fc = PAPER if key in "ns" else INK
            if active and active!=key: fc=blend(fc,bg,0.6)
            text(d,(xs+bw//2,y+h//2-(20 if big else 0)),str(p),f(150 if big else 60),fc,"mm")
            if big: text(d,(xs+bw//2,y+h//2+95),{"n":"Needs","w":"Wants","s":"Savings"}[key],f(44,"s"),fc,"mm")
        xs+=bw+gap

def phone(d,x,y,w,h,bg):
    rr(d,(x,y,x+w,y+h),54,INK,outline=(60,72,66),width=6)
    sx,sy=x+18,y+18; sw,sh=w-36,h-36
    rr(d,(sx,sy,sx+sw,sy+sh),40,PAPER)
    text(d,(sx+30,sy+44),"Ledgerly",f(34),INK,"lm")
    text(d,(sx+30,sy+110),"This month",f(30,"s"),MUTED_ON_PAPER,"lm")
    text(d,(sx+30,sy+170),"₹10,000",f(76),INK,"lm")
    rows=[("Needs","₹3,800 of ₹5,000",.76,INK),("Wants","₹2,100 of ₹3,000",.70,TAN),("Savings","₹2,000 of ₹2,000",1.0,GREEN)]
    yy=sy+250
    for name,amt,fr,c in rows:
        text(d,(sx+30,yy),name,f(32),INK,"lm"); text(d,(sx+sw-30,yy),amt,f(28,"s"),MUTED_ON_PAPER,"rm")
        rr(d,(sx+30,yy+30,sx+sw-30,yy+52),11,blend(c,PAPER,0.8))
        rr(d,(sx+30,yy+30,sx+30+int((sw-60)*fr),yy+52),11,c)
        yy+=108

def new(dark): 
    im=Image.new("RGB",(W,H),INK if dark else PAPER); return im,ImageDraw.Draw(im)

slides=[]
# 1
im,d=new(True); chrome(d,1,True)
y=190
for l in ["Your allowance","is gone by","the 18th."]:
    text(d,(M,y),l,f(112),PAPER,"la"); y+=124
text(d,(M,y+10),"3 numbers fix it.",f(112),GREEN,"la")
para(d,M,y+160,"The 50/30/20 rule in 6 slides, for first-years.",f(44,"s"),MUTED_ON_INK,920,58)
sliced_bar(d,M,880,920,330,bg=INK,labels=True,big=True)
slides.append(im)
# 2
im,d=new(False); chrome(d,2,False)
para(d,M,170,"Split it before you spend it.",f(88),INK,920,100)
phone(d,M,420,500,800,PAPER)
cards=[("50%","Needs","Rent, mess, transport",INK,PAPER),("30%","Wants","Fun, food outside, OTT",TAN,INK),("20%","Savings","Future you",GREEN,PAPER)]
cy=420
for p,n,s,c,fc in cards:
    rr(d,(630,cy,W-M,cy+250),30,c)
    text(d,(660,cy+24),p,f(96),fc,"la"); text(d,(660,cy+134),n,f(46),fc,"la")
    text(d,(660,cy+192),s,f(30,"s"),blend(fc,c,0.25),"la")
    cy+=275
text(d,(W-M,1235),"Demo data: ₹10,000 allowance",f(28,"s"),MUTED_ON_PAPER,"rs") if False else None
slides.append(im)

def bucket(n,pct,name,amt,headline,rows,tip,key):
    im,d=new(False); chrome(d,n,False)
    sliced_bar(d,M,160,920,64,active=key,bg=PAPER)
    text(d,(M,258),headline,f(66),INK,"la")
    col=COLS[key]
    text(d,(M,350),pct,f(230),col if key!="w" else blend(TAN,INK,0.35),"la")
    text(d,(W-M,470),amt,f(110),INK,"ra"); text(d,(W-M,600),"a month (demo)",f(34,"s"),MUTED_ON_PAPER,"ra")
    y=660
    for r,a in rows:
        d.line((M,y,W-M,y),fill=blend(INK,PAPER,0.82),width=3)
        text(d,(M,y+44),r,f(44,"s"),INK,"lm"); text(d,(W-M,y+44),a,f(44),INK,"rm"); y+=88
    d.line((M,y,W-M,y),fill=blend(INK,PAPER,0.82),width=3)
    rr(d,(M,1060,W-M,1215),26,blend(col,PAPER,0.82))
    para(d,M+34,1085,tip,f(40,"s"),INK,850,50)
    return im
slides.append(bucket(3,"50%","Needs","₹5,000","Needs: what you can't skip",[("Rent / PG share","₹2,500"),("Mess & groceries","₹1,500"),("Bus / metro pass","₹600"),("Phone recharge","₹400")],"If needs go past 50%, find a cheaper room or mess plan first.","n"))
slides.append(bucket(4,"30%","Wants","₹3,000","Wants: the fun part",[("Food delivery","₹900"),("Movies & outings","₹900"),("OTT & games","₹600"),("Clothes & gadgets","₹600")],"Cap it, don't cut it. A budget with no fun gets dropped by week 3.","w"))
# 5 savings
im=bucket(5,"20%","Savings","₹2,000","Savings: pay future you first",[],"Move it the day money lands, before you can spend it.","s")
d=ImageDraw.Draw(im)
d.rectangle((M,640,W-M,1050),fill=PAPER)
base=1040; bw=60; gap=(920-12*bw)//11
for i in range(12):
    hgt=int(40+ (i+1)*(330/12)*1.0)
    x=M+i*(bw+gap); last=i==11
    rr(d,(x,base-hgt,x+bw,base),10,GREEN if last else blend(GREEN,PAPER,0.55))
text(d,(M,650),"₹2,000 × 12 months =",f(40,"s"),MUTED_ON_PAPER,"la")
text(d,(M,694),"₹24,000",f(120),INK,"la")
slides.append(im)
# 6
im,d=new(True); chrome(d,6,True)
text(d,(M,170),"Try it this week",f(100),PAPER,"la")
steps=["Write down this month's money","Multiply it by 0.5, 0.3 and 0.2","Track the 3 buckets in Ledgerly"]
y=345
for i,s in enumerate(steps,1):
    d.ellipse((M,y,M+76,y+76),fill=GREEN); text(d,(M+38,y+38),str(i),f(44),PAPER,"mm")
    text(d,(M+110,y+36),s,f(42,"s"),PAPER,"lm"); y+=118
phone(d,520,700,480,760,INK)
text(d,(M,740),"Save this",f(88),GREEN,"la")
text(d,(M,840),"for month-end.",f(54),PAPER,"la")
para(d,M,930,"Send it to the friend who's broke by the 18th.",f(40,"s"),MUTED_ON_INK,400,52)
text(d,(M,1190),"Demo numbers, not real money",f(28,"s"),MUTED_ON_INK,"la")
slides.append(im)

for i,s in enumerate(slides,1): s.save(f"{OUT}/slide-{i:02d}.png")
slides[0].save(f"{OUT}/carousel.pdf",save_all=True,append_images=slides[1:],resolution=72.0)
print("ok")
