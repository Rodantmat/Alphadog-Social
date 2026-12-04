#!/usr/bin/env python3
"""Generate shorts_<part>_spec.json (Grand Canyon p2/p3 Shorts + Stories). usage: gen_shorts_gc.py p2|p3 segdur.json
Own vertical clips first (V53/I37); cursors continue after windows used by earlier specs."""
import json,sys,re,os
PART=sys.argv[1]; DUR=json.load(open(sys.argv[2])); H=os.path.dirname(os.path.abspath(__file__))
clips={"A":("gc_bright_angel_pt",15.8),"B":("gc_desert_view",15.8),"C":("gc_grandview",16.4),"D":("gc_moran",15.4),"E":("gc_point_imperial",15.8),
"F":("gc_plateau_deer",16.8),"G":("gc_r2r_5444",14.7),"H":("gc_r2r_5465",14.0),"I":("gc_dinotracks",34.0),"J":("gc_petroglyphs",22.6),
"K":("gc_plateau_5520",16.8),"L":("gc_moran_5173",25.0),"M":("gc_bright_154133",26.9),"N":("gc_r2r_124557",34.2),"O":("gc_ribbon_5354",14.4),"P":("gc_r2r_5435",15.6),"Q":("gc_northrim_5329",16.7),"R":("gc_ribbon_5358",10.7),"S":("gc_moran_195447",25.0),"T":("gc_r2r_154511",34.0),"U":("gc_r2r_164440",20.8),
"V":("gc_ribbon_5361",21.8),"a1":("gc_r2r_134254",16.8),"a2":("gc_r2r_150640",16.0),"a3":("gc_r2r_163302",9.0),"a4":("gc_r2r_190154",16.4),"a5":("gc_r2r_191141",15.8),"a6":("gc_r2r_211130130716",16.0),"a7":("gc_r2r_211130134751",16.8),"a8":("gc_r2r_211130144259",15.8),"a9":("gc_r2r_211201134150",15.7),"b1":("gc_r2r_211201134230",10.6),"b2":("gc_r2r_211201134552",14.8),"b3":("gc_r2r_211201142845",14.0),"W":("gc_petro_5577",22.6),"X":("gc_ribbon_5379",10.4),"Y":("gc_r2r_5436",10.6),"c1":("gc_ribbon_5344",15.8),"c2":("gc_ribbon_5395",9.0),"c3":("gc_r2r_5488",16.4),"c4":("gc_r2r_5490",15.8),"c5":("gc_r2r_211130164440",20.8),"d1":("gc_moran_195447",25.0),"d2":("gc_pimp_5262",15.8),"d3":("gc_ribbon_152037",14.8),"d4":("gc_ribbon_152241",21.8),"d5":("gc_r2r_211130143342",13.1)}
name2k={v[0]:k for k,v in clips.items()}
cur={k:0.0 for k in clips}; uses={k:0 for k in clips}; inrow=set()
prev=["shorts_p1_spec.json"]+(["shorts_p2_spec.json"] if PART=="p3" else [])
for pf in prev:
    for it in json.load(open(f"{H}/{pf}"))["items"]:
        for x in it["imgs"]:
            m=re.match(r"V:([^@]+)@([\d.]+)",x)
            if m: k=name2k[m.group(1)]; cur[k]=max(cur[k],float(m.group(2))+6.1); uses[k]+=1
def win(order,need):
    cand=[k for k in list(order)+[c for c in clips if c not in order] if k not in inrow and k!="C" and cur[k]+need<=clips[k][1]-0.9]
    if not cand: raise SystemExit(f"no clip window left for {order} need {need:.1f}")
    pr=lambda k:(uses[k], list(order).index(k) if k in order else 99)
    k=min(cand,key=pr); n,l=clips[k]; o=cur[k]; cur[k]+=max(need+0.8,6.1); uses[k]+=1; inrow.add(k); return f"V:{n}@{o:.1f}"
