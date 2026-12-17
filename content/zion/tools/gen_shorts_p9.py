#!/usr/bin/env python3
"""Generate shorts_p9_spec.json + p9_segments.json (Zion Part 9: Shorts + Stories from Part 1/2 segments no Short covers yet; own clip windows after every window used by p3..p8).
usage: gen_shorts_p9.py NARR_DIR (with p1_s002.m4a ...)   (run from repo root)"""
import json,sys,subprocess,os,glob
NARR=sys.argv[1]; H="content/zion"
SEG={}
for p in (1,2,3):
    for s in json.load(open(f"{H}/p{p}_segments.json")): SEG[f"p{p}_{s['id']}"]=s["text"]
def dur(sid): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{NARR}/{sid}.m4a"],capture_output=True,text=True).stdout)
used={}
for f in glob.glob(f"{H}/tools/shorts_p[3-8]_spec.json"):
    for it in json.load(open(f))["items"]:
        for x in it["imgs"]:
            if x.startswith("V:"):
                n,_,o=x[2:].partition("@"); used[n]=max(used.get(n,-6.05),float(o or 0))
L={}
for f in sorted(os.listdir(f"{H}/own/clips")):
    n=f[:-4]
    if n in used: L[n]=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{H}/own/clips/{f}"],capture_output=True,text=True).stdout)
STEP=6.05
cur={k:used[k]+STEP for k in L}; uses={k:0 for k in L}
def win(need,inrow):
    cand=[k for k in L if k not in inrow and cur[k]+need<=L[k]-0.9]
    if not cand: raise SystemExit(f"no window for need {need:.1f}")
    k=max(cand,key=lambda k:(L[k]-cur[k]-uses[k]*3)); o=cur[k]; cur[k]+=max(need+0.25,STEP); uses[k]+=1; inrow.clear(); inrow.add(k); return f"V:{k}@{o:.2f}"
Y=[ # id,kind,segs,hook,still,caption (None = joined segment text)
("z9s1","short",["p1_s002"],"The flood warning came at 2:22 p.m.","z1_nps_cyano_river_side",None),
("z9s2","short",["p1_s006","p1_s007","p1_s008"],"Twenty people died in one afternoon in Utah","z1_commons_zion_1920s_1",None),
("z9s3","short",["p1_s029","p1_s030"],"The danger in Zion's river you can't see","z1_nps_cyano_pearls",None),
("z9s4","short",["p2_s028","p2_s029"],"A burned lodge, rebuilt in 108 days","z2_npg_lodge_rebuilding_1966",None),
("z9s5","short",["p2_s032","p2_s033"],"In 1995 the old landslide moved again","z2_npg_lodge_rededication_1990_a",None),
("z9s6","short",["p2_s048"],"Remove the cougars and the deer boom","z2_nps_mountain_lion_night",None),
("z9s7","short",["p2_s012","p2_s013"],"Ninety times the concrete in Hoover Dam","z2_usgs_temple_of_aeolus_1870s",None),
("z9t1","story",["p1_s043"],"From 4,000 visitors to 5 million","z1_commons_zion_1920s_2",None),
("z9t2","story",["p1_s040"],"You need a lottery to climb Angels Landing","",None),
("z9t3","story",["p2_s040"],"Five thousand tons of rock at the Narrows trail","z2_npg_narrows_trail_rockslide",None),
("z9t4","story",["p2_s045"],"Nobody has been killed by rockfall in Zion","z2_npg_weeping_rock_1952",None),
("z9t5","story",["p1_s022"],"Some Zion canyons only go down","",None),
("z9t6","story",["p2_s019"],"The river buried its own lake","z2_npg_rubble_birch_creek",None),
]
CR="Video: the channel's own footage from Zion, Kanarraville Falls and the Narrows (2021). Photos: NPS/NPGallery, USGS and Wikimedia Commons (public domain, CC0)."
def trim(t):
    if len(t)<=300: return t
    c=t[:300]; i=max(c.rfind(". "),c.rfind("? ")); return c[:i+1] if i>80 else c.rsplit(" ",1)[0]+"."
Y=[y for y in Y if y[1]=='story']+[y for y in Y if y[1]=='short']
items=[]; segs={}
for n,(iid,kind,sg,hook,still,cap) in enumerate(Y):
    tot=0.5+sum(dur(s)+0.25 for s in sg)
    for s in sg: segs[s]=SEG[s]
    nsh=max(4,min(5,round(tot/5.0))) if kind=="short" else 3
    per=tot/nsh; need=per+0.35; inrow=set(); imgs=[]; snap=(dict(cur),dict(uses))
    try:
        for k in range(nsh):
            if k==(2 if nsh>=5 else 1) and still: imgs.append(still); still=None; continue
            imgs.append(win(need,inrow))
    except SystemExit:
        cur.clear(); cur.update(snap[0]); uses.clear(); uses.update(snap[1]); print("SKIP",iid,"no window"); continue
    if still: imgs.append(still)
    items.append({"id":iid,"kind":kind,"segs":sg,"hook":hook,"imgs":imgs,"file":f"zion_p9_{iid}.mp4","key":90+n,"end1":"More Zion history","end2":"Full documentary on YouTube","caption":cap or trim(" ".join(SEG[s] for s in sg)),"credit":CR,"url":"","style":n%4})
json.dump({"focus":{},"trim":{},"items":items},open(f"{H}/tools/shorts_p9_spec.json","w"),indent=1,ensure_ascii=False)
json.dump([{"id":k,"text":v} for k,v in segs.items()],open(f"{H}/p9_segments.json","w"),indent=1,ensure_ascii=False)
for it in items: print(it["id"],it["kind"],round(sum(dur(s)+0.25 for s in it["segs"])+0.5,1),len(it["imgs"]),it["imgs"])
