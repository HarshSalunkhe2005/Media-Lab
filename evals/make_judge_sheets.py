"""Build blind A/B sheets for the judges: one JPG per arm per brief, A/B assigned by a seeded random draw.

Carousels become a contact sheet of every slide; videos become their three saved frames side by side; stills are used as-is.
Writes evals/judge/<brief>/A.jpg, B.jpg and evals/results/phase0-judge-key.json (which arm is A).
"""
import json
import random
from pathlib import Path

from PIL import Image

EV = Path(__file__).resolve().parent
RUNS, OUT = EV / "runs", EV / "judge"
BRIEFS = ["01-linkedin-carousel", "02-short-captions", "03-yt-thumbnail", "04-event-poster",
          "05-quote-card", "06-launch-video", "07-ig-story", "08-redesign-bland"]
MAIN = {"03-yt-thumbnail": "thumb.png", "04-event-poster": "poster.png", "05-quote-card": "quote.png",
        "07-ig-story": "story.png", "08-redesign-bland": "redesign.png"}


def strip(images, h=900, gap=24):
    ims = [i.convert("RGB").resize((round(h * i.width / i.height), h)) for i in images]
    out = Image.new("RGB", (sum(i.width for i in ims) + gap * (len(ims) - 1), h), (128, 128, 128))
    x = 0
    for i in ims:
        out.paste(i, (x, 0))
        x += i.width + gap
    return out


def sheet(arm: str, brief: str) -> Image.Image:
    d = RUNS / arm / brief
    if brief in MAIN:
        return Image.open(d / MAIN[brief]).convert("RGB")
    if (d / "frames").exists():
        return strip([Image.open(p) for p in sorted((d / "frames").glob("*.jpg"))])
    slides = sorted(p for p in d.glob("*.png"))
    rows = [strip([Image.open(p) for p in slides[i:i + 3]], h=700) for i in range(0, len(slides), 3)]
    w = max(r.width for r in rows)
    out = Image.new("RGB", (w, sum(r.height for r in rows) + 24 * (len(rows) - 1)), (128, 128, 128))
    y = 0
    for r in rows:
        out.paste(r, (0, y))
        y += r.height + 24
    return out


if __name__ == "__main__":
    rng = random.Random(20261105)
    key = {}
    for b in BRIEFS:
        a_is_skill = rng.random() < 0.5
        key[b] = "skill" if a_is_skill else "plain"
        (OUT / b).mkdir(parents=True, exist_ok=True)
        for label, arm in (("A", "skill" if a_is_skill else "plain"), ("B", "plain" if a_is_skill else "skill")):
            sheet(arm, b).save(OUT / b / f"{label}.jpg", quality=90)
    (EV / "results" / "phase0-judge-key.json").write_text(json.dumps(key, indent=1))
    print("A is:", key)
