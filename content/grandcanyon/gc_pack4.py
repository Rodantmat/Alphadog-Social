#!/usr/bin/env python3
"""Grand Canyon film Shorts/Stories (p4 spec) + P2/P3 completion items: --metas DIR (YouTube Shorts metas for p4 shorts) / --queue (append IG/FB/story queue + TikTok backlog, idempotent, slots continue after the queue's last slot).
env START_SHORT / START_STORY (ISO, first slot; later slots follow the 01:00/20:00 (reels) and 02:00/19:00 (stories) pattern)."""
import json, sys, os, datetime as dt
H="content/grandcanyon"; FILM={"p1":("scoizFsVLp8","Ten Men, Four Boats"),"p2":("tVb-NHcaKPk","The People Who Were Already Home"),"p3":("rM0Lx2rsEOA","Leave It As It Is")}
def url(p): return "https://youtu.be/"+FILM[p][0]
def z(d): return d.strftime("%Y-%m-%dT%H:%M:%SZ")
def P(s): return dt.datetime.strptime(s,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
TAGS="#GrandCanyon #GrandCanyonNationalPark #History #NationalParks"
IDS2=["gs15","gs16","gs17","st15","st16","st17"]; IDS3=["gs24","gs25","gs26","gs27","st25","st26","st27"]
def items():
    out=[]
    for i in json.load(open(f"{H}/shorts_p4_spec.json"))["items"]: out.append((i["film"],i))
    for p,ids in (("p2",IDS2),("p3",IDS3)):
        for i in json.load(open(f"{H}/shorts_{p}_spec.json"))["items"]:
            if i["id"] in ids: out.append((p,i))
    return out
IT=items(); shorts=[(p,i) for p,i in IT if i["kind"]=="short"]; stories=[(p,i) for p,i in IT if i["kind"]=="story"]
def slots(first,hours):   # alternating daily slots: hours[0] then hours[1] each day (first must be one of them)
    d=P(first); k=hours.index(d.hour)
    while True:
        yield d
        if k==0: d=d.replace(hour=hours[1]); k=1
        else: d=(d+dt.timedelta(days=1)).replace(hour=hours[0]); k=0
if "--metas" in sys.argv:
    out=sys.argv[sys.argv.index("--metas")+1]; S=slots(os.environ["START_SHORT"],[1,20])
    for p,i in shorts:
        t=next(S)
        if "film" not in i: continue   # completion items get their metas from gc-shorts.yml
        m={"file":i["file"],"title":i["hook"].rstrip(".")+" #Shorts","description":f"{i['caption']}\n\n{i['credit']}\n\n▶ Grand Canyon documentary (Part {p[1]}: {FILM[p][1]}): {url(p)}\n\n#Shorts #GrandCanyon #History #NationalParks","tags":["Grand Canyon","national parks","Grand Canyon National Park","Shorts","history","Colorado River"]+{"p1":["John Wesley Powell"],"p2":["Havasupai","Grand Canyon Railway"],"p3":["Glen Canyon Dam","California condor"]}[p],"category":"27","privacy":"private","publish_at":z(t),"made_for_kids":False,"synthetic":True,"language":"en",
           "queue_comment":{"after":z(t+dt.timedelta(minutes=6)),"text":f"▶ Watch the full documentary here: {url(p)}\nGrand Canyon, Part {p[1]} of our national parks series."}}
        json.dump(m,open(f"{out}/meta_{i['id']}.json","w"),ensure_ascii=False,indent=1)
if "--queue" in sys.argv:
    q=json.load(open("content/social_queue.json")); have={x["id"] for x in q}; tb=json.load(open("content/tiktok_backlog.json"))
    S=slots(os.environ["START_SHORT"],[1,20]); n=0
    for p,i in shorts:
        t=next(S); c=f"{i['caption']}\n\n{i['credit']}\n\n▶ The full documentary is on YouTube: search AlphaDog Studio, Grand Canyon — link in the first comment 👇\n\n{TAGS}"; cm=f"▶ Full documentary on YouTube: {url(p)}"
        for plat,suf in (("instagram","ig"),("facebook","fb")):
            iid=f"{i['id']}_{suf}"
            if iid in have: continue
            e={"id":iid,"platform":plat,"file":i["file"],"at":z(t),"caption":c,"comment":cm}
            if plat=="instagram": e["thumb_ms"]=1200
            q.append(e)
        due=t+dt.timedelta(hours=2) if n%2==0 else t+dt.timedelta(hours=4); n+=1
        if not any(b["file"]==i["file"] for b in tb):
            tb.append({"mode":"post","artifact":"release:ys-shorts","file":i["file"],"due":z(due),"service":"tiktok","text":f"{i['caption']}\\n\\n{i['credit']}\\n\\n▶ Full documentary on YouTube: search AlphaDog Studio, Grand Canyon\\n\\n{TAGS}"})
    S=slots(os.environ["START_STORY"],[2,19])
    for p,i in stories:
        t=next(S)
        for plat,suf in (("instagram_story","ig"),("facebook_story","fb")):
            iid=f"{i['id']}_{suf}"
            if iid in have: continue
            q.append({"id":iid,"platform":plat,"file":i["file"],"at":z(t),"story_v2":f"{i['hook']} | grandcanyon{p[1]}"})
    json.dump(q,open("content/social_queue.json","w"),ensure_ascii=False,indent=1); json.dump(tb,open("content/tiktok_backlog.json","w"),ensure_ascii=False,indent=1)
    print("queue",len(q),"backlog",len(tb),"shorts",len(shorts),"stories",len(stories))
