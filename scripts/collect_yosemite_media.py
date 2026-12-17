#!/usr/bin/env python3
"""Yosemite-only web media collector (public domain / CC only).
Usage: collect_yosemite_media.py OUTDIR [CONFIG_JSON]
Sources: Wikimedia Commons API (category tree + searches, license filter), NPS media pages, archive.org (PD/US-govt/Prelinger), Library of Congress.
Everything is logged with source URL + license in OUT/index.json (also rejected candidates)."""
import json, os, re, subprocess, sys, urllib.parse, hashlib, time
from curl_cffi import requests as cr
OUT = sys.argv[1]; CFG = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
os.makedirs(f"{OUT}/video", exist_ok=True); os.makedirs(f"{OUT}/img", exist_ok=True)
S = cr.Session(impersonate="chrome")
UA = {"User-Agent": "AlphaDogSocialBot/1.0 (https://github.com/Rodantmat/Alphadog-Social)"}
MAXV = CFG.get("max_video", 25); MAXI = CFG.get("max_img", 60)
log = {"video": [], "img": [], "cand_video": [], "rejected": [], "fail": [], "probes": {}}
def get(url, **kw):
    try: return S.get(url, timeout=kw.pop("timeout", 60), headers=UA, **kw)
    except Exception as e: return e
def ok(r): return not isinstance(r, Exception) and r.status_code == 200
def fid(s): return hashlib.md5(s.encode()).hexdigest()[:10]
OKLIC = re.compile(r"public domain|pd[- ]|cc0|cc[- ]by|cc by|attribution|usgov|us gov|nps|nasa|usgs|no known copyright|government", re.I)
BADLIC = re.compile(r"\bnc\b|non-?commercial|\bnd\b|no derivative|fair use|all rights", re.I)
def lic_ok(l): return bool(l) and bool(OKLIC.search(l)) and not BADLIC.search(l)
def save_video(url, src, meta):
    if len(log["video"]) >= MAXV: return
    name = f"{src}_{fid(url)}.mp4"; raw = f"/tmp/{name}.raw"; dst = f"{OUT}/video/{name}"
    r = get(url, timeout=400)
    for wait in (20, 45, 90):
        if not isinstance(r, Exception) and r.status_code == 429: time.sleep(wait); r = get(url, timeout=400)
    time.sleep(3)
    if not ok(r) or len(r.content) < 100_000:
        meta["err"] = str(r)[:100] if isinstance(r, Exception) else r.status_code; log["fail"].append(meta); return
    open(raw, "wb").write(r.content)
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", raw], capture_output=True, text=True)
    try: j = json.loads(pr.stdout); w = j["streams"][0]["width"]; h = j["streams"][0]["height"]; dur = float(j["format"]["duration"])
    except Exception: meta["err"] = "probe"; log["fail"].append(meta); os.remove(raw); return
    meta.update(w=w, h=h, dur=dur, src_url=url)
    if min(w, h) < 700 or w < h:  # HD horizontal only (>=720p)
        meta["rejected"] = f"sub-HD or vertical {w}x{h}"; log["rejected"].append(meta); os.remove(raw); return
    p = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-t", "240", "-vf", "scale='min(1920,iw)':-2", "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", dst], capture_output=True, text=True)
    os.remove(raw)
    if p.returncode: meta["err"] = p.stderr[-150:]; log["fail"].append(meta); return
    meta["file"] = f"video/{name}"; log["video"].append(meta)
def save_img(url, src, meta):
    if len(log["img"]) >= MAXI: return
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower() or ".jpg"
    if ext not in (".jpg", ".jpeg", ".png"): ext = ".jpg"
    name = f"{src}_{fid(url)}{ext}"; r = get(url, timeout=120)
    if not ok(r) or len(r.content) < 60_000: return
    open(f"{OUT}/img/{name}", "wb").write(r.content); meta.update(file=f"img/{name}", src_url=url); log["img"].append(meta)

# ---------------- Wikimedia Commons ----------------
API = "https://commons.wikimedia.org/w/api.php?"
def capi(p):
    r = get(API + urllib.parse.urlencode({**p, "format": "json"}))
    return r.json() if ok(r) else {}
def info_for(titles):
    res = []
    for i in range(0, len(titles), 40):
        d = capi({"action": "query", "titles": "|".join(titles[i:i+40]), "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata|mediatype", "iiurlwidth": "2400"})
        res += list(d.get("query", {}).get("pages", {}).values())
    return res
