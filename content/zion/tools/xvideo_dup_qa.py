#!/usr/bin/env python3
"""Cross-video duplicate gate (owner correction 2026-11-30: 'still publishing almost duplicate' videos).
Perceptual-hash EVERY source picture of EVERY short/story spec (parts 3-6), cluster near-identical pictures (even under different ids/crops/resizes),
and FAIL if one picture-cluster appears in two different videos, or if two videos share the same cover picture cluster.
usage: xvideo_dup_qa.py IMGDIRS(colon) spec.json... [--only id,id] [--report]   (--only = ids being built/replaced: only conflicts touching them fail)"""
import sys, os, json, glob, itertools, collections
import numpy as np
from PIL import Image
TH=int(os.environ.get("DUP_TH","34"))   # hamming of 16x16 dHash (256 bits)
def dh(p):
    im=Image.open(p).convert("L"); w,h=im.size
    im=im.crop((int(w*.04),int(h*.04),int(w*.96),int(h*.96))).resize((17,16),Image.LANCZOS); a=np.asarray(im,dtype=np.int16)
    return (a[:,1:]>a[:,:-1]).flatten()
def hv(p):  # coarse colour layout, catches same photo re-graded
    im=Image.open(p).convert("RGB").resize((4,4),Image.BILINEAR); return np.asarray(im,dtype=np.float32).flatten()
args=[a for a in sys.argv[1:] if not a.startswith("--")]; only=set()
if "--only" in sys.argv: only=set(sys.argv[sys.argv.index("--only")+1].split(",")); args=[a for a in args if a!=sys.argv[sys.argv.index("--only")+1]]
dirs=args[0].split(":"); specs=args[1:]
files={}
for d in dirs:
    for f in glob.glob(d+"/*"):
        b=os.path.splitext(os.path.basename(f))[0]
        if f.lower().endswith((".jpg",".jpeg",".png")): files.setdefault(b,f)
vids=collections.OrderedDict()
for s in specs:
    d=json.load(open(s)); its=d["items"] if isinstance(d,dict) else d
    for it in its: vids[it["id"]]=it.get("imgs",[])
CF=os.path.join(os.path.dirname(os.path.abspath(__file__)),"pic_hashes.json")
cache=json.load(open(CF)) if os.path.exists(CF) else {}
H={}; miss=set()
for v,ims in vids.items():
    for i in ims:
        if i in H: continue
        if i in files:
            H[i]=(dh(files[i]),hv(files[i])); cache[i]={"d":"".join("1" if b else "0" for b in H[i][0]),"c":[round(float(x),1) for x in H[i][1]]}
        elif i in cache: H[i]=(np.array([c=="1" for c in cache[i]["d"]]),np.array(cache[i]["c"],dtype=np.float32))
        else: miss.add(i)
if "--writecache" in sys.argv: json.dump(cache,open(CF,"w"))
ids=list(H); par={i:i for i in ids}
def find(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for a,b in itertools.combinations(ids,2):
    if (H[a][0]!=H[b][0]).sum()<=TH and np.abs(H[a][1]-H[b][1]).mean()<40: par[find(a)]=find(b)
use=collections.defaultdict(set); cover=collections.defaultdict(set)
for v,ims in vids.items():
    for k,i in enumerate(ims):
        if i in H:
            use[find(i)].add(v)
            if k==0: cover[find(i)].add(v)
known=set()
kf=os.path.join(os.path.dirname(os.path.abspath(__file__)),"xvideo_dup_known.txt")
if os.path.exists(kf):
    for l in open(kf):
        w=l.split()
        if len(w)==2 and not l.startswith("#"): known.add(frozenset(w))
def new_conflict(vs):
    return any(frozenset(p) not in known for p in itertools.combinations(sorted(vs),2))
bad=[]
for c,vs in use.items():
    if len(vs)>1 and new_conflict(vs) and (not only or vs&only): bad.append(("PICTURE",sorted(vs),sorted(i for i in ids if find(i)==c)))
for c,vs in cover.items():
    if len(vs)>1 and new_conflict(vs) and (not only or vs&only): bad.append(("COVER",sorted(vs),[]))
vu=collections.defaultdict(set)
for v,ims in vids.items():
    for i in ims:
        if i in miss: vu[i].add(v)
for i,vs in vu.items():
    if len(vs)>1 and new_conflict(vs) and (not only or vs&only): bad.append(("CLIP "+i,sorted(vs),[]))
for t,vs,ims in bad: print(f"DUP {t}: videos {vs} pictures {ims}")
if miss: print("unresolved ids (not hashed):",sorted(miss))
print(f"pictures hashed {len(H)}, clusters {len(set(find(i) for i in ids))}, videos {len(vids)}")
print("CROSS-VIDEO DUP QA:","FAIL" if bad else "PASS"); sys.exit(1 if bad else 0)
