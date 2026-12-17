#!/usr/bin/env python3
"""Publish-time guard (owner, 2026-11-30: 'never more'). Runs at the start of every social-post run.
For every PENDING Zion short/story (not done / not scheduled, not already held) it applies the two cross-video gates:
  xvideo_dup_qa.py  (no picture/cover shared with another video)   own_mix_qa.py  (own D: clips mandatory)
An item that fails is HELD (field "hold") in content/social_queue.json and content/tiktok_backlog.json and the reason is logged,
so a look-alike / photos-only video can never go out, whichever scheduled task or workflow tries to post it. Held items are never un-held automatically."""
import json, re, subprocess, sys, os
T="content/zion/tools/"; specs=[T+f"shorts_p{n}_spec.json" for n in (3,4,5,6,7,8,9)]+["content/grandcanyon/shorts_p1_spec.json","content/grandcanyon/shorts_p2_spec.json","content/grandcanyon/shorts_p3_spec.json","content/granteton/shorts_p1_spec.json","content/yosemite/shorts_p1_spec.json","content/yosemite/shorts_p2_spec.json","content/yosemite/shorts_p3_spec.json","content/yosemite/shorts_p4_spec.json"]
def run(cmd): r=subprocess.run(cmd,capture_output=True,text=True); return r.stdout+r.stderr
bad={}
for l in run(["python3",T+"xvideo_dup_qa.py","/nonexistent"]+specs).splitlines():
    m=re.match(r"DUP (\S+(?: \S+)?): videos \[(.*?)\]",l)
    if m:
        ids=re.findall(r"'(z\d[st]\d+|g?[st]\d+|yo[st]\d+)'",l)
        for i in ids: bad.setdefault(i,[]).append("shares a picture/cover with "+",".join(x for x in ids if x!=i))
for l in run(["python3",T+"own_mix_qa.py"]+specs).splitlines():
    m=re.match(r" - \S+:(z\d[st]\d+|g?[st]\d+|yo[st]\d+): (.*)",l)
    if m: bad.setdefault(m.group(1),[]).append("own-clip rule: "+m.group(2))
def vid(f): m=re.search(r"_(z\d[st]\d+|g?[st]\d+|yo[st]\d+)\.",f or ""); return m and m.group(1)
changed=False
for path in ("content/social_queue.json","content/tiktok_backlog.json"):
    d=json.load(open(path)); its=d if isinstance(d,list) else d["items"]
    for it in its:
        v=vid(it.get("file")); 
        if not v or v not in bad or it.get("hold") or it.get("done") or it.get("scheduled"): continue
        it["hold"]="V52 guard: "+"; ".join(bad[v])[:300]; changed=True; print("HELD",it.get("id",it.get("file")),it["hold"])
    json.dump(d,open(path,"w"),indent=1,ensure_ascii=False)
print("GUARD changed" if changed else "GUARD ok: nothing to hold")
