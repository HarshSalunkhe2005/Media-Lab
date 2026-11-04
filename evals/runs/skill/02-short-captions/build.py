from PIL import Image, ImageDraw, ImageFilter
import random, math
W,H=1080,1920
random.seed(3)
def bg(c1,c2):
    im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H;d.line([(0,y),(W,y)],fill=tuple(int(c1[i]*(1-t)+c2[i]*t) for i in range(3)))
    return im
def flakes(im,n=90):
    d=ImageDraw.Draw(im)
    for _ in range(n):
        x,y,r=random.randint(0,W),random.randint(0,H),random.randint(3,12)
        d.ellipse([x-r,y-r,x+r,y+r],fill=(225,240,255))
    return im.filter(ImageFilter.GaussianBlur(1.5))
def batt(im,fill,col,y=700,frost=False):
    d=ImageDraw.Draw(im);x0,x1=240,840
    d.rounded_rectangle([x0,y,x1,y+360],40,outline=(235,245,255),width=14)
    d.rectangle([x1+4,y+120,x1+40,y+240],fill=(235,245,255))
    d.rounded_rectangle([x0+30,y+30,x0+30+int(540*fill),y+330],20,fill=col)
    if frost:
        for _ in range(40):
            a=random.random()*6.28;cx,cy=random.randint(x0,x1),random.randint(y,y+360)
            d.line([cx,cy,cx+30*math.cos(a),cy+30*math.sin(a)],fill=(220,240,255),width=3)
    return im
def dots(im,speed):
    d=ImageDraw.Draw(im)
    for i in range(14):
        x=random.randint(120,960);y=random.randint(560,1360)
        d.ellipse([x-20,y-20,x+20,y+20],fill=(120,200,255))
        d.line([x,y,x-speed,y],fill=(120,200,255),width=8)
    return im
cold=((12,28,60),(40,90,140));warm=((60,20,20),(230,120,50))
im=flakes(bg(*cold));batt(im,0.8,(90,200,255),frost=True);im.save("img/1.jpg")
im=flakes(bg(*cold),40);batt(im,0.9,(90,200,255),y=500);dots(im,10);im.save("img/2.jpg")
im=bg(*cold);d=ImageDraw.Draw(im);dots(im,140);im.save("img/3.jpg")
im=bg((20,20,40),(60,40,90));batt(im,0.08,(255,70,70),y=700,frost=True);im.save("img/4.jpg")
im=bg(*warm);batt(im,0.7,(255,200,80));im.save("img/5.jpg")
im=bg((10,20,45),(25,60,110));batt(im,0.7,(90,200,255),y=760);im.save("img/6.jpg")
