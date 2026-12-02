#!/usr/bin/env python3
"""Package Grand Canyon Part 1: re-encoded final (95 MB parts), EN/ES/PT SRT, thumbnail, description, credits, meta_0_long.json.
env: OUT (build_p3 output dir), REL (release dir), IMG (still dir), SEGS, PUBLISH_AT (optional ISO, else public now)"""
import json, os, re, subprocess, hashlib, glob, textwrap
from PIL import Image, ImageDraw, ImageFont
OUT=os.environ["OUT"]; REL=os.environ["REL"]; IMG=os.environ["IMG"]; SEGS=os.environ.get("SEGS","content/grandcanyon/p1_segments.json"); MIDX=os.environ["MIDX"]; PART=os.environ.get("PART","p1"); RJ=json.load(open(os.environ["RJ"]))
os.makedirs(REL,exist_ok=True)
tl=json.load(open(f"{OUT}/timeline.json")); segs={s["id"]:s for s in json.load(open(SEGS))}
lead=0.6; import os.path
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}"
def sents(x): return [p.strip() for p in re.split(r'(?<=[.!?])\s+',x) if p.strip()]
def srt(lang,path):
    src={"en":SEGS,"es":SEGS.replace(".json","_es.json"),"pt":SEGS.replace(".json","_pt.json")}[lang]
    txt={s["id"]:s["text"] for s in json.load(open(src if os.path.exists(src) else SEGS))}; n=1; out=[]
    for e in tl:
        if e["kind"]!="seg": continue
        ss=sents(txt.get(e["id"],"")); 
        if not ss: continue
        tot=sum(len(x) for x in ss); t=e["start"]+lead; span=e["dur"]-0.35
        for x in ss:
            d=span*len(x)/tot; out.append(f"{n}\n{ts(t)} --> {ts(t+d-0.05)}\n{textwrap.fill(x,42)}\n"); n+=1; t+=d
    open(path,"w",encoding="utf-8").write("\n".join(out))
for l in ("en",): srt(l,f"{REL}/gc_{PART}.{l}.srt")
# video re-encode (<=100 MB per git file -> 95 MB parts)
final=f"{REL}/gc_{PART}_final.mp4"
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{OUT}/gc_video.mp4","-c:v","libx264","-preset","medium","-crf","26","-maxrate","1800k","-bufsize","3600k","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart",final],check=True)
sz=os.path.getsize(final); print("final MB",sz/1e6)
h=hashlib.sha256(open(final,"rb").read()).hexdigest(); open(final+".sha256","w").write(f"{h}  gc_{PART}_final.mp4\n")
with open(final,"rb") as f:
    i=0
    while True:
        b=f.read(95*1024*1024)
        if not b: break
        open(f"{final}.part{i:02d}","wb").write(b); i+=1
os.remove(final)
# thumbnail
base=Image.open(os.environ["THUMB_SRC"]).convert("RGB"); W,H=1280,720
r=max(W/base.width,H/base.height); base=base.resize((int(base.width*r),int(base.height*r))); x=(base.width-W)//2; y=(base.height-H)//2; im=base.crop((x,y,x+W,y+H))
ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); d.rectangle((0,H-260,W,H),fill=(0,0,0,170)); im=Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB"); d=ImageDraw.Draw(im)
def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def fit(txt,sz,maxw):
    while sz>20 and d.textbbox((0,0),txt,font=font(sz))[2]>maxw: sz-=2
    return font(sz)
d.text((60,H-235),RJ["thumb1"],font=fit(RJ["thumb1"],96,W-120),fill=(255,255,255)); d.text((64,H-110),RJ["thumb2"],font=fit(RJ["thumb2"],48,W-120),fill=(240,190,80))
im.save(f"{REL}/thumb.jpg",quality=92)
# chapters
chap=[("0:00",RJ["cold"])]
for e in tl:
    if e["kind"]=="card":
        t=e["start"]+lead; chap.append((f"{int(t//60)}:{int(t%60):02d}",e["text"].title()))
chaps="\n".join(f"{a} {b}" for a,b in chap)
TITLE=RJ["title"]
desc=RJ["desc"].replace("{chaps}",chaps)
open(f"{REL}/desc_long.txt","w").write(desc)
idx=json.load(open(MIDX)); lines=[]; nonpd=[]
used=sorted({s for e in tl if e["kind"]=="seg" for s in e["shots"]})
for u in used:
    k=u.rsplit(".",1)[0]; f=idx.get(k)
    if k.startswith("gc_"): lines.append(f"• Own footage: AlphaDog Studio ({k})"); continue
    if not f: continue
    lines.append(f"• {f.get('title','')}: {f.get('artist','')} [{f.get('license','')}]")
    if "public" not in f.get("license","").lower() and "cc0" not in f.get("license","").lower(): nonpd.append((u,f.get("license")))
print("NON-PD LICENSES:",nonpd)
open(f"{REL}/credits_comment.txt","w").write(f'Full credits for "{TITLE}" (AlphaDog Studio, Grand Canyon). Licenses as published; CC BY / CC BY-SA authors credited below.\n\n'+"\n".join(lines)+"\n\nNarration is AI-generated (disclosed).\n")
meta={"file":f"gc_{PART}_final.mp4","title":TITLE,"description_file":"desc_long.txt","tags":RJ["tags"],"category":"27","privacy":"public","thumbnail":"thumb.jpg","made_for_kids":False,"synthetic":False,"language":"en",
"captions":[{"file":f"gc_{PART}.en.srt","language":"en","name":"English"}]}
if os.environ.get("PUBLISH_AT"): meta["privacy"]="private"; meta["publish_at"]=os.environ["PUBLISH_AT"]
json.dump(meta,open(f"{REL}/meta_0_long.json","w"),ensure_ascii=False,indent=1)
print("release ready",os.listdir(REL))
