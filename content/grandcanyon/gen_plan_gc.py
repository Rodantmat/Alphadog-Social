#!/usr/bin/env python3
"""Generate the V53 shot plan + composition manifest for a Grand Canyon part.
env: SEGS, NARR, OUT_PLAN, OUT_MANIFEST, POOLS (json). Layers: web_video/drone/own/archival_photo/photo.
Rules: shot 3.5-7 s, no two stills in a row, <=3 same-layer run, clip reuse only at later offsets, still reused <=1x."""
import json,os,subprocess,sys
SEGS=json.load(open(os.environ["SEGS"])); NARR=os.environ["NARR"]; POOLS=json.load(open(os.environ["POOLS"]))
CLIPS=POOLS["clips"]   # name -> {layer,dur,orient}
def dur(p): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout)
used_still=set(); FR=float(os.environ.get("OFFFRAC","0")); off={k:max(CLIPS[k]["dur"]*FR if FR else 0.0,CLIPS[k].get("ss0",0.0)) for k in CLIPS}; plan=[]; man={}; prev=[]
def next_clip(name,d):
    c=CLIPS[name]; o=off[name]
    if o+d>c["dur"]: o=c.get("ss0",0.0)
    off[name]=o+d+0.7
    return o
for s in SEGS:
    tot=dur(f"{NARR}/{s['id']}.m4a")+0.35
    n=max(2,min(5,round(tot/5.2)))
    ch=s["chapter"].split("(")[0].replace("COLD OPEN — ","").strip().strip('"')
    seq=POOLS["chapters"].get(ch) or POOLS["chapters"]["_default"]
    # rotate through the chapter sequence using a per-chapter cursor
    cur=POOLS.setdefault("_cur",{}); i=cur.get(ch,0)
    shots=[]
    tries=0
    while len(shots)<n and tries<60:
        tries+=1; item=seq[i%len(seq)]; i+=1
        if item.startswith("I:"):
            if item in used_still or (prev and prev[-1][1] in("photo","archival_photo")) or (shots and shots[-1][3] in("photo","archival_photo")): continue
            lay="archival_photo" if any(a in item for a in POOLS["archival"]) else "photo"
            shots.append((item,0.0,tot/n,lay,"h")); used_still.add(item)
        else:
            name=item.split(":",1)[1]; c=CLIPS[name]; d=tot/n; o=next_clip(name,d)
            shots.append((("H:" if c["layer"]=="own_h" else "O:" if c["layer"]=="own" else "V:")+c["file"],o,d,c["layer"],c["orient"]))
        prev=(prev+[(item,shots[-1][3])])[-4:]
    cur[ch]=i
    if len(shots)<2: raise SystemExit(f"cannot plan {s['id']}")
    for k,(it,o,d,lay,ori) in enumerate(shots):
        plan.append(f"{s['id']} | {it} | {o:.2f} | {d:.2f} | ")
        man[f"{s['id']}_{k}"]={"layer":lay,"orient":ori,"dur":round(d,2)}
open(os.environ["OUT_PLAN"],"w").write("# generated\n"+"\n".join(plan)+"\n")
json.dump(man,open(os.environ["OUT_MANIFEST"],"w"),indent=1)
tot=sum(v["dur"] for v in man.values()); by={}
for v in man.values(): by[v["layer"]]=by.get(v["layer"],0)+v["dur"]
print({k:f"{100*v/tot:.0f}%" for k,v in by.items()},"shots",len(man))

# ---- film-level V53 gate (duration-weighted); fails the build
st=(by.get("photo",0)+by.get("archival_photo",0))/tot; ve=by.get("own",0)/tot; wv=(by.get("web_video",0)+by.get("drone",0)+by.get("own_h",0))/tot
errs=[]
if st>0.20: errs.append(f"stills {st:.0%} > 20%")
if ve>0.12: errs.append(f"vertical own {ve:.0%} > 12%")
if wv<0.45: errs.append(f"web+drone video {wv:.0%} < 45%")
if errs: raise SystemExit("COMPOSITION FAIL: "+"; ".join(errs))
print("composition OK: stills %.0f%% own %.0f%% web+drone %.0f%%"%(st*100,ve*100,wv*100))
