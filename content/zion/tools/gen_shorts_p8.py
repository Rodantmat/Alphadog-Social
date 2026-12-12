#!/usr/bin/env python3
"""Generate shorts_p8_spec.json + p8_segments.json (Zion film Shorts/Stories from film segments no Short covers yet; own Narrows clips zxn_*).
usage: gen_shorts_p8.py NARR_DIR(with p1_s016.m4a ...)   (run from repo root)"""
import json,sys,subprocess,os,re
NARR=sys.argv[1]; H="content/zion"
SEG={}
for p in (1,2,3,6):
    for s in json.load(open(f"{H}/p{p}_segments.json")): SEG[f"p{p}_{s['id']}"]=s["text"]
def dur(sid): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{NARR}/{sid}.m4a"],capture_output=True,text=True).stdout)
L={l.split()[0]:float(l.split()[1]) for l in open("/tmp/zclips8.txt")}
CL=[k for k in L]
cur={k:0.0 for k in CL}; uses={k:0 for k in CL}
STEP=6.05
def win(need,inrow,fixed=None):
    if fixed: return fixed
    cand=[k for k in CL if k not in inrow and cur[k]+need<=L[k]-0.9]
    if not cand: raise SystemExit(f"no window for need {need:.1f}")
    k=min(cand,key=lambda k:(uses[k],cur[k])); o=cur[k]; cur[k]+=max(need+0.6,STEP); uses[k]+=1; inrow.add(k); return f"V:{k}@{o:.2f}"
Y=[ # id,kind,segs,hook,still,caption,fixed leading windows
("z8s1","short",["p1_s003","p1_s004"],"Half an inch of rain, seven lives","z1_nps_river_2019_a","In September 2015, barely more than half an inch of rain fell in about an hour. The North Fork of the Virgin River surged, and none of the seven canyoneers came out alive.",[]),
("z8s2","short",["p1_s011"],"Why Zion floods the way it does","z2_usgs_down_canyon_1925","Zion's cliffs are Navajo Sandstone, petrified dunes more than two thousand feet thick. Bare rock does not soak up a sudden storm. It sheds it.",[]),
("z8s3","short",["p1_s012"],"The river that drops 71 feet a mile","z1_npg_sinawava_1949","The Virgin River drops 71 feet for every mile it runs through Zion. The Mississippi drops about an inch.",[]),
("z8s4","short",["p1_s023","p1_s025"],"Four nights on a ledge above the torrent","z2_npg_kolob_rockslide_hist","In July 1993 a church group set out to descend Kolob Creek. The last adult and the five boys climbed onto a ledge above the torrent, and waited there four nights.",[]),
("z8s5","short",["p2_s001","p2_s002","p2_s003"],"The hotel on the bottom of a lake","z2_npg_lodge_main_building_1975","The hotel in the middle of Zion Canyon sits on the bottom of a lake that vanished more than four thousand years ago. Where the lawn is now, the water stood 350 to 380 feet deep.",[]),
("z8s6","short",["p2_s004"],"The day the Sentinel fell","z2_npg_sentinel_slide_color_3","About 4,800 years ago a huge part of the canyon wall near a peak called the Sentinel broke loose and fell into Zion Canyon.",[]),
("z8t1","story",["p1_s036"],"The last half mile of Angels Landing","z1_npg_angels_east_rim_1969","The last half mile follows a spine of rock with sheer drops on both sides. For much of it, the only thing to hold on to is a chain bolted into the stone.",[]),
("z8t2","story",["p1_s042"],"Five tons of waste off one saddle","z1_npg_angels_1969b","In 2021 park crews hauled almost five tons of human waste off the toilets at Scout Lookout, the saddle below Angels Landing.",[]),
("z8t3","story",["p2_s007"],"The mountain isn't finished","z2_npg_road_rockslide_1979_b","In 1995 part of that ancient slide moved again, and about 430 people were cut off at Zion Lodge.",[]),
("z8t4","story",["p2_s034"],"600 feet of road, gone","z2_npg_storm_damage_road_1932","Rangers estimated 600 feet of road was destroyed in 1995. It was the only road in and out of the canyon.",[]),
("z8t5","story",["p2_s041"],"A slab fell off Cable Mountain","z2_npg_cable_mtn_east_rim_1963","On the evening of August 24, 2019, a huge slab of sandstone broke off Cable Mountain, about three thousand feet above Weeping Rock.",[]),
("z8t6","story",["p3_s036"],"Too big for the Zion tunnel","z3_commons_zmc_tunnel_2","Because the tunnel was built for 1920s cars, today's biggest vehicles can't squeeze through alongside traffic.",[]),
]
CR="Video: the channel's own footage from Zion, Kanarraville Falls and Babylon Arch (2021). Photos: NPS/NPGallery, USGS and Wikimedia Commons (public domain, CC0)."
items=[]; segs={}
for n,(iid,kind,sg,hook,still,cap,fixed) in enumerate(Y):
    tot=0.5+sum(dur(s)+0.25 for s in sg)
    for s in sg: segs[s]=SEG[s]
    nsh=max(4,min(6,round(tot/4.4))) if kind=="short" else (4 if tot>=11 else 3)
    per=tot/nsh; need=per+0.7; inrow=set(); imgs=[]
    for k in range(nsh):
        if k==(2 if nsh>=5 else 1) and still: imgs.append(still); still=None; continue
        fx=fixed.pop(0) if fixed else None
        if fx: inrow.add(fx[2:].split('@')[0])
        imgs.append(win(need,inrow,fx))
    if still: imgs.append(still)   # safety
    items.append({"id":iid,"kind":kind,"segs":sg,"hook":hook,"imgs":imgs,"file":f"zion_p8_{iid}.mp4","key":70+n,"end1":"More Zion history","end2":"Full documentary on YouTube","caption":cap,"credit":CR,"url":"","style":n%4})
json.dump({"focus":{},"trim":{},"items":items},open(f"{H}/tools/shorts_p8_spec.json","w"),indent=1,ensure_ascii=False)
json.dump([{"id":k,"text":v} for k,v in segs.items()],open(f"{H}/p8_segments.json","w"),indent=1,ensure_ascii=False)
for it in items: print(it["id"],it["kind"],round(sum(dur(s)+0.25 for s in it["segs"])+0.5,1),len(it["imgs"]),it["imgs"])
