#!/usr/bin/env python3
"""Yosemite topical stills collector (Wikimedia Commons only; public domain / CC0 / CC BY / CC BY-SA).
Usage: collect_yosemite_stills.py OUTDIR [EXCLUDE_INDEX_JSON ...]   Picks the top few images per topic term so every Short/Story can get a still that matches its story.
Writes OUT/img/commons_<md5-10>.<ext> + OUT/index.json (same fields as collect_yosemite_media.py)."""
import json, os, re, sys, urllib.parse, hashlib, time
from curl_cffi import requests as cr
OUT = sys.argv[1]; EXC = sys.argv[2:]
os.makedirs(f"{OUT}/img", exist_ok=True)
S = cr.Session(impersonate="chrome"); UA = {"User-Agent": "AlphaDogSocialBot/1.0 (https://github.com/Rodantmat/Alphadog-Social)"}
OKLIC = re.compile(r"public domain|pd[- ]|cc0|cc[- ]by|cc by|attribution|usgov|us gov|nps|nasa|usgs|no known copyright|government", re.I)
BADLIC = re.compile(r"\bnc\b|non-?commercial|\bnd\b|no derivative|fair use|all rights", re.I)
def lic_ok(l): return bool(l) and bool(OKLIC.search(l)) and not BADLIC.search(l)
def get(url, **kw):
    try: return S.get(url, timeout=kw.pop("timeout", 60), headers=UA, **kw)
    except Exception as e: return e
def ok(r): return not isinstance(r, Exception) and r.status_code == 200
API = "https://commons.wikimedia.org/w/api.php?"
def capi(p):
    for wait in (0, 8, 25, 60):
        time.sleep(wait)
        r = get(API + urllib.parse.urlencode({**p, "format": "json"}))
        if ok(r):
            try: return r.json()
            except Exception: pass
    return {}
have_titles = set(); have_terms = {}
for f in EXC:
    try:
        for i in json.load(open(f)).get("img", []):
            have_titles.add(i.get("title"))
            if i.get("term"): have_terms[i["term"]] = have_terms.get(i["term"], 0) + 1
    except Exception: pass
