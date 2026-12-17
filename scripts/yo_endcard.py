#!/usr/bin/env python3
"""Yosemite film end card (10 s, 1920x1080): same layout as the Yellowstone film end card (logo + SUBSCRIBE left, WATCH NEXT right),
background = blurred/darkened last frame of Part 3, WATCH NEXT = the Grand Canyon film. usage: yo_endcard.py /tmp/w/p3.mp4 /tmp/fbs OUT.mp4"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
P3, FB, OUT = sys.argv[1:4]
EC = f"{FB}/yellowstone-release/film_endcard.mp4"; ZT = f"{FB}/grandcanyon-release/film/thumb.jpg"
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", P3], capture_output=True, text=True).stdout)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{d-1.5:.2f}", "-i", P3, "-frames:v", "1", "-vf", "scale=1920:1080", "/tmp/ec_bg.png"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3", "-i", EC, "-frames:v", "1", "/tmp/ec_base.png"], check=True)
base = Image.open("/tmp/ec_base.png").convert("RGB"); bg = Image.open("/tmp/ec_bg.png").convert("RGB").filter(ImageFilter.GaussianBlur(38))
bg = Image.eval(bg, lambda v: int(v * 0.26))
# left block (logo, name, subscribe, tagline) pasted with a feathered mask so the old blurred background does not show
L = (170, 330, 700, 980); mask = Image.new("L", base.size, 0); ImageDraw.Draw(mask).rectangle(L, fill=255); mask = mask.filter(ImageFilter.GaussianBlur(70))
im = Image.composite(base, bg, mask)
im.paste(bg.crop((236, 884, 624, 940)), (236, 884))   # old tagline line is replaced below
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; g = ImageDraw.Draw(im)
g.text((256, 896), "A new documentary every week", font=ImageFont.truetype(F, 24), fill=(232, 168, 56))
g.text((931, 240), "WATCH NEXT", font=ImageFont.truetype(F, 30), fill=(232, 168, 56))
z = Image.open(ZT).convert("RGB").resize((848, 477)); g.rectangle((926, 296, 1784, 782), fill=(232, 168, 56)); im.paste(z, (931, 301))
g.text((931, 800), "Grand Canyon National Park", font=ImageFont.truetype(F, 44), fill=(245, 245, 245)); g.text((931, 856), "The complete story", font=ImageFont.truetype(F, 44), fill=(245, 245, 245))
im.save("/tmp/ec_final.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "10", "-i", "/tmp/ec_final.png", "-i", EC, "-map", "0:v", "-map", "1:a", "-t", "10",
                "-vf", "format=yuv420p,fps=30", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", OUT], check=True)
print("endcard", OUT)
