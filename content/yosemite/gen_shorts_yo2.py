#!/usr/bin/env python3
"""Yosemite Part 2 / Part 3 / full-film Shorts + Stories (7+7 each): writes shorts_p2_spec.json, shorts_p3_spec.json, shorts_p4_spec.json (film) + p4_segments.json.
Own D: clip first (V53/I37), ONE still per item, 6.1 s windows continuing after Part 1 and after every earlier item, near-duplicate windows/pictures avoided
(dHash of each window's middle frame; dHash clusters of every still, stricter than xvideo_dup_qa). Deterministic. Items: yo2_items.json.
usage: gen_shorts_yo2.py IMGROOT   (IMGROOT holds yosemite1/ yosemite3/ yosemite4/ with index.json + img/ from the footage branch)"""
import json,sys,re,os,glob,subprocess,itertools
import numpy as np, cv2
from PIL import Image
ROOT=sys.argv[1]; H="content/yosemite"; OWN=f"{H}/own/clips"; DUR=json.load(open(f"{H}/segdur.json"))
G={"EL":["tunnelview","yosemitevalley","yosemitelodge","happyisles","curryvillage"],"HD":["halfdome","subdome"],"FALL":["vernalfall","bunnellcascade","wapamafalls"],
   "VAL":["glacierpointro","washburnpoint","happyisles","curryvillage","yosemitevalley"],"HIGH":["lowerottowayla","washburnlake","tiogaroad"],"DAM":["oshaughnessyda","wapamafalls"],"MISC":["maderacounty","mariposacounty","yosemitetunnel"]}
def grp(n): return re.sub(r"^yo_[jr]_","",n).split("_")[0]
def dur(p): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout)
clips={os.path.basename(f)[:-4]:dur(f) for f in sorted(glob.glob(f"{OWN}/*.mp4"))}
cur={k:0.0 for k in clips}; uses={k:0 for k in clips}
def parse(x):
    m=re.match(r"V:([^@]+)@([\d.]+)",x); return (m.group(1),float(m.group(2))) if m else None
P1=json.load(open(f"{H}/shorts_p1_spec.json"))["items"]
for it in P1:
    for x in it["imgs"]:
        p=parse(x)
        if p: cur[p[0]]=max(cur[p[0]],p[1]+6.1); uses[p[0]]+=1
def dh_arr(a):
    g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY); g=cv2.resize(g,(17,16),interpolation=cv2.INTER_AREA).astype(np.int16); return (g[:,1:]>g[:,:-1]).flatten()
_fh={}
def whash(name,off,need):
    k=(name,round(off,1))
    if k not in _fh:
        cap=cv2.VideoCapture(f"{OWN}/{name}.mp4"); cap.set(cv2.CAP_PROP_POS_MSEC,(off+need/2)*1000); ok,fr=cap.read(); cap.release()
        _fh[k]=dh_arr(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)) if ok else None
    return _fh[k]
CHOSEN=[]
for it in P1:
    for x in it["imgs"]:
        p=parse(x)
        if p: CHOSEN.append(whash(p[0],p[1],5.0))
WTH=int(os.environ.get("WIN_TH","40"))
def neardup(h): return h is not None and any(c is not None and (h!=c).sum()<=WTH for c in CHOSEN)
_dd={}
def diffs(k):
    if k not in _dd:
        c=cv2.VideoCapture(f"{OWN}/{k}.mp4"); fps=c.get(5) or 30; p=None; L=[]
        while True:
            r,f=c.read()
            if not r: break
            g=cv2.cvtColor(cv2.resize(f,(90,160)),cv2.COLOR_BGR2GRAY).astype(float)
            L.append(0.0 if p is None else float(abs(g-p).mean())); p=g
        L=[max(L[i],L[i-1]) if i else 0 for i in range(len(L))]
        _dd[k]=(L,fps)
    return _dd[k]
def hascut(k,o,need,th=float(os.environ.get('CUT_TH','50'))):
    L,fps=diffs(k); a=max(0,int((o-0.6)*fps)); b=int((o+need+0.6)*fps)
    return any(x>th for x in L[a+1:b])
