#!/usr/bin/env python3
"""Grand Canyon Part 1 pack: --metas DIR (YouTube Shorts metas) / --queue (append IG/FB/story queue + TikTok backlog, idempotent). env YT_URL (full film link; required for --queue)."""
import json, sys, os, datetime as dt
PART=os.environ.get("PART","p1"); PN=PART[1]; SUB={"p1":"Ten Men, Four Boats","p2":"The People Who Were Already Home","p3":"Leave It As It Is"}[PART]; QID={"p1":"grandcanyon1","p2":"grandcanyon2","p3":"grandcanyon3"}[PART]
SPEC=json.load(open(f"content/grandcanyon/shorts_{PART}_spec.json"))["items"]; Y=os.environ.get("YT_URL","").strip()
START=dt.datetime(2026,12,4,1,0,tzinfo=dt.timezone.utc)+dt.timedelta(days={"p1":0,"p2":4,"p3":6}[PART])
shorts=[i for i in SPEC if i["kind"]=="short"]; stories=[i for i in SPEC if i["kind"]=="story"]
def z(d): return d.strftime("%Y-%m-%dT%H:%M:%SZ")
def slot(n): d=START+dt.timedelta(days=n//2); return d if n%2==0 else d.replace(hour=20)
def sslot(n): d=START+dt.timedelta(days=n//2); return d.replace(hour=2) if n%2==0 else d.replace(hour=19)
TAGS="#GrandCanyon #GrandCanyonNationalPark #History #NationalParks"
def cap(i): return f"{i['caption']}\n\n{i['credit']}\n\n▶ The full documentary is on YouTube: search AlphaDog Studio, Grand Canyon — link in the first comment 👇\n\n{TAGS}"
if "--metas" in sys.argv:
    out=sys.argv[sys.argv.index("--metas")+1]
    for n,i in enumerate(shorts):
        t=slot(n)
        m={"file":i["file"],"title":i["hook"].rstrip(".")+" #Shorts","description":f"{i['caption']}\n\n{i['credit']}\n\n▶ Grand Canyon documentary (Part {PN}: {SUB}): {Y}\n\n#Shorts #GrandCanyon #History #NationalParks","tags":["Grand Canyon","national parks","Grand Canyon National Park","Shorts","history","Colorado River"]+{"p1":["John Wesley Powell"],"p2":["Havasupai","Grand Canyon Railway"],"p3":["Glen Canyon Dam","California condor"]}[PART],"category":"27","privacy":"private","publish_at":z(t),"made_for_kids":False,"synthetic":True,"language":"en",
           "queue_comment":{"after":z(t+dt.timedelta(minutes=6)),"text":f"▶ Watch the full documentary here: {Y}\nGrand Canyon, Part {PN} of our national parks series."}}
        json.dump(m,open(f"{out}/meta_{i['id']}.json","w"),ensure_ascii=False,indent=1)
if "--queue" in sys.argv:
    assert Y, "YT_URL required"
    q=json.load(open("content/social_queue.json")); have={x["id"] for x in q}; tb=json.load(open("content/tiktok_backlog.json"))
    for n,i in enumerate(shorts):
        t=slot(n); c=cap(i); cm=f"▶ Full documentary on YouTube: {Y}"
        for plat,suf in (("instagram","ig"),("facebook","fb")):
            iid=f"{i['id']}_{suf}"
            if iid in have: continue
            e={"id":iid,"platform":plat,"file":i["file"],"at":z(t),"caption":c,"comment":cm}
            if plat=="instagram": e["thumb_ms"]=1200
            q.append(e)
        due=t+dt.timedelta(hours=2) if n%2==0 else (t+dt.timedelta(hours=4))
        if not any(b["file"]==i["file"] for b in tb):
            tb.append({"mode":"post","artifact":"release:ys-shorts","file":i["file"],"due":z(due),"service":"tiktok","text":f"{i['caption']}\\n\\n{i['credit']}\\n\\n▶ Full documentary on YouTube: search AlphaDog Studio, Grand Canyon\\n\\n{TAGS}"})
    for n,i in enumerate(stories):
        t=sslot(n)
        for plat,suf in (("instagram_story","ig"),("facebook_story","fb")):
            iid=f"{i['id']}_{suf}"
            if iid in have: continue
            q.append({"id":iid,"platform":plat,"file":i["file"],"at":z(t),"story_v2":f"{i['hook']} | {QID}"})
    json.dump(q,open("content/social_queue.json","w"),ensure_ascii=False,indent=1); json.dump(tb,open("content/tiktok_backlog.json","w"),ensure_ascii=False,indent=1)
    print("queue",len(q),"backlog",len(tb))