files = {}   # title -> source
def add(t, s): files.setdefault(t, s)
cats = CFG.get("commons_cats", ["Yosemite National Park", "Videos of Yosemite National Park", "Videos of California", "Videos of national parks of the United States", "Videos of mountains of California", "Videos of waterfalls of California"])
depth = CFG.get("cat_depth", 3); seen_c = set(); frontier = [(c, 0) for c in cats]
while frontier:
    c, dd = frontier.pop(0)
    if c in seen_c or len(seen_c) > 400: continue
    seen_c.add(c); cont = {}
    while True:
        d = capi({"action": "query", "list": "categorymembers", "cmtitle": f"Category:{c}", "cmlimit": "500", "cmtype": "file|subcat", **cont})
        for m in d.get("query", {}).get("categorymembers", []):
            if m["title"].startswith("Category:"):
                if dd < depth and any(k in m["title"].lower() for k in ("yosemite", "half dome", "el capitan", "hetch", "merced", "tuolumne", "glacier point", "mariposa", "sierra", "california", "waterfall", "video", "tioga", "bridalveil", "vernal", "nevada fall", "ahwahnee", "tunnel view", "valley")):
                    frontier.append((m["title"][9:], dd + 1))
            else: add(m["title"], "cat:" + c)
        if "continue" in d: cont = d["continue"]
        else: break
terms = CFG.get("commons_search", ["Yosemite", "Yosemite National Park", "Yosemite Valley", "Yosemite Falls", "Half Dome", "El Capitan", "Hetch Hetchy", "Tunnel View", "Glacier Point", "Mariposa Grove", "Tuolumne Meadows", "Bridalveil Fall", "Vernal Fall", "Nevada Fall", "Tioga Pass", "Merced River", "Yosemite firefall", "Yosemite Sierra Nevada timelapse"])
for q in terms:
    for ft in ("video", "bitmap"):
        d = capi({"action": "query", "list": "search", "srsearch": f"{q} filetype:{ft}", "srnamespace": "6", "srlimit": "50"})
        for m in d.get("query", {}).get("search", []): add(m["title"], f"search:{q}")
