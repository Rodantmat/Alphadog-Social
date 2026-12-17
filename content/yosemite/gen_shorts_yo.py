#!/usr/bin/env python3
"""Generate shorts_p1_spec.json (Yosemite Part 1: 7 Shorts + 7 Stories) from narration durations; own clip first (V53/I37). usage: gen_shorts_yo.py segdur.json"""
import json,sys,subprocess,os
DUR=json.load(open(sys.argv[1]))
OWN="content/yosemite/own/clips"
def d(n): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{OWN}/yo_j_{n}.mp4"],capture_output=True,text=True).stdout)
G={"EL":["tunnelview_20231010141604","tunnelview_20201126141145","yosemitevalley_20201126092145","yosemitelodge_20201126093408","happyisles_20231008163534","curryvillage_20231004101126"],
"HD":["halfdome_20231008130029","halfdome_20231008130402","halfdome_20231008130612","subdome_20231008132800","halfdome_20231008122706","subdome_20231008132412","halfdome_20231008130422"],
"FALL":["vernalfall_20201126113714","vernalfall_20201126110716","bunnellcascade_20231007151825","bunnellcascade_20231007152904","bunnellcascade_20231007151322","wapamafalls_20231012151535","wapamafalls_20231012150711","wapamafalls_20231012151203"],
"VAL":["happyisles_20201126131539","happyisles_20201126131512","curryvillage_20231004100312","yosemitelodge_20201126093408","glacierpointro_20231004092911","glacierpointro_20231004092413","washburnpoint_20231004094552"],
"HIGH":["lowerottowayla_20231005162620","lowerottowayla_20231005162922","lowerottowayla_20231005153917","washburnlake_20231007104846","tiogaroad_20231014095445","tiogaroad_20231014092020","tiogaroad_20231014091916"],
"MISC":["mariposacounty_20231008113639","mariposacounty_20231008124454","mariposacounty_20231007135343","mariposacounty_20231004135015","mariposacounty_20231007114930","maderacounty_20231007091952","maderacounty_20231014145300","maderacounty_20231014144511","yosemitetunnel_20231003145227","yosemitetunnel_20231003150044","tiogaroad_20231014091810","tiogaroad_20231014092323","maderacounty_20231006103933","maderacounty_20231007110137"],
"DAM":["oshaughnessyda_20231012141615","oshaughnessyda_20231012141742","oshaughnessyda_20231012141209","oshaughnessyda_20231012140820","wapamafalls_20231012150352","yosemitetunnel_20231003150111"]}
LEN={}
for g in G.values():
    for n in g: LEN.setdefault(n,d(n))
used=set()
def win(order,need):
    for g in list(order)+[x for x in G if x not in order]:
        for n in G[g]:
            if n not in used and LEN[n]>=need+0.3: used.add(n); return f"V:yo_j_{n}@0.0"
    raise SystemExit(f"no clip for {order} need {need:.1f}")
