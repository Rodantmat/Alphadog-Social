#!/usr/bin/env python3
import os
"""Grand Canyon batch 4: film Shorts + Stories from segments of Parts 1-3 that no Short/Story covers yet (ids prefixed p1_/p2_/p3_).
Own vertical clips first (V53/I37), ONE still per item (<=25%), windows continue after every earlier spec. Run from repo root:
  python3 content/grandcanyon/gen_shorts_gc4.py SEGDUR.json INDEXDIR   (INDEXDIR holds grandcanyon*/index.json of the footage branch)"""
import json,sys,re,os,glob
DUR=json.load(open(sys.argv[1])); IDXD=sys.argv[2]; H="content/grandcanyon"
sys.argv=[sys.argv[0],"p3",sys.argv[1]]
src=open(f"{H}/gen_shorts_gc.py").read()
clips=eval(re.search(r"clips=(\{.*?\})\nname2k",src,re.S).group(1))   # same clip table as the earlier parts
clips["HSB"]=("gc_hsb_5646",25.9)
# 2026-12-17 new own proxies (Jessi 2021-12 + 2023-07 trips, PC-pending Rodo clips); lengths = usable seconds (QA'd: luma>=45, motion, dHash-unique vs all park proxies)
NEW={"n_mc1":("gc_j21_marblecanyon_20211207195413",32.5),"n_mc2":("gc_j21_marblecanyon_20211207195528",36.0),"n_mc3":("gc_j21_marblecanyon_20211207195714",27.9),"n_gcd":("gc_j21_glencanyondamo_20211208155606",18.8),"n_wah":("gc_j23_wahweapoverloo_20230715081929",36.0),"n_hb2":("gc_j23_coconinocounty_20230714082827",17.1),"n_hb3":("gc_j23_coconinocounty_20230714082807",17.9),"n_hb4":("gc_edited_20211206144751",17.0),
"n_aw":("gc_j21_angelswindow_20211129193015",34.9),"n_dv1":("gc_j23_desertviewwatc_20230713134737",15.5),"n_dv2":("gc_j23_desertviewwatc_20230713140337",26.0),"n_dd1":("gc_j21_grandcanyondes_20211128165723",23.2),"n_dd2":("gc_j23_grandcanyondes_20230713121819",12.0),"n_dd3":("gc_j23_grandcanyondes_20230713134745",10.8),"n_gv1":("gc_j23_grandviewpoint_20230713123725",16.1),"n_gv2":("gc_j23_grandviewpoint_20230713123805",24.7),"n_gv3":("gc_j23_grandviewpoint_20230713124130",18.9),"n_lc":("gc_j21_littlecolorado_20211119164846",32.2),"n_hr":("gc_j21_houserockroad_20211207175950",29.4),
"n_bk1":("gc_j21_buckskingulch_20211207150602",36.0),"n_bk2":("gc_j21_buckskingulch_20211207152713",33.4),"n_bk3":("gc_j21_buckskingulch_20211207161101",26.3),"n_wp1":("gc_j23_wirepasstrailh_20230715101325",9.6),"n_wp2":("gc_j23_wirepasstrailh_20230715111323",10.0),"n_wp3":("gc_j23_wirepasstrailh_20230715111342",12.9),"n_an1":("gc_j21_antelopecanyon_20211209143116",6.8),"n_an2":("gc_j21_antelopecanyon_20211209143210",9.1),"n_an3":("gc_j21_antelopecanyon_20211209143305",6.2),"n_an4":("gc_j21_antelopecanyon_20211209143411",9.5),"n_an5":("gc_antelopecany_20211209143320",9.1),"n_an6":("gc_edited_20211209140839",9.9),"n_jf":("gc_j23_johnfordspoint_20230714160356",10.6)}
NEW.update({'n_an7': ('gc_j21_antelopecanyon_20211209143131', 9.3), 'n_gd2': ('gc_j21_glencanyondamo_20211208153249', 20.8), 'n_hb5': ('gc_j21_horseshoebend_20211206144813', 14.8), 'n_mc4': ('gc_j21_marblecanyon_20211207194854', 12.8), 'n_mc5': ('gc_j21_marblecanyon_20211207195143', 35.3), 'n_mv1': ('gc_j21_monumentvalley_20211210155408', 12.2), 'n_mv2': ('gc_j21_monumentvalley_20211210155707', 11.3), 'n_mv3': ('gc_j21_monumentvalley_20211210155916', 22.5), 'n_pg1': ('gc_j21_page_20211208182809', 36.0), 'n_sh1': ('gc_j21_studhorsepoint_20211206124925', 28.2), 'n_sh2': ('gc_j21_studhorsepoint_20211206133814', 36.0), 'n_sh3': ('gc_j21_studhorsepoint_20211206191729', 7.7)})
NEW["n_mv4"]=("gc_j21_monumentvalley_20211210150649",31.2)
clips.update(NEW)
name2k={v[0]:k for k,v in clips.items()}
cur={k:0.0 for k in clips}; uses={k:0 for k in clips}
for pf in ("shorts_p1_spec.json","shorts_p2_spec.json","shorts_p3_spec.json"):
    for it in json.load(open(f"{H}/{pf}"))["items"]:
        for x in it["imgs"]:
            m=re.match(r"V:([^@]+)@([\d.]+)",x)
            if m: k=name2k[m.group(1)]; cur[k]=max(cur[k],float(m.group(2))+6.1); uses[k]+=1
