#!/usr/bin/env python3
"""Grand Canyon completion: P2 +3 Shorts +3 Stories and P3 +4 Shorts +3 Stories (-> 7/7 per part), appended to shorts_p2_spec.json / shorts_p3_spec.json.
Runs AFTER gen_shorts_gc4.py (cursors continue after p1-p4 specs). usage: python3 content/grandcanyon/gen_shorts_gc5.py SEGDUR.json INDEXDIR. Idempotent (skips ids already in the spec)."""
import json,sys,re,os,glob
SD=sys.argv[1]; IDXD=sys.argv[2]; H="content/grandcanyon"
src=open(f"{H}/gen_shorts_gc4.py").read().split("# id, kind, segs, hook")[0]
exec(compile(src,"gc4_setup","exec"))   # clips table, cursors from p1-p3, win(), hsb(), IDX, credit(commons hash)
DUR=json.load(open(SD))
for it in json.load(open(f"{H}/shorts_p4_spec.json"))["items"]:
    for x in it["imgs"]:
        m=re.match(r"V:([^@]+)@([\d.]+)",x)
        if m: k=name2k[m.group(1)]; cur[k]=max(cur[k],float(m.group(2))+6.1); uses[k]+=1
SEG={p:{s["id"]:s for s in json.load(open(f"{H}/{p}_segments.json"))} for p in ("p2","p3")}
SPECS={p:json.load(open(f"{H}/shorts_{p}_spec.json")) for p in ("p2","p3")}
USED=set()
for pf in ("shorts_p1_spec.json","shorts_p2_spec.json","shorts_p3_spec.json","shorts_p4_spec.json"):
    for it in json.load(open(f"{H}/{pf}"))["items"]:
        for x in it["imgs"]:
            if x.startswith("commons_"): USED.add(x[8:])
HAVE={k[8:] for k in IDX}
BAD={'800450e9a6'}
def pick(p,seg):
    pools=json.load(open(f"{H}/{p}_pools.json")); ch=SEG[p][seg]["chapter"].upper(); c=[]
    for k,v in pools["chapters"].items():
        if k.upper() in ch: c+=[re.sub(r"^I:commons_|\.jpg$","",x) for x in v if x.startswith("I:commons_")]
    c+=pools.get("archival",[])
    for k,v in pools["chapters"].items():
        c+=[re.sub(r"^I:commons_|\.jpg$","",x) for x in v if x.startswith("I:commons_")]
    for x in dict.fromkeys(c):
        if x in USED or x not in HAVE or x in BAD: continue
        USED.add(x); return x
    raise SystemExit(f"no free still for {p} {seg}")
