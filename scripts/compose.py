"""Composite REAL Tawaana product photos into AI-made scenes.

The pan pixels are never generated: they come from cut-outs of Jibran's own
product photos. AI only makes the background plate (overhead, empty centre)
and the food (overhead, on plain white, cut out here with rembg).

Usage
  python scripts/compose.py cutout food.png food-cut.png      # remove a white background
  python scripts/compose.py frames spec.json outdir/          # build stills + reel clips

spec.json
{
  "frames": [
    {"name": "1211-cover", "aspect": "4:5", "plate": "<url or path>",
     "pieces": [{"piece": "tawa", "diam": 920, "center": [540, 880], "angle": -140,
                 "food": "<cut-out png>", "food_angle": 15, "food_light": 1.0}],
     "extras": [{"src": "<cut-out png>", "width": 420, "center": [860, 1180]}],
     "warmth": [1.02, 1.0, 0.97]}
  ],
  "clips": [
    {"name": "1210-c1", "image": "1210-s1", "audio_from": "<old clip url, optional>",
     "zoom": [1.0, 1.08], "duration": 5, "focus": [0.5, 0.5]}
  ]
}

Layout rules (renderer text positions; see PLAYBOOK "Real-product compositing"):
  4:5 cover / static  -> text on top: pan centre ~(540, 880), angle -140 (handle down-right)
  4:5 text slide       -> text at bottom: pan centre ~(540, 470), angle -50 or 40
  9:16 reel / story    -> text lower: pan centre ~(520, 690), angle -50, diam 900-1000
  16:9 blog hero (1600x900, no text) -> pan centre ~(820, 470), angle -50, diam ~1000
  3:2 blog inline (1500x1000)        -> pan centre ~(750, 520), angle -50, diam ~1050
`diam` is a size knob: the pan body renders at about 0.69 x diam.
Food width defaults to 0.50 x diam (tawa, hot plate) or 0.43 x diam (fry pan).
The handle points at (94 + angle) degrees, counter-clockwise from 3 o'clock.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import requests
from PIL import Image, ImageEnhance, ImageFilter

# Centred, untouched cut-outs of the real product photos (pan circle at image centre).
PIECES = {
    "tawa": "https://d2ol7oe51mr4n9.cloudfront.net/user_3Du5wwrdWjcyZSjZvAB6BzDNRDJ/a2a483e9-376f-4834-9e73-7df08f56aeb4.png",
    "frypan": "https://d2ol7oe51mr4n9.cloudfront.net/user_3Du5wwrdWjcyZSjZvAB6BzDNRDJ/d7fc53c5-2663-456d-93b2-35f190fb5d1a.png",
    "hotplate": "https://d2ol7oe51mr4n9.cloudfront.net/user_3Du5wwrdWjcyZSjZvAB6BzDNRDJ/9ec7a4ea-6642-4a84-a92b-27907f94167b.png",
}
FR = {"tawa": 0.2771, "frypan": 0.2620, "hotplate": 0.3026}
FOOD_K = {"tawa": 0.50, "hotplate": 0.50, "frypan": 0.43}
SIZES = {"4:5": (1080, 1350), "9:16": (1080, 1920), "16:9": (1600, 900), "3:2": (1500, 1000), "1:1": (1200, 1200)}
CACHE = Path(".cache/compose")


def get(src: str) -> Path:
    if not src.startswith("http"):
        return Path(src)
    CACHE.mkdir(parents=True, exist_ok=True)
    dst = CACHE / (str(abs(hash(src))) + Path(src.split("?")[0]).suffix)
    if not dst.exists():
        r = requests.get(src, timeout=180)
        r.raise_for_status()
        dst.write_bytes(r.content)
    return dst


def plate(src: str, size, zoom=1.0, dy=0) -> Image.Image:
    im = Image.open(get(src)).convert("RGB")
    w, h = size
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = max(0, min(im.height - h, (im.height - h) // 2 + dy))
    return im.crop((x, y, x + w, y + h))


def shadow(canvas, obj, x, y, blur=26, off=(16, 20), strength=0.55):
    a = obj.split()[3]
    dark = Image.new("RGB", canvas.size, (10, 8, 6))
    sh = Image.new("L", canvas.size, 0)
    sh.paste(a, (x + off[0], y + off[1]))
    canvas.paste(dark, (0, 0), sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * strength)))
    sh2 = Image.new("L", canvas.size, 0)
    sh2.paste(a, (x + 3, y + 4))
    canvas.paste(dark, (0, 0), sh2.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.5)))


def place(canvas, src, width, center, angle=0, light=1.0, sh=None):
    obj = Image.open(get(src)).convert("RGBA")
    if angle:
        obj = obj.rotate(angle, resample=Image.BICUBIC, expand=True)
    r = width / obj.width
    obj = obj.resize((max(1, int(obj.width * r)), max(1, int(obj.height * r))), Image.LANCZOS)
    if light != 1.0:
        rgb = ImageEnhance.Brightness(obj.convert("RGB")).enhance(light)
        rgb.putalpha(obj.split()[3])
        obj = rgb
    x, y = int(center[0] - obj.width / 2), int(center[1] - obj.height / 2)
    shadow(canvas, obj, x, y, **(sh or {}))
    canvas.paste(obj, (x, y), obj)


def finish(canvas, warmth=(1.02, 1.0, 0.97), grain=5, vignette=0.12):
    arr = np.asarray(canvas).astype(np.float32) * np.array(warmth, dtype=np.float32)
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    arr *= (1 - vignette * np.clip(d - 0.4, 0, 1))[..., None]
    arr += np.random.default_rng(7).normal(0, grain, arr.shape[:2])[..., None]
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return out.filter(ImageFilter.UnsharpMask(radius=1, percent=30, threshold=2))


def build_frame(f: dict, outdir: Path) -> Path:
    size = SIZES[f.get("aspect", "4:5")]
    c = plate(f["plate"], size, f.get("zoom", 1.0), f.get("dy", 0))
    for p in f["pieces"]:
        name, diam = p["piece"], p["diam"]
        place(c, PIECES[name], diam / FR[name], p["center"], p.get("angle", -50), sh=p.get("shadow"))
        if p.get("food"):
            fw = p.get("food_width") or round(FOOD_K[name] * diam)
            place(c, p["food"], fw, p.get("food_center", p["center"]), p.get("food_angle", 0),
                  p.get("food_light", 1.0), sh=dict(blur=6, off=(3, 4), strength=0.35))
    for e in f.get("extras", []):
        place(c, e["src"], e["width"], e["center"], e.get("angle", 0),
              sh=e.get("shadow", dict(blur=6, off=(3, 4), strength=0.35)))
    out = outdir / f"{f['name']}.jpg"
    finish(c, tuple(f.get("warmth", (1.02, 1.0, 0.97)))).save(out, quality=92)
    return out


def build_clip(cl: dict, outdir: Path) -> Path:
    dur = float(cl.get("duration", 5))
    n = int(dur * 30)
    z0, z1 = cl.get("zoom", [1.0, 1.08])
    fx, fy = cl.get("focus", [0.5, 0.5])
    vf = (f"scale=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)*{fx}':"
          f"y='(ih-ih/zoom)*{fy}':d={n}:s=1080x1920:fps=30,format=yuv420p")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(outdir / f"{cl['image']}.jpg")]
    if cl.get("audio_from"):
        cmd += ["-i", str(get(cl["audio_from"])), "-map", "0:v", "-map", "1:a?"]
    else:  # quiet room tone so the renderer always gets an audio track
        cmd += ["-f", "lavfi", "-i", "anoisesrc=c=brown:a=0.004:r=48000", "-map", "0:v", "-map", "1:a"]
    out = outdir / f"{cl['name']}.mp4"
    cmd += ["-vf", vf, "-t", str(dur), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    return out


def cutout(src: str, dst: str):
    from rembg import new_session, remove  # pip install "rembg[cpu]"
    o = remove(Image.open(get(src)), session=new_session("isnet-general-use"))
    a = o.split()[3].point(lambda v: 255 if v > 40 else 0)
    o.crop(a.getbbox()).save(dst)


def contact_sheet(paths, dst: Path):
    S = Image.new("RGB", (6 * 270, ((len(paths) + 5) // 6) * 480), "white")
    for i, p in enumerate(paths):
        im = Image.open(p)
        im.thumbnail((270, 480))
        S.paste(im, ((i % 6) * 270, (i // 6) * 480))
    S.save(dst, quality=85)


if __name__ == "__main__":
    if sys.argv[1] == "cutout":
        cutout(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "frames":
        spec = json.loads(Path(sys.argv[2]).read_text())
        outdir = Path(sys.argv[3])
        outdir.mkdir(parents=True, exist_ok=True)
        stills = [build_frame(f, outdir) for f in spec.get("frames", [])]
        for cl in spec.get("clips", []):
            build_clip(cl, outdir)
        contact_sheet(stills, outdir / "_sheet.jpg")
        print("\n".join(str(p) for p in stills))
    else:
        sys.exit(__doc__)