# Horseshoe Bend: the owner/wife stands in the first 5 s and last 3 s, so only the 6.0-21 s window is used (two windows 6.5 s apart)
cur["HSB"]=6.0
EXCL={"C","HSB"}   # gc_grandview is near-black; HSB is placed by hand
RIV=["n_mv4","n_mv1","n_mv2","n_mv3","n_sh1","n_mc5","n_gd2","n_mc4","n_hb5","n_mc1","n_mc3","n_gcd","n_hb2","n_wah","n_mc2","n_hb3","n_hb4","G","H","O","P","R","N","K","M","U","V","X","Y","a2","a5","a9","b1","b2","b3","a6","a7","c3","c4","c1","d3","d4","d5"]; RIM=["n_aw","n_dv2","n_gv3","n_dd1","n_gv2","n_lc","n_dv1","n_hr","n_gv1","n_dd2","n_dd3","A","B","D","E","L","S","Q","a4","a8","a1","d2"]; WALK=["n_pg1","n_sh2","n_sh3","n_an7","n_bk1","n_bk2","n_wp3","n_bk3","n_an4","n_wp1","n_wp2","n_an6","n_an2","n_an5","n_jf","n_an1","n_an3","I","J","N","F","K","P","Q","T","U","W","a1","a3","a7","c1","c2","d3","d4"]
inrow=set()
SPK={"gc_edited_20211206144751":[1.7,7.5,9.7],"gc_edited_20211209140839":[1.9,8.2],"gc_j21_glencanyondamo_20211208153249":[14.9,15.9,18.0],"gc_j21_glencanyondamo_20211208155606":[6.4],"gc_j21_marblecanyon_20211207195143":[29.3,29.9,31.1,31.5],"gc_j21_marblecanyon_20211207195714":[1.1],"gc_j21_monumentvalley_20211210150649":[26.7],"gc_j21_monumentvalley_20211210155707":[9.6],"gc_j21_studhorsepoint_20211206191729":[1.5],"gc_j23_coconinocounty_20230714082807":[3.2],"gc_j23_wahweapoverloo_20230715081929":[11.0,15.0]}
def eff(k,need):
    n=clips[k][0]; o=cur[k]
    for _ in range(6):
        hit=[t for t in (SPK.get(n,[]) if os.environ.get("GC_SPK") else []) if o-0.4<t<o+need+0.6]
        if not hit: break
        o=max(hit)+0.6
    return o
def win(order,need):
    cand=[k for k in list(order)+[c for c in clips if c not in order] if k not in inrow and k not in EXCL and eff(k,need)+need<=clips[k][1]-0.9]
    if not cand: raise SystemExit(f"no clip window left for {order[:3]} need {need:.1f}")
    k=min(cand,key=lambda k:(uses[k],list(order).index(k) if k in order else 99)); n,l=clips[k]; o=eff(k,need); cur[k]=o+max(need+0.8,6.1); uses[k]+=1; inrow.add(k); return f"V:{n}@{o:.1f}"
def hsb(need):
    o=cur["HSB"]; assert o+need<=21.5,(o,need); cur["HSB"]=o+max(need+0.8,6.1); uses["HSB"]+=1; return f"V:gc_hsb_5646@{o:.1f}"
IDX={}
for f in glob.glob(f"{IDXD}/grandcanyon*/index.json"):
    for i in json.load(open(f))["img"]: IDX[i["file"].split("/")[-1].rsplit(".",1)[0]]=i
def credit(x):
    i=IDX["commons_"+x]; a=re.sub(r"<[^>]+>","",(i.get("artist") or "")).strip()[:60]; lic=i.get("license","")
    return f"{a} ({lic})" if lic and "public" not in lic.lower() else f"{a or 'public domain'} (public domain)"