# (term, keyword that must occur in title/description, max images)
TERMS = [
 ("Hetch Hetchy Valley", "hetch", 4), ("O'Shaughnessy Dam", "shaughnessy", 3), ("Wapama Falls", "wapama", 2), ("Hetch Hetchy Reservoir", "hetch", 3), ("Hetch Hetchy before dam", "hetch", 2),
 ("Raker Act Hetch Hetchy", "hetch", 2), ("John Muir", "muir", 5), ("John Muir Yosemite", "muir", 4), ("Sierra Club outing", "sierra club", 3), ("Robert Underwood Johnson", "johnson", 1),
 ("Tuolumne Meadows", "tuolumne", 5), ("Lyell Glacier", "lyell", 2), ("Yosemite sheep grazing", "sheep", 2), ("glacial polish Yosemite", "glaci", 2), ("Yosemite glacier erratic", "erratic", 2),
 ("Yosemite firefall", "firefall", 5), ("Glacier Point Hotel", "glacier point", 3), ("Horsetail Fall", "horsetail", 4), ("Ahwahnee Hotel", "ahwahnee", 4), ("Wawona Tunnel", "wawona", 2),
 ("Tioga Road", "tioga", 4), ("Tioga Pass", "tioga", 2), ("Mariposa Grove", "mariposa", 4), ("Grizzly Giant", "grizzly", 3), ("Wawona Hotel", "wawona", 2),
 ("Dawn Wall El Capitan", "dawn wall", 3), ("The Nose El Capitan climbers", "climb", 3), ("Alex Honnold", "honnold", 2), ("Half Dome cables", "cable", 2),
 ("Yosemite flood 1997", "flood", 3), ("Merced River flood Yosemite", "flood", 3), ("Rim Fire", "rim fire", 4), ("Yosemite wildfire smoke", "fire", 3),
 ("Yosemite Valley crowds", "crowd", 2), ("Yosemite traffic", "traffic", 2), ("Yosemite Valley Visitor Center", "yosemite", 2),
 ("Yosemite Falls", "yosemite fall", 5), ("Bridalveil Fall", "bridalveil", 4), ("Vernal Fall", "vernal", 3), ("Nevada Fall", "nevada", 3), ("Illilouette Fall", "illilouette", 1),
 ("Merced River Yosemite", "merced", 4), ("Cathedral Rocks Yosemite", "cathedral", 2), ("Sentinel Rock", "sentinel", 2), ("Mirror Lake Yosemite", "mirror lake", 2), ("Glacier Point", "glacier point", 4),
 ("Yosemite Valley 1860s Watkins", "watkins", 4), ("Carleton Watkins Yosemite", "watkins", 3), ("Albert Bierstadt Yosemite", "bierstadt", 3), ("Galen Clark", "galen", 2), ("James Hutchings", "hutchings", 2),
 ("Yosemite Grant Lincoln 1864", "grant", 2), ("Ahwahneechee", "ahwahnee", 2), ("Miwok Yosemite basket", "miwok", 3), ("Yosemite Indian Field Days", "indian", 2), ("Yosemite black oak acorns", "acorn", 2),
 ("Stephen Mather", "mather", 3), ("National Park Service ranger Yosemite", "ranger", 3), ("Yosemite Army cavalry", "cavalry", 3), ("Yosemite soldiers 1890s", "soldier", 2), ("Theodore Roosevelt Yosemite", "roosevelt", 2),
 ("Benjamin Harrison", "harrison", 1), ("Woodrow Wilson", "wilson", 1), ("Yosemite Valley sunset", "yosemite", 3), ("Yosemite winter snow", "yosemite", 3), ("Yosemite autumn", "yosemite", 3),
 ("Yosemite black bear", "bear", 3), ("Yosemite deer meadow", "yosemite", 2), ("Yosemite granite dome", "yosemite", 3), ("Cathedral Peak", "cathedral", 2), ("Clouds Rest", "clouds rest", 2), ("North Dome Yosemite", "dome", 2),
 ("Lembert Dome", "lembert", 2), ("Mono Pass Yosemite", "yosemite", 1), ("Hetch Hetchy Railroad", "hetch", 1), ("San Francisco 1906 earthquake fire", "1906", 3), ("Yosemite stagecoach", "stage", 2), ("Yosemite tourists 1900", "yosemite", 3),
]
MAXI = 140
seen = set(have_titles); cand = []
for term, kw, cap in TERMS:
    if have_terms.get(term, 0) >= cap: continue
    cap -= have_terms.get(term, 0)
    time.sleep(1.5)
    d = capi({"action": "query", "list": "search", "srsearch": f"{term} filetype:bitmap", "srnamespace": "6", "srlimit": "20"})
    titles = [m["title"] for m in d.get("query", {}).get("search", []) if m["title"] not in seen]
    if not titles: continue
    pages = capi({"action": "query", "titles": "|".join(titles), "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": "2400"}).get("query", {}).get("pages", {})
    got = 0
    for p in sorted(pages.values(), key=lambda p: titles.index(p["title"]) if p.get("title") in titles else 99):
        if got >= cap: break
        ii = (p.get("imageinfo") or [{}])[0]; u = ii.get("url"); em = ii.get("extmetadata") or {}
        if not u or not (ii.get("mime", "").startswith("image")) or p["title"] in seen: continue
        lic = (em.get("LicenseShortName") or {}).get("value")
        desc = re.sub("<[^>]+>", "", (em.get("ImageDescription") or {}).get("value", ""))[:220]
        t = (p["title"] + " " + desc).lower()
        if not lic_ok(lic) or (ii.get("width") or 0) < 1600 or kw not in t: continue
        if not any(k in t for k in ("yosemite", "hetch", "half dome", "el capitan", "tuolumne", "muir", "mariposa", "glacier point", "sierra", "merced", "ahwahnee", "bridalveil", "horsetail", "tioga", "wawona", "watkins", "bierstadt", "sentinel", "cathedral", "lembert", "mather", "firefall", "illilouette", "vernal", "nevada fall", "honnold", "dawn wall", "rim fire", "raker", "shaughnessy", "wapama", "galen", "hutchings", "miwok", "ahwahneechee", "lyell", "clouds rest", "roosevelt", "harrison", "wilson", "1906", "sierra club")): continue
        seen.add(p["title"]); got += 1
        cand.append({"source": "wikimedia", "title": p["title"], "license": lic, "artist": re.sub("<[^>]+>", "", (em.get("Artist") or {}).get("value", ""))[:120], "desc": desc,
                     "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(p["title"].replace(" ", "_")), "term": term, "w0": ii.get("width"), "h0": ii.get("height"), "url": ii.get("thumburl") or u})
    time.sleep(0.5)
log = {"img": [], "fail": [], "n_cand": len(cand)}
for m in cand[:MAXI]:
    u = m.pop("url"); ext = os.path.splitext(urllib.parse.urlparse(u).path)[1].lower() or ".jpg"
    if ext not in (".jpg", ".jpeg", ".png"): ext = ".jpg"
    name = f"commons_{hashlib.md5(u.encode()).hexdigest()[:10]}{ext}"
    r = get(u, timeout=120)
    for wait in (15, 40):
        if not isinstance(r, Exception) and r.status_code == 429: time.sleep(wait); r = get(u, timeout=120)
    time.sleep(2)
    if not ok(r) or len(r.content) < 60_000: log["fail"].append(m["title"]); continue
    open(f"{OUT}/img/{name}", "wb").write(r.content); m.update(file=f"img/{name}", src_url=u); log["img"].append(m)
json.dump(log, open(f"{OUT}/index.json", "w"), indent=1)
print(len(log["img"]), "images", len(log["fail"]), "fail", log["n_cand"], "cand")
