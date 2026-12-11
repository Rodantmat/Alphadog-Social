#!/usr/bin/env python3
"""Generate shorts_p7_spec.json + p7_segments.json (Zion film Shorts/Stories from film segments no Short covers yet; own Narrows clips zxn_*).
usage: gen_shorts_p7.py NARR_DIR(with p1_s016.m4a ...)   (run from repo root)"""
import json,sys,subprocess,os,re
NARR=sys.argv[1]; H="content/zion"
SEG={}
for p in (1,2,3,6):
    for s in json.load(open(f"{H}/p{p}_segments.json")): SEG[f"p{p}_{s['id']}"]=s["text"]
def dur(sid): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{NARR}/{sid}.m4a"],capture_output=True,text=True).stdout)
L={l.split()[0]:float(l.split()[1]) for l in open("/tmp/zclips.txt")}
CL=[k for k in L]
cur={k:0.0 for k in CL}; uses={k:0 for k in CL}
STEP=6.05
def win(need,inrow,fixed=None):
    if fixed: return fixed
    cand=[k for k in CL if k not in inrow and cur[k]+need<=L[k]-0.9]
    if not cand: raise SystemExit(f"no window for need {need:.1f}")
    k=min(cand,key=lambda k:(uses[k],cur[k])); o=cur[k]; cur[k]+=max(need+0.6,STEP); uses[k]+=1; inrow.add(k); return f"V:{k}@{o:.2f}"