RIV=["n_mc1","n_mc3","n_gcd","n_hb2","n_wah","n_mc2","n_hb3","n_hb4"]; RIM=["n_aw","n_dv2","n_gv3","n_dd1","n_gv2","n_lc","n_dv1","n_hr","n_gv1","n_dd2","n_dd3","A","B","D","E","L","S","Q"]; WALK=["n_bk1","n_bk2","n_wp3","n_bk3","n_an4","n_wp1","n_wp2","n_an6","n_an2","n_an5","n_jf","I","J","N","F","K","P"]
# part, id, kind, segs, hook, clip order, caption (from the film's own narration, shortened)
I=[
("p2","gs15","short",["s017","s018"],"1901: a family could reach the rim without leaving the train",RIM,"It was a different world from the one Powell had known. In 1901, fewer than 35 years after ten men set off into the unknown, a family could reach the rim of the canyon without leaving a train. The line itself had begun as a smaller local railway in 1897, and the Santa Fe extended it to the South Rim."),
("p2","gs16","short",["s027","s028"],"The brothers who photographed the mule riders",WALK,"Emery and Ellsworth Kolb built a photography studio at the head of the Bright Angel Trail and photographed mule riders going down. But the Fred Harvey Company was building a monopoly on tourism, and the Park Service history says it signed an exclusive deal that barred it from working with the Kolbs."),
("p2","gs17","short",["s014","s015"],"The people who knew the canyon best got the smallest corner",RIV,"The canyon became a national monument in 1908 and a national park on 26 February 1919. And the Havasupai were left with a tiny strip at the bottom of a side canyon, while the rest was opened to the world as a public wonder."),
("p2","st15","story",["s025"],"The watchtower modeled on ancient Puebloan towers",RIM,"The Desert View Watchtower is a stone tower modeled on ancient Puebloan towers. It still stands at the eastern edge of the South Rim, and Mary Colter's four buildings are now a National Historic Landmark district."),
("p2","st16","story",["s012"],"Summer in the canyon, winter on the plateau",WALK,"For generations the Havasupai lived in the canyon in summer, growing crops beside the creek, and moved up to the plateau for winter hunting. Then the United States arrived, and the map was redrawn around them."),
("p2","st17","story",["s022"],"A ticket, a meal, a room, a mule ride",RIM,"Every visitor who came by train bought a ticket, a meal, a room, a mule ride. The company built the rim into a business, and its designer, Mary Colter, gave it a style."),
("p3","gs24","short",["s005","s006"],"The deadliest air disaster of its day happened over the canyon",RIM,"In 1956 it was the deadliest commercial air disaster in history, and it showed how little was in place to keep planes apart in open sky. The FAA's own history says it exposed how little had been done about mid-air collision risk, even though air traffic had more than doubled since World War Two."),
("p3","gs25","short",["s023","s025"],"Some of the richest uranium in the Southwest, on the rim",WALK,"In the 1950s a claim called the Orphan Mine, on the edge of the South Rim, was found to contain some of the richest uranium in the Southwest. A law passed in 1962 let the mining continue, and barred any tourist operations there after 1966."),
("p3","gs26","short",["s030","s031"],"4.4 million visits, 848 emergency medical responses",RIM,"In 2025 the park recorded about 4.4 million recreation visits, down from nearly 4.9 million the year before. That same year its rangers handled 232 search and rescue incidents, 444 hiker assists and 848 emergency medical responses."),
("p3","gs27","short",["s012","s013"],"The dam sits outside the park, but it changed the canyon",RIV,"The dam's power units were installed by 1966. Together with Lake Powell behind it, the dam became the canyon's biggest human-made influence, even though it sits outside the park. The sediment that built the canyon's beaches is now trapped in Lake Powell."),
("p3","st25","story",["s026"],"A million acres withdrawn from new mining claims",WALK,"Uranium mining near the canyon has been a fight ever since. In 2012 the government withdrew about a million acres around the park from new mining claims for twenty years."),
("p3","st26","story",["s029"],"A monument named by the tribes whose ancestors walked here",RIV,"The name comes from the languages of tribes whose ancestors walked these lands, and the monument is meant to protect places that matter to them."),
("p3","st27","story",["s020"],"Every condor carries a numbered tag",RIM,"Each bird carries a numbered tag, and biologists track them closely. When one is poisoned, it can be caught and treated, and sometimes saved."),
]
film={"p2":"Part 2: The People Who Were Already Home","p3":"Part 3: Leave It As It Is"}
for p,iid,kind,segs,hook,order,cap in I:
    if any(x["id"]==iid for x in SPECS[p]["items"]): continue
    tot=sum(DUR[f"{p}_{s}"] for s in segs)+(0.25*len(segs)); n=max(4,min(6,round(tot/4.2))) if kind=="short" else 4
    per=tot/n; need=per+0.7; inrow.clear(); imgs=[]; still=pick(p,segs[0])
    for k in range(n):
        imgs.append("commons_"+still if k==(2 if n>=5 else 3) else win(order,need))
    SPECS[p]["items"].append({"id":iid,"kind":kind,"segs":segs,"hook":hook,"imgs":imgs,"file":f"gc_{p}_{iid}.mp4","key":30,"end1":f"Grand Canyon, Part {p[1]}","end2":"Full documentary on YouTube","caption":cap,"url":"","credit":f"Photo: {credit(still)}. Video: the creator's own footage.","style":len(SPECS[p]["items"])%4})
    print(p,iid,round(tot,1),imgs)
for p in SPECS: json.dump(SPECS[p],open(f"{H}/shorts_{p}_spec.json","w"),indent=1,ensure_ascii=False)