ST={"cap":"commons_d5d83981d8","tunnel":"commons_f26d4db314","half":"commons_ef5fd5c258","sent":"commons_2b8d905b07","paint":"loc_d42ebab054","muir":"loc_9efd16947f","gp":"commons_9bbdb4e988","nev":"commons_c1d29de82e","db":"commons_db9ba6b785","ansel":"commons_35f4257b61","valley":"commons_59f10b8dcc","el2":"commons_28b0713e0a","sent2":"commons_0f38c1495b","hd10":"commons_8d7f7c071b"}
items=[
("yos1","short",["s001","s002"],"Three hours, fifty-six minutes. No rope.",["EL","HD"],"cap","On 3 June 2017 Alex Honnold climbed El Capitan, a granite wall about 3,600 feet tall, with no rope. It took him 3 hours and 56 minutes."),
("yos2","short",["s010","s011"],"The U-shape is the fingerprint of a glacier",["HD","FALL"],"sent","Yosemite Valley's flat floor and steep walls were scraped out by glaciers that poured down the river canyons during the ice ages."),
("yos3","short",["s009","s015"],"Half Dome: about 4,700 feet. Yosemite Falls: 2,425.",["HD","FALL"],"half","Half Dome rises about 4,700 feet from its base, and Yosemite Falls drops 2,425 feet in three stages."),
("yos4","short",["s017","s020"],"The valley was never empty",["VAL","EL"],"ansel","The Ahwahneechee, a tribelet of the Southern Sierra Miwok, lived in Yosemite Valley long before it had its current name. For everything that followed, the valley was a home."),
("yos5","short",["s024","s025"],"Where does the word Yosemite come from?",["FALL","HIGH"],"paint","Lafayette Bunnell suggested the name Yosemite in 1851. It came from what neighboring people called the Ahwahneechee, and historians still disagree on its exact meaning."),
("yos6","short",["s030","s031"],"Signed in the middle of the Civil War",["EL","VAL"],"tunnel","On 30 June 1864 President Abraham Lincoln signed the Yosemite Grant, handing the valley and the Mariposa Grove to California for public use, resort and recreation."),
("yos7","short",["s033","s034"],"The guardian who lived to 96",["HIGH","VAL"],"muir","In 1866 California appointed Galen Clark guardian of the Yosemite Grant, often called the first park ranger in the country. He died in 1910 at the age of 96."),
("yot1","story",["s004"],"How Yosemite was made",["HD","EL"],"valley","Part 1 of our Yosemite series: how the valley was made, and who lived inside it long before anyone gave it a name on a map."),
("yot2","story",["s008"],"Nearly 1,200 square miles",["HIGH","EL"],"el2","Yosemite National Park covers nearly 1,200 square miles, from under 2,000 feet above sea level to more than 13,000 feet at the summit of Mount Lyell."),
("yot3","story",["s013"],"The meadows were once a lake",["VAL","EL"],"nev","Geologists think the melting ice left a lake that slowly filled with sediment and became the flat meadows where visitors walk today."),
("yot4","story",["s019"],"Seven tribes are associated with Yosemite",["VAL","HD"],"gp","The National Park Service says people have lived in this region for thousands of years. Today seven tribes are formally associated with Yosemite."),
("yot5","story",["s026"],"The Ahwahneechee were driven out",["FALL","HD"],"sent2","The Park Service notes that by 1910 most of the original Ahwahneechee inhabitants were dead or missing."),
("yot6","story",["s032"],"It was the idea of a national park",["EL","HD"],"db","The 1864 Yosemite Grant was the first time the federal government set land aside expressly so the public could enjoy it. It was not yet a national park, but it was the idea of one."),
("yot7","story",["s037"],"The man who said glaciers did it",["HIGH","FALL"],"hd10","John Muir arrived in 1868 and argued that glaciers had carved Yosemite Valley, against the state geologist, who believed the floor had collapsed."),
]
IDX={}
for i in json.load(open("content/yosemite/web_images_index.json")): IDX[i["file"].split("/")[-1].rsplit(".",1)[0]]=i
def credit(imgs):
    L=[]
    for x in imgs:
        if x.startswith("V:"): continue
        i=IDX[x]; a=(i.get("artist") or "").replace("<","").strip()[:60]; lic=i.get("license","")
        L.append(f"{a} ({lic})" if lic and "public" not in lic.lower() and "LoC" not in lic else f"{a or 'Library of Congress'} (public domain)")
    return ("Photo: "+"; ".join(L)+". " if L else "")+"Video: the creator's own footage."
out=[]
for iid,kind,segs,hook,order,still,cap in items:
    tot=sum(DUR[s] for s in segs); n=max(4,min(6,round(tot/4.2))) if kind=="short" else 4
    need=tot/n+0.7; imgs=[]
    for k in range(n):
        imgs.append(ST[still] if k==(1 if kind=="short" else 2) else win(order,need))
    out.append({"id":iid,"kind":kind,"segs":segs,"hook":hook,"imgs":imgs,"file":f"yo_p1_{iid}.mp4","key":30,"end1":"Yosemite, Part 1","end2":"Full documentary on YouTube","caption":cap,"url":"","credit":credit(imgs),"style":len(out)%4})
json.dump({"focus":{},"items":out},open("content/yosemite/shorts_p1_spec.json","w"),indent=1)
for o in out: print(o["id"],round(sum(DUR[s] for s in o["segs"]),1),o["imgs"])
