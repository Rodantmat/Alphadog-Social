#!/usr/bin/env python3
"""Grand Teton pack (Shorts/Stories: Yellowstone-film narration over the owner's own 2021 Grand Teton clips, link to the full Yellowstone film): --metas DIR writes YouTube Shorts metas; --queue appends IG/FB/story queue + TikTok backlog (idempotent)."""
import json, sys, datetime as dt
SPEC=json.load(open("content/granteton/shorts_p1_spec.json"))["items"]; Y="https://youtu.be/nEf7KCM5Ors"
START=dt.datetime(2026,12,20,1,0,tzinfo=dt.timezone.utc)
shorts=[i for i in SPEC if i["kind"]=="short"]; stories=[i for i in SPEC if i["kind"]=="story"]
def z(d): return d.strftime("%Y-%m-%dT%H:%M:%SZ")
def slot(n):  d=START+dt.timedelta(days=n//2); return d if n%2==0 else d.replace(hour=20)
def sslot(n): d=START+dt.timedelta(days=n//2); return d.replace(hour=2) if n%2==0 else d.replace(hour=19)
TAGS="#GrandTeton #Yellowstone #Wildlife #NationalParks"
def cap(i): return f"{i['caption']}\n\n{i['credit']}\n\n▶ The full documentary is on YouTube: search AlphaDog Studio, Yellowstone, All Three Parts in One Film — link in the first comment 👇\n\n{TAGS}"
if "--metas" in sys.argv:
    out=sys.argv[sys.argv.index("--metas")+1]
    for n,i in enumerate(shorts):
        t=slot(n)
        m={"file":i["file"],"title":i["hook"].rstrip(".")+" #Shorts","description":f"{i['caption']}\n\n{i['credit']}\n\n▶ Full Yellowstone documentary: {Y}\n\n#Shorts #Yellowstone #GrandTeton #NationalParks","tags":["Yellowstone","Grand Teton","national parks","Shorts","wildlife","Wyoming"],"category":"27","privacy":"private","publish_at":z(t),"made_for_kids":False,"synthetic":True,"language":"en",
           "queue_comment":{"after":z(t+dt.timedelta(minutes=6)),"text":f"▶ Watch the full documentary here: {Y}\nYellowstone: All Three Parts in One Film."}}
        json.dump(m,open(f"{out}/meta_{i['id']}.json","w"),ensure_ascii=False,indent=1)
if "--queue" in sys.argv:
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
            tb.append({"mode":"post","artifact":"release:ys-shorts","file":i["file"],"due":z(due),"service":"tiktok","text":f"{i['caption']}\\n\\n{i['credit']}\\n\\n▶ Full documentary on YouTube: search AlphaDog Studio, Yellowstone\\n\\n{TAGS}"})
    for n,i in enumerate(stories):
        t=sslot(n)
        for plat,suf in (("instagram_story","ig"),("facebook_story","fb")):
            iid=f"{i['id']}_{suf}"
            if iid in have: continue
            q.append({"id":iid,"platform":plat,"file":i["file"],"at":z(t),"story_v2":f"{i['hook']} | granteton1"})
    json.dump(q,open("content/social_queue.json","w"),ensure_ascii=False,indent=1); json.dump(tb,open("content/tiktok_backlog.json","w"),ensure_ascii=False,indent=1)
    print("queue",len(q),"backlog",len(tb))
