#!/usr/bin/env python3
"""V53 composition gate (owner 2026-12-02). Fails CLOSED: any scene id missing from the manifest = FAIL.
usage: composition_qa.py MANIFEST.json SPEC.json [more specs]
MANIFEST: {scene_id: {"layer": own|web_video|drone|archival_video|archival_photo|animation|photo|graphic,
                      "orient": "h"|"v", "w": px, "h": px, "dur": seconds (video only)}}
 scene id forms: V:name@offset (video window), anything else = still. Own scenes: V:own_* / own_*.
Per short/story item: stills <=25% of scenes and never 2 stills in a row; >=2 video scenes (short); at most ONE layer-run of 3;
 no horizontal web/archival video narrower than 1280 px; horizontal sources with source height <1200 px at most 2 'wide band' ok only if flagged band:true
 (here: every non-first horizontal scene with h<1200 counts as band, max 2, never first); animation scenes <=1; vertical non-own scenes <=2.
Films (kind=film or part): stills <=15% (hard 20%), vertical <=10%, video layers per V53 table minimums (web_video>=20%, own>=10%).
"""
import json, sys
man = json.load(open(sys.argv[1])); bad = []
def info(s, tag):
    key = s[2:].partition("@")[0] if s.startswith("V:") else s
    m = man.get(key) or man.get(s)
    if not m: bad.append(f"{tag}: scene {s} missing from manifest (fail closed)"); return None
    m = dict(m); m["video"] = s.startswith("V:") or m.get("layer") in ("web_video","drone","archival_video","animation","own_video")
    return m
for p in sys.argv[2:]:
    for it in json.load(open(p))["items"]:
        tag = f'{p.split("/")[-1]}:{it["id"]}'; sc = [info(s, tag) for s in it["imgs"]]
        if None in sc: continue
        n = len(sc); st = sum(not m["video"] for m in sc); film = it["kind"] in ("film", "part")
        if st/n > (0.15 if film else 0.25): bad.append(f"{tag}: stills {st}/{n} too many")
        if not film:
            if n-st < 2: bad.append(f"{tag}: fewer than 2 video scenes")
            for a, b in zip(sc, sc[1:]):
                if not a["video"] and not b["video"]: bad.append(f"{tag}: two stills in a row"); break
            for i in range(n-2):
                if sc[i]["layer"] == sc[i+1]["layer"] == sc[i+2]["layer"]: bad.append(f"{tag}: 3 same-layer scenes in a row ({sc[i]['layer']})"); break
            if sum(m["layer"] == "animation" for m in sc) > 1: bad.append(f"{tag}: more than 1 animation")
            if sum(m["orient"] == "v" and not m["layer"].startswith("own") for m in sc) > 2: bad.append(f"{tag}: >2 vertical outside clips")
            bands = [i for i, m in enumerate(sc) if m["orient"] == "h" and m["video"] and m.get("h", 9999) < 1200]
            if len(bands) > 2 or 0 in bands: bad.append(f"{tag}: HD-only horizontal band shots {len(bands)} (max 2, never first)")
        for s, m in zip(it["imgs"], sc):
            if m["video"] and m["orient"] == "h" and m.get("w", 9999) < 1280: bad.append(f"{tag}: {s} horizontal video below 1280 px wide")
            if m["video"] and m.get("dur") and m["dur"] < 2.5: bad.append(f"{tag}: {s} clip shorter than 2.5 s")
        if film:
            v = sum(m["orient"] == "v" for m in sc)/n
            if v > 0.10: bad.append(f"{tag}: vertical share {v:.0%} > 10%")
            if sum(m["layer"] == "web_video" for m in sc)/n < 0.20: bad.append(f"{tag}: web video share below 20%")
            if sum(m["layer"].startswith("own") for m in sc)/n < 0.10: bad.append(f"{tag}: own share below 10%")
print("COMPOSITION QA:", "FAIL" if bad else "PASS"); [print(" -", b) for b in bad]; sys.exit(1 if bad else 0)