# id, kind, segs, hook, clip order, still (commons hash), caption, film part, hsb-first-clip?
I=[
("gs31","short",["p1_s020","p1_s021"],"The river was named for its color: red",RIV,"792a105d55","Before the dams the Colorado ran warm, red and muddy. Its name means colored red, and it carried so much sediment it worked like sandpaper. Into that river, in 1869, came a one-armed Civil War veteran named John Wesley Powell."),
("gs32","short",["p1_s013"],"1.2 billion years of rock, missing",RIM,"fb2cf11bc8","Geologists call it the Great Unconformity. The park describes about 1.2 billion years missing in places: mountains rose, wore away to nothing, and the evidence went with them."),
("gs33","short",["p1_s033","p1_s034"],"They were days from the end of the river",RIV,"31c70c02e6","The men who climbed out were only a few days from the end of the rapids. Powell went home a hero, and a few years later he made the journey again, this time with scientists and photographers."),
("gs34","short",["p2_s002"],"\"Leave it as it is\": then came the hotel",RIM,"57d72d18b4","In 1903 the President told the crowd the canyon should be left as it was. Within two years a luxury hotel was opening on that very rim, and a railroad had already brought the crowds."),
("gs35","short",["p2_s036","p2_s037"],"300 times the land, and still not the whole story",WALK,"e4ef5f0d30","The 1975 law recognized roughly 95,000 more acres of traditional use land. The trust land alone was more than 300 times the acreage assigned in 1882. It did not undo what had been lost, but it was a partial reversal."),
("gs36","short",["p2_s007"],"Bright Angel Trail: the canyon chose the route",WALK,"deeb01c885","The Bright Angel Trail follows natural breaks in the cliffs. Park Service materials say the route roughly matches a path used for thousands of years by Native people, and follows an older Havasupai route."),
("gs37","short",["p3_s028"],"A national monument with a name 17 syllables long",RIM,"ba3055cbbe","On 8 August 2023 a national monument was created next to the park: Baaj Nwaavjo I'tah Kukveni, or Ancestral Footprints of the Grand Canyon. It covers about 917,000 acres, with existing rights remaining."),
("gs38","short",["p3_s014"],"Only 5 to 20 percent of the sand is left",RIV,"9e518d9131","Researchers estimate that the river below Glen Canyon Dam now carries perhaps only five to twenty percent of the sand it historically did. Without that sand, beaches shrink, and the habitat they provide shrinks with them."),
("st31","story",["p1_s005"],"18 miles wide, a mile deep",RIM,"0ad1e92876","At its widest the canyon is 18 miles from rim to rim, about 10 on average, and roughly a mile deep."),
("st32","story",["p1_s019"],"The canyon is carried away grain by grain",RIV,"554e063e3d","Rock falls, rapids roll boulders, and every flood carries the canyon away a few grains at a time, down to the sea."),
("st33","story",["p1_s024"],"One boat smashed, a third of the food gone",RIV,"93e29ea394","Within weeks of launching in 1869, one boat was smashed in a rapid, and with it went a large part of the expedition's supplies, instruments and maps."),
("st34","story",["p2_s023"],"The woman who designed the rim",RIM,"9bbf2b6b7e","From 1902 to 1948 the chief architect and decorator for the Fred Harvey Company was Mary Colter. She designed buildings that looked as if they had grown out of the rock."),
("st35","story",["p2_s035"],"185,000 acres, finally in trust",WALK,"c47d8e3289","In 1975 Congress enlarged the Havasupai reservation: about 185,000 acres were placed in trust for the tribe."),
("st36","story",["p3_s010"],"1963: the gates close at Glen Canyon Dam",RIV,"5eb6a06b0c","In 1963 the gates were closed at Glen Canyon Dam, upstream of the Grand Canyon, and the water began to fill Lake Powell."),
("st37","story",["p3_s015"],"The fish that needed a muddy river",RIV,"0c60e1b5e3","Native fish like the humpback chub evolved in warm, muddy water. The park says the dam profoundly changed the ecosystem."),
("st38","story",["p3_s016"],"Opening the dam to build beaches",RIV,"325cb8fa55","In controlled releases called high-flow experiments, managers send a flood downstream to rebuild beaches from sand that has settled on the riverbed."),
]
film={"p1":"Part 1: Ten Men, Four Boats","p2":"Part 2: The People Who Were Already Home","p3":"Part 3: Leave It As It Is"}
out=[]
for iid,kind,segs,hook,order,still,cap in I:
    tot=0.5+sum(DUR[s]+0.25 for s in segs); n=max(4,min(6,round(tot/4.2))) if kind=="short" else 4
    per=(tot-0.5)/n; need=per+0.7; inrow.clear(); imgs=[]
    for k in range(n):
        if k==(2 if n>=5 else 3): imgs.append("commons_"+still)
        elif iid=="gs38" and k==0: imgs.append(hsb(need))
        elif iid=="st38" and k==0: imgs.append(hsb(need))
        else: imgs.append(win(order,need))
    p=segs[0][:2]
    out.append({"id":iid,"kind":kind,"segs":segs,"hook":hook,"imgs":imgs,"file":f"gc_p4_{iid}.mp4","key":31+len(out),"end1":f"Grand Canyon, {film[p].split(':')[0]}","end2":"Full documentary on YouTube","caption":cap,"url":"","film":p,"credit":f"Photo: {credit(still)}. Video: the creator's own footage.","style":len(out)%4})
json.dump({"focus":{},"items":out},open(f"{H}/shorts_p4_spec.json","w"),indent=1,ensure_ascii=False)
segs={}
for p in (1,2,3):
    for s in json.load(open(f"{H}/p{p}_segments.json")): segs[f"p{p}_{s['id']}"]=s["text"]
used=sorted({s for o in out for s in o["segs"]})
json.dump([{"id":k,"text":segs[k]} for k in used],open(f"{H}/p4_segments.json","w"),indent=1,ensure_ascii=False)
for o in out: print(o["id"],round(sum(DUR[s]+0.25 for s in o["segs"])+0.5+(2.5 if o["kind"]=="story" else 3.0),1),o["imgs"])
