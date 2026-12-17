#!/usr/bin/env python3
"""Yosemite Part 2 / Part 3 / full-film pack: --metas DIR PART (YouTube Shorts metas of one part's Shorts) / --queue (append IG/FB reels+stories and TikTok backlog for all three, idempotent).
env START_SHORT (ISO, 01:00Z or 20:00Z; reels alternate 01:00/20:00) and START_STORY (02:00Z or 19:00Z; stories alternate 02:00/19:00)."""
import json, sys, os, datetime as dt
H="content/yosemite"; YT={"p2":"p2HPcGsLNyQ","p3":"2dYBfdbyqs4","p4":"26DDUPfj3Nk"}
LAB={"p2":("Part 2: The Man With the Notebook","yosemite2"),"p3":("Part 3: Let the Fire Fall","yosemite3"),"p4":("the full film","yosemite4")}
def url(p): return "https://youtu.be/"+YT[p]
def z(d): return d.strftime("%Y-%m-%dT%H:%M:%SZ")
def P(s): return dt.datetime.strptime(s,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
TAGS="#Yosemite #YosemiteNationalPark #History #NationalParks"
def items(p): return json.load(open(f"{H}/shorts_{p}_spec.json"))["items"]
def slots(first,hours):
    d=P(first); k=hours.index(d.hour)
    while True:
        yield d
        if k==0: d=d.replace(hour=hours[1]); k=1
        else: d=(d+dt.timedelta(days=1)).replace(hour=hours[0]); k=0
def cap(i): return f"{i['caption']}\n\n{i['credit']}\n\n▶ The full documentary is on YouTube: search AlphaDog Studio, Yosemite — link in the first comment 👇\n\n{TAGS}"
PARTS=("p2","p3","p4")
def short_slots():
    S=slots(os.environ["START_SHORT"],[1,20]); return {(p,i["id"]):next(S) for p in PARTS for i in items(p) if i["kind"]=="short"}
if "--metas" in sys.argv:
    out=sys.argv[sys.argv.index("--metas")+1]; p=sys.argv[sys.argv.index("--metas")+2]; SS=short_slots()
    for i in items(p):
        if i["kind"]!="short": continue
        t=SS[(p,i["id"])]; lab=LAB[p][0]
        m={"file":i["file"],"title":i["hook"].rstrip(".")+" #Shorts","description":f"{i['caption']}\n\n{i['credit']}\n\n▶ Yosemite documentary ({lab}): {url(p)}\n\n#Shorts #Yosemite #History #NationalParks","tags":["Yosemite","national parks","Yosemite National Park","Shorts","history","John Muir"],"category":"27","privacy":"private","publish_at":z(t),"made_for_kids":False,"synthetic":True,"language":"en",
           "queue_comment":{"after":z(t+dt.timedelta(minutes=6)),"text":f"▶ Watch the full documentary here: {url(p)}\nYosemite, {lab}, of our national parks series."}}
        json.dump(m,open(f"{out}/meta_{i['id']}.json","w"),ensure_ascii=False,indent=1)
if "--queue" in sys.argv:
    q=json.load(open("content/social_queue.json")); have={x["id"] for x in q}; tb=json.load(open("content/tiktok_backlog.json")); SS=short_slots(); n=0
    for p in PARTS:
        for i in items(p):
            if i["kind"]!="short": continue
            t=SS[(p,i["id"])]; c=cap(i); cm=f"▶ Full documentary on YouTube: {url(p)}"
            for plat,suf in (("instagram","ig"),("facebook","fb")):
                iid=f"{i['id']}_{suf}"
                if iid in have: continue
                e={"id":iid,"platform":plat,"file":i["file"],"at":z(t),"caption":c,"comment":cm}
                if plat=="instagram": e["thumb_ms"]=1200
                q.append(e)
            due=t+dt.timedelta(hours=2) if n%2==0 else t+dt.timedelta(hours=4); n+=1
            if not any(b["file"]==i["file"] for b in tb):
                tb.append({"mode":"post","artifact":"release:ys-shorts","file":i["file"],"due":z(due),"service":"tiktok","text":f"{i['caption']}\\n\\n{i['credit']}\\n\\n▶ Full documentary on YouTube: search AlphaDog Studio, Yosemite\\n\\n{TAGS}"})
    S=slots(os.environ["START_STORY"],[2,19])
    for p in PARTS:
        for i in items(p):
            if i["kind"]!="story": continue
            t=next(S)
            for plat,suf in (("instagram_story","ig"),("facebook_story","fb")):
                iid=f"{i['id']}_{suf}"
                if iid in have: continue
                q.append({"id":iid,"platform":plat,"file":i["file"],"at":z(t),"story_v2":f"{i['hook']} | {LAB[p][1]}"})
    json.dump(q,open("content/social_queue.json","w"),ensure_ascii=False,indent=1); json.dump(tb,open("content/tiktok_backlog.json","w"),ensure_ascii=False,indent=1)
    print("queue",len(q),"backlog",len(tb))