log["probes"]["commons_titles"] = len(files); log["probes"]["commons_cats_walked"] = len(seen_c)
pages = info_for(list(files))
vids, imgs = [], []
for p in pages:
    ii = (p.get("imageinfo") or [{}])[0]; u = ii.get("url"); em = ii.get("extmetadata") or {}
    if not u: continue
    meta = {"source": "wikimedia", "title": p.get("title"), "license": (em.get("LicenseShortName") or {}).get("value"),
            "artist": re.sub("<[^>]+>", "", (em.get("Artist") or {}).get("value", ""))[:120], "desc": re.sub("<[^>]+>", "", (em.get("ImageDescription") or {}).get("value", ""))[:200],
            "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote((p.get("title") or "").replace(" ", "_")), "via": files.get(p.get("title")), "w0": ii.get("width"), "h0": ii.get("height")}
    mime = ii.get("mime", "")
    t = ((p.get("title") or "") + " " + meta["desc"]).lower()
    ytxt = any(k in t for k in ("yosemite", "half dome", "el capitan", "hetch hetchy", "tunnel view", "glacier point", "bridalveil", "vernal fall", "nevada fall", "tuolumne", "mariposa grove", "tioga", "merced", "firefall", "cathedral", "sentinel", "ahwahnee", "taft point", "mirror lake"))
    meta["yosemite_text"] = ytxt
    if mime.startswith("video") or mime in ("application/ogg",) and ii.get("mediatype") == "VIDEO":
        log["cand_video"].append({**meta, "url": u})
        if not lic_ok(meta["license"]) or not (ytxt or str(meta["via"]).startswith("cat:Yosemite") or str(meta["via"]).startswith("cat:Videos of Yosemite")): meta["rejected"] = "license/topic"; log["rejected"].append(meta); continue
        vids.append((u, meta))
    elif mime.startswith("image") and (ii.get("width") or 0) >= 2000 and ytxt and lic_ok(meta["license"]): imgs.append((ii.get("thumburl") or u, meta))
for u, m in vids: save_video(u, "commons", m)
for u, m in imgs[:MAXI]: save_img(u, "commons", m)

try:
    # ---------------- NPS pages ----------------
    nps_pages = CFG.get("nps_pages", ["https://www.nps.gov/yose/learn/photosmultimedia/videos.htm", "https://www.nps.gov/yose/learn/photosmultimedia/index.htm", "https://www.nps.gov/yose/learn/photosmultimedia/virtualtours.htm", "https://www.nps.gov/yose/learn/photosmultimedia/yosemite-in-motion.htm", "https://www.nps.gov/media/video/gallery.htm?pg=0&id=0&q=yosemite"])
    for page in nps_pages:
        r = get(page)
        if not ok(r): log["probes"][page] = str(r)[:80] if isinstance(r, Exception) else r.status_code; continue
        html = r.text; mp4 = set(re.findall(r'(https?://[^"\'\s>]+\.mp4|/[^"\'\s>]+\.mp4)', html))
        links = set(re.findall(r'href="(/yose/learn/photosmultimedia/[^"#]+|/media/video/view\.htm\?id=[^"]+|/[a-z]+/learn/photosmultimedia/[^"#]*video[^"#]*)"', html))
        log["probes"][page] = {"mp4": len(mp4), "links": len(links)}
        for u in mp4: save_video(urllib.parse.urljoin(page, u), "nps", {"source": "nps", "page": page, "license": "NPS (public domain unless noted)"})
        for l in list(links)[:60]:
            sub = urllib.parse.urljoin(page, l); r2 = get(sub)
            if not ok(r2): continue
            ts = set(re.findall(r'(https?://[^"\'\s>]+\.mp4|/[^"\'\s>]+\.mp4)', r2.text))
            for u in ts: save_video(urllib.parse.urljoin(sub, u), "nps", {"source": "nps", "page": sub, "license": "NPS (public domain unless noted)"})
            for u in list(set(re.findall(r'(https?://www\.nps\.gov/common/uploads/[^"\'\s>]+\.(?:jpg|jpeg))', r2.text, re.I)))[:3]: save_img(u, "nps", {"source": "nps", "page": sub, "license": "NPS (public domain)"})


except Exception as e:
    log['probes']['section_err_'+' pages -----------']=repr(e)[:200]
try:
    # ---------------- archive.org (PD / govt / Prelinger) ----------------
    aq = CFG.get("archive", ["yosemite", "yosemite valley", "half dome", "yosemite national park", "john muir sierra", "hetch hetchy", "el capitan climb"])
    for q in aq:
        url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode({"q": f'({q}) AND mediatype:movies AND (collection:prelinger OR collection:nasa OR licenseurl:*publicdomain* OR licenseurl:*creativecommons* OR collection:usgs OR collection:nationalparkservice OR collection:us_government)', "fl[]": ["identifier", "title", "licenseurl", "year", "collection"], "rows": "30", "output": "json"}, doseq=True)
        r = get(url)
        if not ok(r): log["probes"][f"archive:{q}"] = "fail"; continue
        docs = r.json().get("response", {}).get("docs", []); log["probes"][f"archive:{q}"] = [(d.get("identifier"), d.get("title"), d.get("year")) for d in docs]
        for d in docs:
            tt = (d.get("title") or "") + " " + d["identifier"]
            if not re.search(r"yosemite|half dome|el capitan|hetch|sierra|muir|merced|glacier point|tuolumne", tt, re.I): continue
            m = get(f"https://archive.org/metadata/{d['identifier']}")
            if not ok(m): continue
            fs = [f for f in m.json().get("files", []) if f.get("name", "").lower().endswith((".mp4", ".mpeg4")) and 0 < int(f.get("size", 0)) < 150_000_000]
            if fs:
                f = sorted(fs, key=lambda f: int(f.get("size", 0)))[-1]
                save_video(f"https://archive.org/download/{d['identifier']}/{urllib.parse.quote(f['name'])}", "archive", {"source": "archive.org", "id": d["identifier"], "title": d.get("title"), "license": d.get("licenseurl") or "collection: " + str(d.get("collection")), "year": d.get("year")})
    for ident in CFG.get("archive_ids", []):
        m = get(f"https://archive.org/metadata/{ident}")
        if not ok(m): continue
        mj = m.json(); fs = [f for f in mj.get("files", []) if f.get("name", "").lower().endswith(".mp4") and 0 < int(f.get("size", 0)) < 150_000_000]
        if fs:
            f = sorted(fs, key=lambda f: int(f.get("size", 0)))[-1]; md = mj.get("metadata", {})
            save_video(f"https://archive.org/download/{ident}/{urllib.parse.quote(f['name'])}", "archive", {"source": "archive.org", "id": ident, "title": md.get("title"), "license": md.get("licenseurl") or "see item", "year": md.get("year")})


except Exception as e:
    log['probes']['section_err_'+'hive.org (PD / gov']=repr(e)[:200]
try:
    # ---------------- Library of Congress ----------------
    for q in CFG.get("loc", ["yosemite", "yosemite valley", "half dome"]):
        r = get("https://www.loc.gov/film-and-videos/?" + urllib.parse.urlencode({"q": q, "fo": "json", "c": "40"}))
        if not ok(r): log["probes"][f"loc:{q}"] = "fail"; continue
        try: res = r.json().get("results", [])
        except Exception: res = []
        log["probes"][f"loc:{q}"] = [(x.get("title"), x.get("url")) for x in res[:15]]
        for x in res:
            for rs in x.get("resources", []) if isinstance(x.get("resources"), list) else []:
                pass
            for f in x.get("resources", [{}])[0].get("files", []) if x.get("resources") else []:
                for ff in (f if isinstance(f, list) else [f]):
                    u = ff.get("url", "") if isinstance(ff, dict) else ""
                    if u.endswith(".mp4"): save_video(u, "loc", {"source": "loc", "title": x.get("title"), "page": x.get("url"), "license": "LoC (check rights; PD pre-1929/US govt)"})


except Exception as e:
    log['probes']['section_err_'+'rary of Congress -']=repr(e)[:200]
json.dump(log, open(f"{OUT}/index.json", "w"), indent=1)
print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in log.items() if k != "probes"}), json.dumps({k: v for k, v in log["probes"].items() if not isinstance(v, list)}))
