#!/usr/bin/env python3
"""Recut of the 7 Grand Canyon Shorts that ran over 30 s (gs15-17 P2, gs24-27 P3): one narration segment each.
usage: gc_recut.py specs   -> patch content/grandcanyon/shorts_p2_spec.json / shorts_p3_spec.json (idempotent)
       gc_recut.py queue   -> update caption of the still-unposted IG/FB queue entries + TikTok backlog in place (same slots)
Never touches an entry that has a done flag or an at/due time in the past."""
import json, sys, datetime as dt
H = "content/grandcanyon"
FILM = {"p2": "tVb-NHcaKPk", "p3": "rM0Lx2rsEOA"}
TAGS = "#GrandCanyon #GrandCanyonNationalPark #History #NationalParks"
R = {  # id: (part, segment, hook, caption)
 "gs15": ("p2", "s017", "1901: a family could reach the rim without leaving their seat",
  "It was a different world from the one Powell had known. In 1901, fewer than 35 years after ten men set off into the unknown, a family could reach the rim of the canyon without leaving their seat."),
 "gs16": ("p2", "s027", "The brothers who photographed the mule riders",
  "Not everyone got a share of the rim. Two brothers, Emery and Ellsworth Kolb, had built a photography studio at the head of the Bright Angel Trail. They photographed mule riders going down, and sold the pictures when they came back."),
 "gs17": ("p2", "s014", "A national park, and a tiny strip for the Havasupai",
  "The canyon became a national monument in 1908, and a national park on 26 February 1919. And the Havasupai were left with a tiny strip at the bottom of a side canyon, hemmed in by the park that was built around their old land."),
 "gs24": ("p3", "s005", "The deadliest air disaster of its day happened over the canyon",
  "At the time, it was the deadliest commercial air disaster in history. And it showed something uncomfortable about the system: there was very little in place to keep planes apart in open sky."),
 "gs25": ("p3", "s023", "Some of the richest uranium in the Southwest, on the rim",
  "Another threat to the canyon is buried in it. In the 1950s, a claim called the Orphan Mine, on the edge of the South Rim, was found to contain some of the richest uranium in the Southwest."),
 "gs26": ("p3", "s030", "4.4 million visits to the canyon in 2025",
  "In 2025, the park recorded about 4.4 million recreation visits, down from nearly 4.9 million the year before."),
 "gs27": ("p3", "s012", "The dam sits outside the park, but it changed the canyon",
  "The dam's power units were installed by 1966. Together with Lake Powell behind it, the dam became the canyon's biggest human-made influence, even though it sits outside the park."),
}
mode = sys.argv[1]
if mode == "specs":
    for p in ("p2", "p3"):
        f = f"{H}/shorts_{p}_spec.json"; d = json.load(open(f))
        for it in d["items"]:
            r = R.get(it["id"])
            if not r or r[0] != p: continue
            im = it["imgs"]
            if len(im) == 6:  # 6 -> 4 shots: own clips first, still last (same layout as the one-segment Shorts)
                it["imgs"] = [im[0], im[1], im[3], im[2]]
            it["segs"] = [r[1]]; it["hook"] = r[2]; it["caption"] = r[3]
            print("patched", it["id"], it["segs"], it["imgs"])
        json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)
elif mode == "queue":
    now = dt.datetime.now(dt.timezone.utc)
    def P(s): return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    spec = {}
    for p in ("p2", "p3"):
        for it in json.load(open(f"{H}/shorts_{p}_spec.json"))["items"]: spec[it["id"]] = it
    q = json.load(open("content/social_queue.json")); n = 0
    for e in q:
        base = e["id"].rsplit("_", 1)[0]
        if base not in R or e["id"].rsplit("_", 1)[1] not in ("ig", "fb"): continue
        if e.get("done") or P(e["at"]) <= now: print("SKIP (posted/past)", e["id"]); continue
        it = spec[base]; p = R[base][0]
        e["caption"] = f"{it['caption']}\n\n{it['credit']}\n\n▶ The full documentary is on YouTube: search AlphaDog Studio, Grand Canyon — link in the first comment 👇\n\n{TAGS}"
        e["comment"] = f"▶ Full documentary on YouTube: https://youtu.be/{FILM[p]}"; n += 1; print("queue", e["id"], e["at"])
    json.dump(q, open("content/social_queue.json", "w"), ensure_ascii=False, indent=1)
    tb = json.load(open("content/tiktok_backlog.json")); m = 0
    for b in tb:
        for base, r in R.items():
            if b["file"] == f"gc_{r[0]}_{base}.mp4":
                if b.get("done") or P(b["due"]) <= now: print("SKIP tiktok", base); continue
                it = spec[base]
                b["text"] = f"{it['caption']}\\n\\n{it['credit']}\\n\\n▶ Full documentary on YouTube: search AlphaDog Studio, Grand Canyon\\n\\n{TAGS}"; m += 1; print("tiktok", base, b["due"])
    json.dump(tb, open("content/tiktok_backlog.json", "w"), ensure_ascii=False, indent=1)
    print("queue entries", n, "tiktok", m)
