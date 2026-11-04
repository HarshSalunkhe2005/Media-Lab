# Third Shelf Café story: 1080x1920, poll sticker space left empty (y ~1000-1480)
import sys, random
sys.path.insert(0, "C:/Users/Harsh/Projects/Media-Lab/plugins/media-lab/skills/media-lab/scripts")
from PIL import Image, ImageDraw
from medialab.core import font

W, H = 1080, 1920
BG, CREAM, ACC = (38, 27, 21), (244, 234, 218), (226, 128, 84)
img = Image.new("RGB", (W, H), BG)
# soft vertical tone + fine paper grain (no glows)
px = img.load(); rnd = random.Random(7)
d = ImageDraw.Draw(img)
for y in range(H):
    k = int(10 * y / H); d.line([(0, y), (W, y)], fill=(BG[0] + k, BG[1] + k, BG[2] + k))
for _ in range(60000):
    x, y = rnd.randrange(W), rnd.randrange(H); r, g, b = px[x, y]; n = rnd.randint(-5, 5)
    px[x, y] = (r + n, g + n, b + n)
d = ImageDraw.Draw(img)

L = 96
d.text((L, 290), "THIRD SHELF CAFÉ", font=font("sans-bold", 40), fill=ACC)
d.text((L - 8, 350), "2 for 1", font=font("display-serif", 270), fill=CREAM)
d.text((L, 650), "on cold coffee.", font=font("display-serif", 100), fill=CREAM)
# time pill
f = font("sans-bold", 56); txt = "Friday  ·  3 to 6 PM"
tw = d.textlength(txt, font=f)
d.rounded_rectangle([L, 810, L + tw + 80, 810 + 110], radius=55, fill=ACC)
d.text((L + 40, 810 + 55), txt, font=f, fill=BG, anchor="lm")
d.text((L, 975), "Bring someone. Second one's on us.", font=font("sans", 44), fill=(214, 200, 180))
# sticker space y 1100-1500 left empty on purpose
img.save("story.png")
