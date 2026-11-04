import asyncio, random, math, subprocess, json, os
import edge_tts
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
TEXT=("Your phone isn't dead. It's just cold. "
"Inside, lithium ions swim through a liquid. In the cold, that liquid turns thick, like syrup. "
"The ions slow down, the voltage sags, and your phone shows empty at forty percent. "
"Warm it up, and the charge comes right back. "
"So keep it in an inner pocket. Follow Small Physics for more.")
async def tts():
    c=edge_tts.Communicate(TEXT,"en-US-AndrewNeural",rate="+0%",boundary="WordBoundary")
    words=[]
    with open("voice.mp3","wb") as f:
        async for ch in c.stream():
            if ch["type"]=="audio": f.write(ch["data"])
            elif ch["type"]=="WordBoundary":
                words.append((ch["text"],ch["offset"]/1e7,(ch["offset"]+ch["duration"])/1e7))
    json.dump(words,open("words.json","w"))
import os
if not os.path.exists("words.json"): asyncio.run(tts())
words=json.load(open("words.json"))
toks=TEXT.split()
assert len(toks)==len(words),(len(toks),len(words))
words=[(tk,a,b) for tk,(_,a,b) in zip(toks,words)]
dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voice.mp3"]))
T=dur+0.6; FPS=30; N=int(T*FPS); print("dur",dur,"words",len(words))
W,H=1080,1920
F=lambda s:ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",s)
fc,fb,fs=F(78),F(120),F(46)
# chunks of <=3 words, break at punctuation
chunks=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or w[0][-1] in ".,": chunks.append(cur);cur=[]
if cur:chunks.append(cur)
# background gradient
bg=Image.new("RGB",(W,H));d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=(int(10+20*t),int(24+40*t),int(52+60*t)))
random.seed(3)
snow=[(random.random()*W,random.random()*H,random.uniform(40,140),random.uniform(2,6)) for _ in range(70)]
ions=[(random.uniform(0,1),random.uniform(0,1),random.uniform(0,6.28)) for _ in range(26)]
def lerp(a,b,t):return a+(b-a)*t
def cold(t): # 0 warm .. 1 cold ; warm-up near end
    wu=words[-12][1]-0.3 if len(words)>12 else T
    ws=[w for w in words if w[0].startswith("Warm")][0][1]
    if t<0.8: return 0.0 if t<0.0 else min(1,t/2.5)
    return 1.0 if t<ws else max(0,1-(t-ws)/1.2)
ws=[w for w in words if w[0].startswith("Warm")][0][1]
cs=[w for w in words if w[0].startswith("cold")][0][1]
def frame(i):
    t=i/FPS; im=bg.copy(); d=ImageDraw.Draw(im,"RGBA")
    c=1.0 if cs<t<ws else (min(1,t/2.0) if t<=cs else max(0,1-(t-ws)/1.2))
    thick=ws-6<t<ws
    # snow
    for x,y,s,r in snow:
        yy=(y+t*s*(0.4+c))%H; xx=x+math.sin(t+y)*20
        d.ellipse([xx-r,yy-r,xx+r,yy+r],fill=(235,245,255,int(70+130*c)))
    # title tag
    d.text((W//2,150),"SMALL PHYSICS",font=fs,fill=(150,200,240),anchor="mm")
    # battery
    bx,by,bw,bh=290,330,500,720
    d.rounded_rectangle([bx+170,by-45,bx+330,by],20,fill=(220,230,240))
    d.rounded_rectangle([bx,by,bx+bw,by+bh],60,outline=(220,230,240),width=14,fill=(8,16,34,180))
    pct=lerp(100,40,min(1,t/ (cs+1.5))) if t<ws else lerp(100,40,1)
    if t>=ws: pct=lerp(40,88,min(1,(t-ws)/1.5))
    shown=pct if t>=1 else 100
    col=(int(lerp(80,255,c)),int(lerp(220,90,c)),int(lerp(120,70,c)))
    fh=(bh-60)*shown/100
    d.rounded_rectangle([bx+30,by+bh-30-fh,bx+bw-30,by+bh-30],35,fill=col+(255,))
    # ion bath
    top=by+bh+70
    d.rounded_rectangle([140,top,940,top+250],40,fill=(30,70,120,150),outline=(120,180,230,200),width=4)
    sp=lerp(1.0,0.12,c); 
    for k,(a,b,ph) in enumerate(ions):
        ph2=ph+t*sp*3
        x=140+60+(a*680+math.sin(ph2)*50)%680; y=top+40+b*170+math.cos(ph2*1.3)*25
        d.ellipse([x-14,y-14,x+14,y+14],fill=(255,210,90) if not thick else (150,200,255))
    d.text((W//2,top+285),"lithium ions in liquid" if not thick else "thick liquid = slow ions",font=fs,fill=(190,215,240),anchor="mm")
    # percent
    d.text((W//2,by+bh//2),f"{int(shown)}%",font=fb,fill=(255,255,255),anchor="mm")
    # captions
    cur=None
    for ch in chunks:
        if ch[0][1]-0.05<=t<ch[-1][2]+0.25: cur=ch
    if cur:
        txt=" ".join(w[0] for w in cur).upper()
        wids=[d.textlength(w[0].upper()+" ",font=fc) for w in cur]
        tw=sum(wids); x=W/2-tw/2; y=1640
        d.rounded_rectangle([x-30,y-60,x+tw+30,y+60],30,fill=(0,0,0,170))
        for w,wd in zip(cur,wids):
            active=w[1]-0.03<=t
            d.text((x,y),w[0].upper(),font=fc,fill=(255,224,70) if (w[1]-0.03<=t<w[2]+0.05) else (255,255,255),anchor="lm")
            x+=wd
    return im
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","voice.mp3",
 "-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-c:a","aac","-b:a","160k","-af","apad","-t",f"{T:.2f}","short.mp4"],stdin=subprocess.PIPE)
saves={int(1*FPS):"f1",N//2:"f2",N-FPS:"f3"}
for i in range(N):
    im=frame(i); p.stdin.write(im.tobytes())
    if i in saves: im.save(f"frames/{saves[i]}.jpg",quality=90)
p.stdin.close();p.wait()
