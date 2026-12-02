#!/usr/bin/env python3
"""Generate shorts_p1_spec.json (Grand Canyon Part 1 Shorts + Stories) from the film's segment durations, own clips first (V53/I37)."""
import json,sys
DUR=json.load(open("/tmp/segdur.json")) if len(sys.argv)<2 else json.load(open(sys.argv[1]))
clips={"A":("gc_bright_angel_pt",15.8),"B":("gc_desert_view",15.8),"C":("gc_grandview",16.4),"D":("gc_moran",15.4),"E":("gc_point_imperial",15.8),
"F":("gc_plateau_deer",16.8),"G":("gc_r2r_5444",14.7),"H":("gc_r2r_5465",14.0),"I":("gc_dinotracks",34.0),"J":("gc_petroglyphs",22.6),
"K":("gc_plateau_5520",16.8),"L":("gc_moran_5173",25.0),"M":("gc_bright_154133",26.9),"N":("gc_r2r_124557",34.2),"O":("gc_ribbon_5354",14.4),"P":("gc_r2r_5435",15.6),"Q":("gc_northrim_5329",16.7),"R":("gc_ribbon_5358",10.7),"S":("gc_moran_195447",25.0),"T":("gc_r2r_154511",34.0),"U":("gc_r2r_164440",20.8)}
cur={k:0.0 for k in clips}
uses={k:0 for k in clips}; inrow=set()
def win(order,need):
    cand=[k for k in list(order)+[c for c in clips if c not in order] if k not in inrow and cur[k]+need<=clips[k][1]-0.2]
    if not cand: raise SystemExit(f"no clip window left for {order} need {need:.1f}")
    pr=lambda k:(uses[k], list(order).index(k) if k in order else 99)
    k=min(cand,key=pr); n,l=clips[k]; o=cur[k]; cur[k]+=max(need+0.8,6.1); uses[k]+=1; inrow.add(k); return f"V:{n}@{o:.1f}"
ST={"rope":"commons_e20e72b08e","layers":"commons_c0e52a9340","kayak":"commons_31c70c02e6","kayak2":"commons_7b7d713e19","lava":"commons_ce0d899feb",
"iss":"commons_0f16cf2552","hopi":"commons_d5aca464bb","river":"commons_17027b21c0","sunrise":"commons_95cc5bdc39","west":"commons_ba3055cbbe","vishnu":"commons_8c0461af9e","watch":"commons_4c545c89a4","luft":"commons_975a9de16d","dem":"commons_f596085295","inv":"commons_f89d4d8b55","plateau":"commons_48c92efc0f","lcr":"commons_a7bc26bec9","gc2":"commons_a59c4529da"}
RIV="GHOPRNKMU"; RIM="ABCDELMSQ"; WALK="IJNFKPQTU"
items=[
("gs1","short",["s002","s003"],"Three men walked out of the canyon. They never arrived.",RIV,"rope","In 1869 ten men set out down the Green River into an unmapped Grand Canyon. Three of them left the expedition on foot and were never seen again."),
("gs2","short",["s015","s016"],"The rim was once a sea floor. So who cut the canyon?",RIM,"layers","The Kaibab Limestone that forms the Grand Canyon's rim was laid down about 270 million years ago on the floor of a shallow sea. How the river cut through it is still debated."),
("gs3","short",["s030","s031"],"The rapid where the crew split in two",RIV,"lava","On 28 August 1869 three of Powell's men left the river at what is now called Separation Rapid. Powell and the rest ran it and survived."),
("gs4","short",["s032"],"They walked away and vanished",WALK,"luft","Oramel Howland, Seneca Howland and William Dunn were never seen again after leaving Powell's 1869 expedition. What happened to them is still uncertain."),
("gs5","short",["s004"],"277 miles long",RIM,"iss","The Grand Canyon runs about 277 miles along the Colorado River."),
("gs6","short",["s007","s008"],"Almost 5 million visits. Most never leave the rim.",RIM,"hopi","Grand Canyon National Park counted 4,919,163 recreation visits in 2024. Most of the canyon is seen by almost nobody."),
("gs7","short",["s037","s038"],"From a blank on the map to a national park",WALK,"kayak2","Powell gave the canyon a map, the Kolb brothers gave it a face, and the Grand Canyon became a national park on 26 February 1919."),
("st1","story",["s009"],"232 rescues in one year",RIM,"watch","Grand Canyon National Park recorded 232 search and rescue incidents in 2025."),
("st2","story",["s017"],"How old is the river?",RIV,"river","The standard estimate: the Colorado River carved the main canyon over the last 5 to 6 million years. Scientists still debate it."),
("st3","story",["s022"],"The one-armed explorer",WALK,"plateau","John Wesley Powell lost his right arm at Shiloh, then led the first recorded run through the Grand Canyon in 1869."),
("st4","story",["s026"],"August 1869: food spoiling",RIV,"lcr","By August 1869 Powell's crew had reached the head of the Grand Canyon with spoiled food and rotting clothes."),
("st5","story",["s035"],"Two brothers filmed the river",RIM,"sunrise","In 1911-12 Emery and Ellsworth Kolb ran the Colorado through the Grand Canyon with cameras, a trip of about 101 days."),
("st6","story",["s040"],"The river that changed color",RIV,"gc2","Before Glen Canyon Dam closed in 1963, the Colorado ran warm, red and muddy. Now it runs cold and clear."),
("st7","story",["s011"],"1.8 billion years old",RIM,"vishnu","The dark Vishnu Basement Rocks at the bottom of the Grand Canyon are about 1.8 billion years old."),
]
IDX={}
for f in ("/tmp/gc_index.json","/tmp/gc3_index.json"):
    for i in json.load(open(f))["img"]: IDX[i["file"].split("/")[-1].rsplit(".",1)[0]]=i
def credit(imgs):
    L=[]
    for x in imgs:
        if x.startswith("V:"): continue
        i=IDX[x]; a=(i.get("artist") or "").replace("<","").strip()[:60]; lic=i.get("license","")
        L.append(f"{a} ({lic})" if lic and "public" not in lic.lower() else f"{a or 'public domain'} (public domain)")
    return "Photos: "+"; ".join(L)+". Video: the creator's own footage."
out=[]
for iid,kind,segs,hook,order,still,cap in items:
    tot=sum(DUR[s] for s in segs); n=max(4,min(6,round(tot/4.2))) if kind=="short" else 4
    per=tot/n; need=per+0.7
    imgs=[]; inrow.clear()
    for k in range(n):
        if k==(1 if kind=="short" else 2): imgs.append(ST[still])
        else: imgs.append(win(order,need))
    out.append({"id":iid,"kind":kind,"segs":segs,"hook":hook,"imgs":imgs,"file":f"gc_p1_{iid}.mp4","key":30,"end1":"Grand Canyon, Part 1","end2":"Full documentary on YouTube","caption":cap,"url":"","credit":credit(imgs),"style":len(out)%4})
json.dump({"focus":{},"items":out},open("shorts_p1_spec.json","w"),indent=1)
for o in out: print(o["id"],o["imgs"])
