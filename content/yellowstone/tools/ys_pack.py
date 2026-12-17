#!/usr/bin/env python3
"""Yellowstone Part 2 + Part 3 pack (Shorts + Stories, link to the matching full part): --metas DIR writes YouTube Shorts metas (private + publish_at); --queue appends IG/FB/story queue + TikTok backlog (idempotent).
Slots: Shorts 2/day (20:00Z, then 01:00Z next day) from 2026-12-22 20:00Z (after the last queued Short 12-22 01:00Z); Stories 02:00Z + 19:00Z from 2026-12-23 (after the last Story 12-22 19:00Z). P2 and P3 items alternate."""
import json, sys, datetime as dt
T = "content/yellowstone/tools"
S2 = json.load(open(f"{T}/shorts_y2_spec.json"))["items"]; S3 = json.load(open(f"{T}/shorts_y3_spec.json"))["items"]
def inter(a, b): return [x for p in zip(a, b) for x in p]
shorts = inter([i for i in S2 if i["kind"] == "short"], [i for i in S3 if i["kind"] == "short"])
stories = inter([i for i in S2 if i["kind"] == "story"], [i for i in S3 if i["kind"] == "story"])
ST0 = dt.datetime(2027, 1, 2, 20, 0, tzinfo=dt.timezone.utc)   # first Short slot
SS0 = dt.datetime(2027, 1, 2, 2, 0, tzinfo=dt.timezone.utc)    # first Story slot
def z(d): return d.strftime("%Y-%m-%dT%H:%M:%SZ")
def slot(n):
    n += 1                                   # slot 0 of ST0 is already taken (last queued Short)
    d = ST0 + dt.timedelta(days=n // 2) if n % 2 == 0 else (ST0 + dt.timedelta(days=(n + 1) // 2)).replace(hour=1)
    return d
def sslot(n):
    n += 1; d = SS0 + dt.timedelta(days=n // 2); return d if n % 2 == 0 else d.replace(hour=19)
TAGS = "#Yellowstone #YellowstoneNationalPark #History #NationalParks"
def cap(i): return f"{i['caption']}\n\n{i['credit']}\n\n▶ The full part is on YouTube: search AlphaDog Studio, \"{i['part']}\" — link in the first comment 👇\n\n{TAGS}"
if "--metas" in sys.argv:
    out = sys.argv[sys.argv.index("--metas") + 1]
    for n, i in enumerate(shorts):
        t = slot(n)
        m = {"file": i["file"], "title": i["hook"].rstrip(".") + " #Shorts", "description": f"{i['caption']}\n\n{i['credit']}\n\n▶ Full part: {i['url']}\n\n#Shorts #Yellowstone #History #NationalParks", "tags": ["Yellowstone", "national parks", "Yellowstone National Park", "Shorts", "history", "Wyoming"], "category": "27", "privacy": "private", "publish_at": z(t), "made_for_kids": False, "synthetic": False, "language": "en",
             "queue_comment": {"after": z(t + dt.timedelta(minutes=6)), "text": f"▶ Watch the full part here: {i['url']}\n{i['part']}, with the history behind these places."}}
        json.dump(m, open(f"{out}/meta_{i['id']}.json", "w"), ensure_ascii=False, indent=1)
if "--queue" in sys.argv:
    q = json.load(open("content/social_queue.json")); have = {x["id"] for x in q}; tb = json.load(open("content/tiktok_backlog.json"))
    for n, i in enumerate(shorts):
        t = slot(n); c = cap(i); cm = f"▶ Full part on YouTube: {i['url']}"
        for plat, suf in (("instagram", "ig"), ("facebook", "fb")):
            iid = f"{i['id']}_{suf}"
            if iid in have: continue
            e = {"id": iid, "platform": plat, "file": i["file"], "at": z(t), "caption": c, "comment": cm}
            if plat == "instagram": e["thumb_ms"] = 1200
            q.append(e)
        due = t + dt.timedelta(hours=2) if n % 2 == 0 else (t + dt.timedelta(hours=4))
        if not any(b["file"] == i["file"] for b in tb):
            tb.append({"mode": "post", "artifact": "release:ys-shorts", "file": i["file"], "due": z(due), "service": "tiktok", "text": f"{i['caption']}\\n\\n{i['credit']}\\n\\n▶ Full part on YouTube: search AlphaDog Studio, {i['part']}\\n\\n{TAGS}"})
    for n, i in enumerate(stories):
        t = sslot(n)
        for plat, suf in (("instagram_story", "ig"), ("facebook_story", "fb")):
            iid = f"{i['id']}_{suf}"
            if iid in have: continue
            q.append({"id": iid, "platform": plat, "file": i["file"], "at": z(t), "story_v2": f"{i['hook']} | ys23"})
    json.dump(q, open("content/social_queue.json", "w"), ensure_ascii=False, indent=1); json.dump(tb, open("content/tiktok_backlog.json", "w"), ensure_ascii=False, indent=1)
    print("queue", len(q), "backlog", len(tb))
if "--list" in sys.argv:
    for n, i in enumerate(shorts): print(i["id"], z(slot(n)))
    for n, i in enumerate(stories): print(i["id"], z(sslot(n)))