Y=[ # id,kind,segs,hook,still,caption,fixed leading windows
("z7s1","short",["p1_s016"],"The hike where the trail is the river","z2_usgs_narrows_1910","Geologist Grove Karl Gilbert, who came through in 1872 with the Wheeler Survey, is credited with naming the Narrows. In places the river between walls a thousand feet high is only 20 to 30 feet wide.",[]),
("z7s2","short",["p1_s019","p1_s020"],"A flood under a blue sky","z1_nps_river_2019_b","The park closes the Narrows when the river runs above 150 cubic feet per second, and whenever a flash flood warning is in effect. Rain can fall miles away, out of sight, and the flood arrives under a blue sky.",[]),
("z7s3","short",["p1_s032"],"The microbe that builds the desert","z1_nps_cyano_mat","Cyanobacteria help form the dark crust on Zion's soil, the living skin that holds the sand together. In the soil, they build the desert. In the river, in the wrong conditions, they turn toxic.",[]),
("z7s4","short",["p2_s014","p2_s015"],"A mountain fell at 112 miles per hour","z2_npg_sentinel_slide_color_1","Models suggest the Zion rockslide averaged about 112 miles per hour. The main mass crossed the canyon in about 20 seconds, and left a dam about two miles long and, in places, about 650 feet thick.",[]),
("z7s5","short",["p2_s036","p2_s037"],"From 200 to 4,500 cubic feet per second","z2_npg_flood_damage_wall_1963","In 1998 a flash flood sent the Virgin River from 200 to 4,500 cubic feet per second and damaged the scenic drive at the old slide. The dam from 4,800 years ago is still there, and the river is still cutting into it.",[]),
("z7s6","short",["p2_s039"],"Four ways a cliff lets go","z2_nps_historic_rockfall_dust","Water seeps into cracks and freezes, wedging them apart. The sun heats the rock by day and it cools at night. Floods undercut the cliffs from below. And sometimes, as the park itself says, rocks just fall.",[]),
("z7s7","short",["p2_s043"],"The trail that closed twice","z2_nps_weeping_rock_dust_2023","The Weeping Rock Trail stayed closed for three years after the 2019 rockfall and reopened in November 2022. A year later another slab fell near the same spot and it closed again, until September 2025.",[]),
("z7s8","short",["p2_s021"],"Creating paradise through cataclysm","z2_npg_scenic_drive_1941","The meadows, the cottonwoods, the road and the lodge lawn of Zion Canyon all sit on a lake that filled itself in. Geologist Jeff Moore called it creating paradise through cataclysm.",[]),
("z7s9","short",["p2_s011"],"How scientists dated a mountain collapse","z2_npg_sentinel_slide_color_2","University of Utah researchers dated the Zion slide using beryllium-10, a rare form of the element that builds up in rock exposed to cosmic rays. Boulders the slide left behind gave an age of about 4,800 years, give or take 400.",[]),
("z7s10","short",["p2_s018"],"The lake that cut through its own dam","z2_npg_sinawava_area_1963","The lake cut into the crest of its dam and dropped to a lower, steadier level. It shrank to about 1.2 square miles, but still reached more than four miles up the canyon, to the Temple of Sinawava.",[]),
("z7t1","story",["p1_s013"],"Rappelling into the Narrows","commons_f1187fcb0f","Side canyons like Mystery Canyon drop straight into the Narrows over waterfalls. Canyoneers rappel down them with ropes.",["V:myst_a@6.10","V:myst_d@6.10"]),
("z7t2","story",["p1_s031"],"Never let a dog drink from the river","z1_nps_cyano_rock","The park monitors its streams for toxic cyanobacteria, from the Narrows and the Emerald Pools to the Subway. Don't drink the water untreated, don't touch or swallow the algae, and never let a dog drink from the river.",[]),
("z7t3","story",["p2_s009"],"Among the highest sandstone cliffs on Earth","z2_usgs_cable_lumber_wall_1910","The walls of Zion Canyon rise two to three thousand feet above the canyon floor. The Park Service counts them among the highest sandstone cliffs on Earth.",["V:narrows_a@6.10","V:narrows_g@6.10"]),
("z7t4","story",["p2_s035"],"22 hours to carve a way out","z2_npg_road_rockslide_1979_a","After the 1995 slide, crews carved an emergency detour road out of the canyon's east wall in about 22 hours. On the night of April 13 the people stuck at the lodge were finally able to leave.",[]),
("z7t5","story",["p2_s016"],"A lake filled the canyon","z2_npg_canyon_floor_patriarchs_1928","The Virgin River backed up behind the rubble and the canyon began to fill. Researchers estimate the lake reached its first high point within about five to ten years.",[]),
("z7t6","story",["p2_s024"],"Ten tent cabins where the lodge stands","z2_npg_utah_parks_bus_1950","In 1917 the first road for cars reached deep into Zion Canyon, and a tent camp opened on the old lakebed. It had ten tent cabins, right where the lodge stands today.",[]),
("z7t7","story",["p2_s044"],"Rockfall can happen at any time","z2_nps_weeping_rock_rockfall_2019","After the second fall at Weeping Rock, superintendent Jeff Bradybaugh said rockfall can happen at any time in this highly erosive landscape.",[]),
("z7t8","story",["p2_s022"],"Almost half the dam is already gone","z2_npg_slide_area_wall_1942","The researchers estimate that about 45 percent of the slide's debris is already gone, carried off by the Virgin River.",[]),
("z7t9","story",["p2_s038"],"Impossible to predict","z2_npg_rockfall_residence_1969","The Park Service puts it plainly: in Zion, rocks fall, frequently, and it is impossible to predict when or where the next one will happen.",[]),
("z7t10","story",["p1_s034"],"Only an angel could land there","commons_b2e77e39e1","In 1916 a visiting minister named a narrow fin of rock standing high above the canyon. Only an angel, the story goes, could land on it. The name stuck: Angels Landing.",["V:al_deerA@6.10","V:al_deerB@6.10"]),
]
CR="Video: the channel's own footage from Zion (2021). Photos: NPS/NPGallery, USGS and Wikimedia Commons (public domain, CC0)."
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
    items.append({"id":iid,"kind":kind,"segs":sg,"hook":hook,"imgs":imgs,"file":f"zion_p7_{iid}.mp4","key":50+n,"end1":"More Zion history","end2":"Full documentary on YouTube","caption":cap,"credit":CR,"url":"","style":n%4})
json.dump({"focus":{},"trim":{},"items":items},open(f"{H}/tools/shorts_p7_spec.json","w"),indent=1,ensure_ascii=False)
json.dump([{"id":k,"text":v} for k,v in segs.items()],open(f"{H}/p7_segments.json","w"),indent=1,ensure_ascii=False)
for it in items: print(it["id"],it["kind"],round(sum(dur(s)+0.25 for s in it["segs"])+0.5,1),len(it["imgs"]),it["imgs"])