RIV=["G","H","O","P","R","N","K","M","U","V","X","Y","a2","a5","a9","b1","b2","b3","a6","a7","c3","c4","c1","c5","d3","d4","d5"]; RIM=["A","B","C","D","E","L","S","Q","a4","a8","a1","d1","d2"]; WALK=["I","J","N","F","K","P","Q","T","U","W","a1","a3","a7","c1","c5","c2","d3","d4","d1"]
ST={}
if PART=="p2":
    ST={k:"commons_"+v for k,v in {"mile":"8bdc6d25b2","m2":"07d66b91fc","m3":"303bb479e8","h1":"fe4b07f1a8","h2":"a0fc78ff00","h3":"d665722ab3","t1":"ff96cccf32","t2":"af4f55795e","t3":"ca2f0e59be","k1":"84f415db10","k2":"94b92bd16e","k3":"351d9f45d7","l1":"4ce8565750","l2":"90aa2243cc","c1":"c751f4865f","c2":"6f40b6eaba","w1":"d3dbc61ecd","w2":"b615f0b6ab","v1":"c31e9fd372","v2":"dcb9e9aae7","s1":"e500ee36ca","s2":"dc571ef53d"}.items()}
    items=[
("gs11","short",["s004","s005"],"Almost 12,000 years of people. Then came the maps.",RIM,["mile","m2","m3"],"The oldest human artifacts found in the Grand Canyon area are nearly 12,000 years old, and eleven tribes are traditionally associated with the canyon today."),
("gs12","short",["s013"],"518 acres for a whole people",WALK,["h1","h2"],"In 1882 the government set aside a Havasupai reservation of roughly 518 acres, for a people whose homeland spanned much of the canyon and plateau."),
("gs13","short",["s019","s020"],"They built the most luxurious hotel west of the Mississippi",RIM,["t1","t2","t3"],"The Santa Fe Railway partnered with the Fred Harvey Company, and El Tovar opened on the rim in 1905."),
("gs14","short",["s029","s030"],"The brothers who filmed the river and got shut out",WALK,["k1","s1","s2"],"Emery and Ellsworth Kolb filmed the Colorado River through the canyon, then were stopped from showing the film at their rim studio."),
("st11","story",["s016"],"September 17, 1901: the first train",RIM,["l1","l2"],"On 17 September 1901 the first train rolled from Williams to the South Rim of the Grand Canyon."),
("st12","story",["s024"],"Hopi House, Hermit's Rest, the Watchtower",RIM,["c1","c2"],"The Park Service credits architect Mary Colter with Hopi House (1905), Hermit's Rest and Lookout Studio (1914) and the Desert View Watchtower (1932)."),
("st13","story",["s009"],"A dollar a rider for the trail",WALK,["w1","w2"],"In 1903 Ralph Cameron began charging a dollar per rider on the Bright Angel Trail. The Park Service took over the trail in 1928."),
("st14","story",["s010"],"People of the blue-green waters",RIV,["v1","h3"],"Havasupai means people of the blue-green waters, in their language."),
]
else:
    ST={k:"commons_"+v for k,v in {"i1":"c1f5d585e8","i2":"a730527e8c","i3":"0efd3f0ac0","d1":"ceb90c123a","d2":"45df566b60","d3":"09ad32ff5a","c1":"23ad4c4a93","c2":"afd710e95f","c3":"e125fafbb8","b1":"e0bbe4eeb9","b2":"1eedd9ffcc","f1":"e96706f743","f2":"f43a5df3bb","p1":"85fe6c07fd","p2":"513a082490","m1":"c2a458c9cf","m2":"a217211c78"}.items()}
    items=[
("gs21","short",["s002","s003"],"Two airliners. One canyon. 128 lives.",RIM,["i1","i2","i3"],"On 30 June 1956 a TWA Super Constellation and a United DC-7 collided over the Grand Canyon at about 21,000 feet. All 128 people aboard both planes died."),
("gs22","short",["s011"],"The river that went cold",RIV,["d1","d2"],"Below Glen Canyon Dam, the Colorado now runs year-round within a few degrees of 46 degrees Fahrenheit, once a warm, muddy river."),
("gs23","short",["s017","s018"],"22 condors left in the world",WALK,["c1","c2","c3"],"In 1987 only 22 California condors were left, and the last wild one was captured that spring. Captive-bred condors were released at Vermilion Cliffs in December 1996."),
("st21","story",["s004"],"70 aboard one plane, 58 on the other",RIM,["b1","b2"],"Seventy people were aboard the TWA flight and 58 aboard the United flight. There were no survivors."),
("st22","story",["s007"],"How a crash created the FAA",RIV,["f1","f2"],"In August 1958 Congress passed the Federal Aviation Act, creating the Federal Aviation Agency. Its records call the Grand Canyon collision a major factor."),
("st23","story",["s019"],"A nine-and-a-half-foot wingspan",WALK,["p1","p2"],"California condors, with wingspans of 9.5 feet, again ride the thermals above the Grand Canyon. Lead poisoning is their greatest threat."),
("st24","story",["s024"],"4 million pounds of uranium oxide",RIV,["m1","m2"],"The Orphan Mine on the South Rim produced more than 4 million pounds of uranium oxide before it closed in 1969."),
]
IDX={}
for f in ("/tmp/gc_index.json","/tmp/gc3_index.json","/tmp/gc5_index.json"):
    if os.path.exists(f):
        for i in json.load(open(f))["img"]: IDX[i["file"].split("/")[-1].rsplit(".",1)[0]]=i
def credit(imgs):
    L=[]
    for x in imgs:
        if x.startswith("V:"): continue
        i=IDX[x]; a=re.sub(r"<[^>]+>","",(i.get("artist") or "")).strip()[:60]; lic=i.get("license","")
        L.append(f"{a} ({lic})" if lic and "public" not in lic.lower() else f"{a or 'public domain'} (public domain)")
    return "Photos: "+"; ".join(L)+". Video: the creator's own footage."
out=[]
for iid,kind,segs,hook,order,stills,cap in items:
    tot=sum(DUR[PART+s] for s in segs); n=max(4,min(6,round(tot/4.2))) if kind=="short" else 4
    per=tot/n; need=per+0.7; imgs=[]; inrow.clear()
    si=0
    for k in range(n):
        if k==(2 if n>=5 else 3) and si<len(stills): imgs.append(ST[stills[si]]); si+=1
        else: imgs.append(win(order,need))
    out.append({"id":iid,"kind":kind,"segs":segs,"hook":hook,"imgs":imgs,"file":f"gc_{PART}_{iid}.mp4","key":30,"end1":f"Grand Canyon, Part {PART[1]}","end2":"Full documentary on YouTube","caption":cap,"url":"","credit":credit(imgs),"style":len(out)%4})
json.dump({"focus":{},"items":out},open(f"{H}/shorts_{PART}_spec.json","w"),indent=1)
for o in out: print(o["id"],round(sum(DUR[PART+s] for s in o["segs"]),1),o["imgs"])
