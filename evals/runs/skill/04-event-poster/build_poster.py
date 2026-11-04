from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import numpy as np
F="C:/Users/Harsh/Projects/Media-Lab/plugins/media-lab/skills/media-lab/assets/fonts/"
def font(w,s): return ImageFont.truetype(F+f"oswald-latin-{w}-normal.woff",s)
W,H=1080,1350
im=Image.open("src/cdd074dd.jpg").convert("RGB")
sc=H/im.height; im=im.resize((int(im.width*sc),H),Image.LANCZOS)
x=int((im.width-W)*0.55); im=im.crop((x,0,x+W,H))
im=ImageEnhance.Brightness(im).enhance(0.8)
a=np.asarray(im).astype(float)
yy=np.linspace(0,1,H)[:,None,None]
# soft dark ramps behind text zones (top and bottom), photo stays natural in the middle
k=np.clip(1-yy/0.30,0,1)*0.55+np.clip((yy-0.52)/0.30,0,1)*0.80
a=a*(1-k)+np.array([4,18,16])*k
im=Image.fromarray(a.astype("uint8")); d=ImageDraw.Draw(im)
INK=(244,240,228); AC=(255,204,51)
M=80
d.text((M,70),"COLLEGE MUSIC NIGHT",font=font(500,34),fill=AC)
d.text((M,118),"MONSOON",font=font(700,230),fill=INK)
d.text((M,330),"JAM 2026",font=font(700,230),fill=INK)
# bottom block
d.text((M,720),"SAT 14 NOV",font=font(700,150),fill=AC)
d.text((M,905),"6 PM  /  Open Air Theatre",font=font(500,56),fill=INK)
y=1012
for n in ["The Damp Socks","Kettle Road","Low Tide Radio"]:
    d.text((M,y),n,font=font(700,62),fill=INK); y+=76
d.line((M,1262,W-M,1262),fill=INK,width=2)
d.text((M,1280),"Entry free with college ID",font=font(500,36),fill=INK)
im.save("poster.png"); print(im.size)
