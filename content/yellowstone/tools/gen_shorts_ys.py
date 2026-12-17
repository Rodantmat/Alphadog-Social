#!/usr/bin/env python3
"""Yellowstone Part 2 (When the Cavalry Guarded the Geysers) + Part 3 (13 Days, the Nez Perce) Shorts + Stories, Zion p8/p9 template.
Narration = the film's own segment audio (ch2/ch3 narration + fix1/fix2 audio), first shot always an own clip (D: footage, OWN dir), one still per Short/Story from the film's picture pool.
usage: gen_shorts_ys.py NARR_DIR [CLIPS_DIR]   (run from repo root; writes content/yellowstone/tools/shorts_ys{2,3}_spec.json + content/yellowstone/ys{2,3}_segments.json)"""
import json, sys, os, re, subprocess
NARR = sys.argv[1]; CLIPS = sys.argv[2] if len(sys.argv) > 2 else "content/yellowstone/own/clips"; H = "content/yellowstone"
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def load(c):
    seg = {s["id"]: s["text"] for s in json.load(open(f"{H}/{c}_segments.json"))}
    for fx in (f"{H}/{c}_fix1.json", f"{H}/{c}_fix2.json"):
        if os.path.exists(fx):
            for s in json.load(open(fx)): seg[s["id"]] = s["text"]
    return {k: re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", v) for k, v in seg.items()}
SEG = {"c2": load("ch2"), "c3": load("ch3")}
# id, kind, segs, hook, still, preferred own-clip spots (name substrings), CTA end text
P2 = ("y2", "c2", [
 ("s1", "short", ["s013", "s014"], "Nobody was left to run Yellowstone in 1886", "ch2_nps_structures_09591", ["mammoth", "grandloop", "madison"]),
 ("s2", "short", ["s020"], "Thirty-five Army buildings still stand at Mammoth", "ch2_nps_military_09610", ["mammoth", "grandloop", "undine"]),
 ("s3", "short", ["s021"], "Soldiers skied 20 miles a day to guard Yellowstone", "ch2_nps_military_16219", ["norrisback", "westthumb", "madison"]),
 ("s4", "short", ["s022"], "Buffalo Soldiers rode bicycles through Yellowstone", "ch2_nps_military_17057", ["mammoth", "orangespring", "splitcone"]),
 ("s5", "short", ["s029", "s030"], "Only 23 wild bison were left in 1902", "ch2_nps_wildlife_mgmt_03007", ["moose", "grandloop", "madison"]),
 ("s6", "short", ["s035", "s036"], "The ranger's flat hat came from the Army", "ch2_nps_military_16783", ["mammoth", "canyonvillage", "grandcanyon"]),
 ("s7", "short", ["s011"], "Hunters killed 3,000 elk in one Yellowstone winter", "ch2_nps_people_02940", ["madison", "grandprismatic", "fountain"]),
 ("t1", "story", ["s005"], "The Army ran Yellowstone for 32 years", "ch2_nps_military_02989", ["mammoth", "grandloop"]),
 ("t2", "story", ["s016"], "The captain who cleared out Yellowstone's rule-breakers", "ch2_nps_military_02993", ["mammoth", "madison"]),
 ("t3", "story", ["s026"], "The bison photos were not Howell's kills", "ch2_commons_bison_skull_pile_1892", ["moose", "grandloop"]),
 ("t4", "story", ["s010"], "Yellowstone's first superintendent was never paid", "ch2_nps_military_02938", ["westyellowstone", "mammoth"]),
 ("t5", "story", ["s039"], "800 Nez Perce crossed Yellowstone in 1877", "ch3_commons_sturgis_1", ["westyellowstone", "madison", "mudvolcano"]),
 ("t6", "story", ["s025"], "A magazine story that sparked a national outrage", "ch2_nps_people_02927", ["bridgebay", "grandcanyon"]),
 ("t7", "story", ["s037"], "The Army saved Yellowstone from people", "ch2_nps_military_09192", ["mammoth", "grandloop"]),
], "P99Gu3GCZVw", "Yellowstone, Part 2", "When the Cavalry Guarded the Geysers")
P3 = ("y3", "c3", [
 ("s1", "short", ["s009"], "A dawn attack at the Big Hole sent the Nez Perce toward Yellowstone", "ch3_nps_people_02995", ["henrys", "westyellowstone", "madison"]),
 ("s2", "short", ["s019"], "They let the captives go near Mud Volcano", "ch3_loc_joseph_00650888", ["mudvolcano", "fountain", "grandprismatic"]),
 ("s3", "short", ["s023"], "Not every encounter in Yellowstone ended peacefully", "ch3_usgs_route_nez_perce_1877", ["grandcanyon", "undine", "mammoth"]),
 ("s4", "short", ["s007"], "Joseph's band refused to give up its home", "ch3_usgs_chief_joseph_1877", ["henrys", "westyellowstone", "cavefalls"]),
 ("s5", "short", ["s033"], "More than 400 Nez Perce surrendered on October 5, 1877", "ch3_commons_nelson_miles_1", ["grandloop", "norrisback", "bridgebay"]),
 ("s6", "short", ["s038", "s039"], "There's no future without forgiveness", "ch3_loc_joseph_2002722462", ["madison", "mudvolcano", "fountain"]),
 ("s7", "short", ["s016"], "Poker Joe tried to protect the tourists", "ch3_commons_yellow_wolf_1", ["fountain", "grandprismatic", "madison"]),
 ("t1", "story", ["s004"], "Possibly the only war fought inside a national park", "ch3_commons_oo_howard_1", ["westyellowstone", "madison"]),
 ("t2", "story", ["s022"], "Hundreds of people and 2,000 horses crossed the river", "ch3_nps_indians_02725", ["mudvolcano", "madison"]),
 ("t3", "story", ["s012"], "Poker Joe guided them through the park", "ch3_commons_looking_glass_b_1", ["madison", "fountain"]),
 ("t4", "story", ["s030"], "They traveled 1,170 miles", "ch3_commons_white_bird_1", ["grandloop", "norrisback"]),
 ("t5", "story", ["s008"], "So five bands of Nez Perce ran", "ch3_nps_indians_02736", ["henrys", "westyellowstone"]),
 ("t6", "story", ["s005"], "The Nez Perce call themselves the people", "ch3_nps_indians_02727", ["cavefalls", "mesafalls"]),
 ("t7", "story", ["s032"], "Three Nez Perce leaders died at Bear Paw", "ch3_commons_ollokot_1", ["bridgebay", "grandloop"]),
], "jbZbPS173wc", "Yellowstone, Part 3", "13 Days in Yellowstone: The Nez Perce, 1877")
USED = {}  # clip -> [offsets]
L = {}
for f in sorted(os.listdir(CLIPS)):
    if f.startswith("ys_") and f.endswith(".mp4"): L[f[:-4]] = dur(f"{CLIPS}/{f}")
for f in [x for x in sys.argv[3:]]: pass
STEP = 6.05
cur = {k: 0.0 for k in L}; uses = {k: 0 for k in L}
def spot(k): return k.split("_")[2]
CUTS = json.load(open(f"{H}/own/clip_cuts.json")) if os.path.exists(f"{H}/own/clip_cuts.json") else {}
def skip_cuts(k, need):
    o = cur[k]
    for _ in range(8):
        hit = [c for c in CUTS.get(k, []) if o - 0.15 < c < o + need + 0.6]
        if not hit: break
        o = max(hit) + 0.2
    return o
MOT = json.load(open(f"{H}/own/clip_motion.json")) if os.path.exists(f"{H}/own/clip_motion.json") else {}
SAT = json.load(open(f"{H}/own/clip_sat.json")) if os.path.exists(f"{H}/own/clip_sat.json") else {}
def win(need, inrow, prefs, early=False, nopale=False):
    """one clip per spot inside a video; least-used clips first (max 3 windows per clip), preferred spots first among equals"""
    cand = [k for k in L if spot(k) not in inrow and skip_cuts(k, need) + need <= L[k] - 1.3 and uses[k] < 3 and not (early and MOT.get(k, 9) < 0.5) and not (nopale and SAT.get(k, 99) < 31)]
    if not cand: raise SystemExit(f"no window for need {need:.1f}")
    k = min(cand, key=lambda k: (uses[k], not any(p in k for p in prefs), -(L[k] - cur[k])))
    cur[k] = skip_cuts(k, need); o = cur[k]; cur[k] += max(need + 0.25, STEP); uses[k] += 1; inrow.add(spot(k)); return f"V:{k}@{o:.2f}"
def trim(t):
    if len(t) <= 300: return t
    c = t[:300]; i = max(c.rfind(". "), c.rfind("? ")); return c[:i + 1] if i > 80 else c.rsplit(" ", 1)[0] + "."
CR = "Video: the channel's own footage from Yellowstone (October 2021). Photos and prints: National Park Service, Library of Congress, USGS, Internet Archive and Wikimedia Commons (public domain)."
n = 0
for pre, c, items, vid, e1, ptitle in (P2, P3):
    out = []; segs = {}
    order = [x for x in items if x[1] == "story"] + [x for x in items if x[1] == "short"]
    for (iid, kind, sg, hook, still, prefs) in order:
        tot = 0.5 + sum(dur(f"{NARR}/{c}_{s}.m4a") + 0.25 for s in sg)
        for s in sg: segs[f"{c}_{s}"] = SEG[c][s]
        nsh = max(4, min(5, round(tot / 5.0))) if kind == "short" else (4 if tot > 18 else 3)
        per = tot / nsh; need = per + 0.35; inrow = set(); imgs = []
        for k in range(nsh):
            if k == (2 if nsh >= 5 else 1): imgs.append(still); continue
            imgs.append(win(need, inrow, prefs, early=(k <= 1), nopale=(kind == "story" or k == 0)))
        n += 1
        out.append({"id": f"{pre}{iid}", "kind": kind, "segs": [f"{c}_{s}" for s in sg], "hook": hook, "imgs": imgs, "file": f"ys_{pre}{iid}.mp4", "key": 120 + n, "end1": e1, "end2": "Watch the full part on YouTube", "caption": trim(" ".join(SEG[c][s] for s in sg)), "credit": CR, "url": f"https://youtu.be/{vid}", "style": n % 4, "part": ptitle})
        print(out[-1]["id"], kind, round(tot, 1), len(imgs), imgs)
    json.dump({"focus": {}, "trim": {}, "items": out}, open(f"{H}/tools/shorts_{pre}_spec.json", "w"), indent=1, ensure_ascii=False)
    json.dump([{"id": k, "text": v} for k, v in segs.items()], open(f"{H}/{pre}_segments.json", "w"), indent=1, ensure_ascii=False)
