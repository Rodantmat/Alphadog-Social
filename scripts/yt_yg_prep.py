#!/usr/bin/env python3
"""Prep Yosemite/GC Shorts metas for YouTube: reads plan (dir, meta, publish_at), writes meta_yt_NN.json in cwd with
private + publish_at, queue_comment.after = publish_at + 6 min. Usage: yt_yg_prep.py PLAN.json FIRST LAST (1-based, inclusive).
Original metas and media must already be in cwd. Prints the meta names."""
import json, sys, datetime as dt
plan = json.load(open(sys.argv[1])); a, b = int(sys.argv[2]), int(sys.argv[3])
for i, it in enumerate(plan, 1):
    if not (a <= i <= b): continue
    m = json.load(open(it["meta"])); m["privacy"] = "private"; m["publish_at"] = it["publish_at"]
    if m.get("queue_comment"):
        t = dt.datetime.strptime(it["publish_at"], "%Y-%m-%dT%H:%M:%SZ") + dt.timedelta(minutes=6)
        m["queue_comment"]["after"] = t.strftime("%Y-%m-%dT%H:%M:%SZ")
    if it["dir"].endswith("yosemite1"):
        m["tags"] = [t for t in m["tags"] if t not in ("Colorado River", "John Wesley Powell")] + ["El Capitan", "Half Dome"]
    n = "meta_yt_%02d.json" % i; json.dump(m, open(n, "w"), indent=1)
    print(n, it["dir"], it["meta"], it["publish_at"], m["title"])