inrow=set()
def win(order,need):
    names=[k for g in list(order)+[x for x in G if x not in order] for k in sorted(clips) if grp(k) in G[g]]
    names=list(dict.fromkeys(names+[k for k in clips if k not in names]))
    cand=[k for k in names if k not in inrow and cur[k]+need<=clips[k]-0.9]
    for k in sorted(cand,key=lambda k:(uses[k],names.index(k))):
        o=cur[k]
        while o+need<=clips[k]-0.9:
            h=whash(k,o,need)
            if hascut(k,o,need): o+=0.5; continue
            if not neardup(h): cur[k]=o+max(need+0.8,6.1); uses[k]+=1; inrow.add(k); CHOSEN.append(h); return f"V:{k}@{o:.1f}"
            o+=6.1
    raise SystemExit(f"no clip window left for {order} need {need:.1f}")
def dh_img(p):
    im=Image.open(p).convert("L"); w,h=im.size; im=im.crop((int(w*.04),int(h*.04),int(w*.96),int(h*.96))).resize((17,16),Image.LANCZOS); a=np.asarray(im,dtype=np.int16); return (a[:,1:]>a[:,:-1]).flatten()
def hv(p): return np.asarray(Image.open(p).convert("RGB").resize((4,4),Image.BILINEAR),dtype=np.float32).flatten()
POOL={}
for d in ("yosemite1","yosemite3","yosemite4","yosemite5"):
    f=f"{ROOT}/{d}/index.json"
    if not os.path.exists(f): continue
    for i in json.load(open(f))["img"]:
        k=os.path.basename(i["file"]).rsplit(".",1)[0]; p=f"{ROOT}/{d}/{i['file']}"
        if k in POOL or not os.path.exists(p) or p.lower().endswith(".webp"): continue
        POOL[k]=dict(i,path=p)
JUNK=re.compile(r"jerusalem|columbus|dome of the|trinity cathedral|girl posing|\bmap\b|evolution of the john muir trail|logo|diagram|poster|stamp|coin|flag",re.I)
for k in list(POOL):
    if JUNK.search((POOL[k].get("title") or "")+" "+(POOL[k].get("desc") or "")): del POOL[k]
