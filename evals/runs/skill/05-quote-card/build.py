import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1350
im=Image.open("photo.jpg").convert("RGB")
s=H/im.height
im=im.resize((round(im.width*s),H),Image.LANCZOS)
x=round((im.width-W)*0.62); im=im.crop((x,0,x+W,H))
# light film grain hides upscale softness
g=Image.effect_noise((W,H),14).convert("RGB")
im=Image.blend(im,Image.blend(im,g,0.5),0.10)
d=ImageDraw.Draw(im)
f=ImageFont.truetype("C:/Windows/Fonts/georgia.ttf",58)
fc=ImageFont.truetype("C:/Windows/Fonts/georgia.ttf",34)
ink=(38,40,44)
lines=["We were never lost,","only early for a place","that had not built itself yet."]
x0,y=96,130
for l in lines:
    d.text((x0,y),l,font=f,fill=ink); y+=84
d.text((x0,y+34),"— from a notebook",font=fc,fill=(78,80,84))
im.save("quote.png")
