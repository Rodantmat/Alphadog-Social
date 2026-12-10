#!/usr/bin/env python3
"""Set the Related video (Short -> full documentary) in YouTube Studio from the cloud (no public API exists for it).
env: VIDEO_IDS  comma list of Short ids, or 'auto' = every public Short in content/metrics/latest.json
     DRY=1 only reports what it would do.  Film = resolved from the Short's description: youtu.be/<filmid> (FILM_MAP) or 'documentary (…, <Title>)'.
Uses the encrypted rolling Studio session (yt_studio_session). Stops on any login/challenge. Never touches anything but the Related video field."""
import sys, os, re, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(__file__))
import yt_studio_session as S
OUT = os.environ.get("QA_DIR", "/tmp/ytqa"); os.makedirs(OUT, exist_ok=True)
DRY = os.environ.get("DRY", "") in ("1", "true")
ids = os.environ.get("VIDEO_IDS", "auto").strip()
if ids == "auto":
    m = json.load(open("content/metrics/latest.json"))
    ids = [v["id"] for v in m["youtube"]["videos"] if v["privacy"] == "public" and "#Shorts" in v["title"]]
else: ids = [i.strip() for i in ids.split(",") if i.strip()]
REL = re.compile(r"^(Related video|Vídeo relacionado)", re.I)
FILM_MAP = {"ugASzW14E9s": "The Complete Story", "30zzYRt_Mgk": "The Impossible Tunnel", "1KUANk1uGtU": "The Day the Mountain Fell",
            "Hlr80lyDlwA": "Zion's Deadliest Day", "tVb-NHcaKPk": "Already Home", "rM0Lx2rsEOA": "Two Airliners, a Dam",
            "scoizFsVLp8": "Ten Men, Four Boats", "nEf7KCM5Ors": "All Three Parts", "jbZbPS173wc": "13 Days in Yellowstone"}
def film_title(desc):
    u = re.search(r"youtu\.be/([\w-]{11})", desc)
    if u and u.group(1) in FILM_MAP: return FILM_MAP[u.group(1)]
    m = re.search(r"documentary \(([^)]*)\)", desc, re.I)
    if not m: return None
    t = re.sub(r"^(Zion,\s*)?Part \d+[:,]\s*", "", m.group(1))
    return t.strip()
def related_row(pg):
    return pg.locator("ytcp-video-metadata-editor-sidepanel, ytcp-video-metadata-editor").get_by_text(REL).first
done, skipped, failed = [], [], []
with sync_playwright() as p:
    b, ctx, pg = S.open_browser(p)
    S.goto(pg, S.STUDIO); st = S.status(pg, need_channel=False); print("[studio] status:", st)
    if st != "ok": S.shot(pg, f"{OUT}/status_{st}.png"); b.close(); sys.exit(2)
    for vid in ids:
        try:
            S.goto(pg, f"https://studio.youtube.com/video/{vid}/edit", settle=7000)
            if S.status(pg, need_channel=False) != "ok": failed.append((vid, "session")); break
            desc = pg.evaluate("() => (document.querySelector('#description-textarea')||{}).innerText || ''")
            title = film_title(desc)
            if not title: skipped.append((vid, "no film reference in description")); continue
            pg.mouse.wheel(0, 8000); pg.wait_for_timeout(1500)
            row = pg.get_by_text(REL).first
            row.scroll_into_view_if_needed(timeout=10000)
            box = row.locator("xpath=ancestor::ytcp-dropdown-trigger[1]")
            if box.count() == 0: box = row.locator("xpath=..")
            box = box.first
            cur = (box.inner_text() or "").replace("\\n", " ")
            unset = "None" in cur or "Nenhum" in cur or cur.strip().lower() in ("related video", "vídeo relacionado")
            if not unset and "#shorts" not in cur.lower():
                skipped.append((vid, "already set: " + cur[:50])); print(vid, "already set"); continue
            if DRY: skipped.append((vid, f"would link -> {title}")); print(vid, "DRY ->", title); continue
            DLG = pg.locator("ytcp-dialog", has_text=re.compile(r"específico|specific video", re.I)).last
            SB = "input, [role=textbox], [contenteditable=true]"
            opened = False
            for how in ("row", "box"):
                try:
                    (row if how == "row" else box).click(timeout=5000)
                except Exception as e: print(vid, "click", how, "failed:", str(e)[:80])
                try: DLG.wait_for(state="visible", timeout=6000); opened = True; break
                except Exception: pass
            if not opened:
                print(vid, "DIALOGS", pg.evaluate("() => [...document.querySelectorAll('ytcp-dialog')].map(d => (d.innerText||'').slice(0,80).replace(/\\n/g,' | ')).join(' ## ')")); failed.append((vid, "picker did not open")); S.shot(pg, f"{OUT}/noopen_{vid}.png"); continue
            sb = DLG.locator(SB).first
            sb.fill(title[:40]); sb.press("Enter"); pg.wait_for_timeout(2500)
            opt = DLG.get_by_role("option", name=re.compile(r"^(?!.*#shorts)(?=.*" + re.escape(title[:30]) + ")", re.I))
            if opt.count() != 1: failed.append((vid, f"{opt.count()} matches for '{title[:30]}'")); pg.keyboard.press("Escape"); continue
            opt.first.click(); pg.wait_for_timeout(1500)
            pg.get_by_role("button", name=re.compile(r"^(Save|Salvar)$", re.I)).first.click(); pg.wait_for_timeout(4000)
            S.goto(pg, f"https://studio.youtube.com/video/{vid}/edit", settle=6000); pg.mouse.wheel(0, 8000); pg.wait_for_timeout(1500)
            if title[:25].lower() in pg.evaluate("() => document.body.innerText").lower(): done.append((vid, title)); print(vid, "LINKED ->", title)
            else: failed.append((vid, "did not persist")); S.shot(pg, f"{OUT}/fail_{vid}.png")
        except Exception as e: failed.append((vid, str(e)[:120])); S.shot(pg, f"{OUT}/err_{vid}.png")
        S.pause(2, 4)
    S.save(ctx); b.close()
print("RESULT", json.dumps({"linked": done, "skipped": skipped, "failed": failed}, ensure_ascii=False))
try:   # report log (owner 2026-11-08: every scheduled job writes a log that can be read and analyzed)
    import time as _t
    os.makedirs("content/logs", exist_ok=True); LOG = "content/logs/yt-link.md"
    old = open(LOG).read().split("\n## ")[-149:] if os.path.exists(LOG) else []
    head = "# yt-link log (newest last; each run: linked / already-set / failed)\n"
    ent = f"{_t.strftime('%Y-%m-%dT%H:%MZ', _t.gmtime())} {'ALERT' if failed else 'OK'} linked={len(done)} skipped={len(skipped)} failed={len(failed)}" + "".join(f"\n- LINKED {v} -> {t}" for v, t in done) + "".join(f"\n- FAILED {v}: {w}" for v, w in failed)
    body = "\n## ".join([x for x in old if x and not x.startswith("# yt-link log")] + [ent])
    open(LOG, "w").write(head + "\n## " + body + "\n")
except Exception as e: print("log write failed:", e)
sys.exit(1 if failed else 0)