HASH={k:(dh_img(v["path"]),hv(v["path"])) for k,v in POOL.items()}
ids=list(POOL); par={i:i for i in ids}
def find(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for a,b in itertools.combinations(ids,2):
    if (HASH[a][0]!=HASH[b][0]).sum()<=44 and np.abs(HASH[a][1]-HASH[b][1]).mean()<48: par[find(a)]=find(b)
USEDC=set()
for it in P1:
    for x in it["imgs"]:
        if x in POOL: USEDC.add(find(x))
BAD=set(os.environ.get("BAD_STILLS","").split())
OVR=json.load(open(f"{H}/yo2_stills.json"))
def pick_ovr(iid):
    sub=OVR[iid].lower()
    for k in ids:
        if k in BAD or find(k) in USEDC: continue
        if sub in (POOL[k].get("title") or "").lower(): USEDC.add(find(k)); return k
    raise SystemExit(f"override still not found/used: {iid} {sub}")
def pick(kws):
    best=None
    for k in ids:
        if k in BAD or find(k) in USEDC: continue
        t=((POOL[k].get("title") or "")+" "+(POOL[k].get("desc") or "")+" "+(POOL[k].get("term") or "")).lower()
        s=sum(3 if w in t else 0 for w in kws[:1])+sum(1 for w in kws[1:] if w in t)
        if POOL[k].get("term") and kws[0] in POOL[k]["term"].lower(): s+=2
        if best is None or s>best[0]: best=(s,k)
    if best is None: raise SystemExit("no still left")
    USEDC.add(find(best[1])); return best[1]
def credit(imgs):
    L=[]
    for x in imgs:
        if x.startswith("V:"): continue
        i=POOL[x]; a=re.sub(r"<[^>]+>","",(i.get("artist") or "")).replace("<","").strip()[:60]; lic=i.get("license","")
        L.append(f"{a} ({lic})" if lic and "public" not in lic.lower() and "LoC" not in lic else f"{a or 'Library of Congress'} (public domain)")
    return ("Photo: "+"; ".join(L)+". " if L else "")+"Video: the creator's own footage."

# ---- exact scene lengths, replicating build_shorts_p3.py (caption chunks, segment starts, boundary snapping, 0.5 s dissolve)
def sents(x): return [p.strip() for p in re.split(r'(?<=[.!?])(?<!St\.)(?<!Mr\.)(?<!Dr\.)(?<!U\.S\.)\s+',x) if p.strip()]
def chunk(ss,mx=88):
    out=[]; bad={'a','an','the','of','with','to','and','in','on','at','for','by','from','as','or','its','their','his','her','is','was','that','than','into','over','but','where','who','which'}
    for x in ss:
        while len(x)>mx:
            cands=[m.end() for m in re.finditer(r'[,:;] ',x)]
            cands+=[m.start() for m in re.finditer(r'\s(?=(?:and|but|to|that|where|with|because|which)\s)',x)]
            cands=[c for c in cands if 25<=c<=len(x)-20 and c<=mx]
            if not cands:
                cands=[m.start() for m in re.finditer(r' ',x) if 25<=m.start()<=len(x)-20 and m.start()<=mx and x[:m.start()].split()[-1].lower().strip(',.') not in bad]
            if not cands: break
            c=min(cands,key=lambda k:abs(k-len(x)/2)); out.append(x[:c].strip()); x=x[c:].strip()
        out.append(x)
    return out
def scene_lens(ids_,n,texts):
    t=0.5; segst=[]; starts=[]
    for s in ids_:
        d=DUR[s]; segst.append(t); ss=chunk(sents(texts[s]),88); L=sum(len(x) for x in ss); tt=t
        for x in ss: starts.append(tt); tt+=d*len(x)/L
        t+=d+0.25
    narr=t; b=[]; prev=0.0
    for k in range(1,n):
        tgt=k*narr/n; sl=narr/n
        def pk_(L,tol):
            ok=[c for c in L if c-prev>=2.6 and narr-c>=2.6 and abs(c-tgt)<=tol*sl]; return min(ok,key=lambda c:abs(c-tgt)) if ok else None
        pk=pk_(segst,0.45)
        if pk is None: pk=pk_(starts,0.35)
        if pk is None: pk=tgt
        b.append(pk); prev=pk
    B=[0.0]+b+[narr]; D=0.5
    return narr,[(B[k+1]+D/2)-((B[k]-D/2) if k>0 else 0.0) for k in range(n)]
SEG1={}
for p in ("p1","p2","p3"):
    for s_ in json.load(open(f"{H}/{p}_segments.json")): SEG1[f"{p}_{s_['id']}"]=s_["text"]
for it in P1:   # Part 1 windows: advance each clip's cursor past the REAL end of the scene that used it
    _,SL=scene_lens([f"p1_{x}" for x in it["segs"]],len(it["imgs"]),SEG1)
    for k,x in enumerate(it["imgs"]):
        p_=parse(x)
        if p_: cur[p_[0]]=max(cur[p_[0]],p_[1]+SL[k]+0.8)
I=json.load(open(f"{H}/yo2_items.json"))
SEG={}
for p in ("p1","p2","p3"):
    for s in json.load(open(f"{H}/{p}_segments.json")): SEG[f"{p}_{s['id']}"]=s["text"]
PN={"p2":"Yosemite, Part 2","p3":"Yosemite, Part 3","p4":"Yosemite, the full film"}
specs={p:[] for p in PN}; key=40
for p,iid,kind,segs,hook,order,kws,cap in I:
    ids_=[(s if p=="p4" else f"{p}_{s}") for s in segs]
    tot=0.5+sum(DUR[s]+0.25 for s in ids_); n=max(4,min(5,round(tot/4.2))) if kind=="short" else 4
    narr,SL=scene_lens(ids_,n,SEG); inrow.clear(); still=pick_ovr(iid) if iid in OVR else pick(kws); imgs=[]
    for k in range(n): imgs.append(still if k==2 else win(order,SL[k]+0.4))
    specs[p].append({"id":iid,"kind":kind,"segs":segs,"hook":hook,"imgs":imgs,"file":f"yo_{p}_{iid}.mp4","key":key,"end1":PN[p],"end2":"Full documentary on YouTube","caption":cap,"url":"","credit":credit(imgs),"style":len(specs[p])%4})
    key+=1; print(p,iid,round(tot+(2.5 if kind=="story" else 3.0),1),imgs)
for p in PN: json.dump({"focus":{},"items":specs[p]},open(f"{H}/shorts_{p}_spec.json","w"),indent=1,ensure_ascii=False)
used=sorted({x for it in specs["p4"] for x in it["segs"]})
json.dump([{"id":k,"text":SEG[k]} for k in used],open(f"{H}/p4_segments.json","w"),indent=1,ensure_ascii=False)
print("windows used",sum(uses.values()),"clips",len(clips))
