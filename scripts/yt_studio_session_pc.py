#!/usr/bin/env python3
"""PC version of yt_studio_session: drives the dedicated signed-in Chrome profile (D:\\_Organizer\\yt_profile, debug port 9333) instead of cookie secrets."""
import json, os, random, re, subprocess, sys, time, urllib.request
CHANNEL = os.environ.get("YT_STUDIO_CHANNEL", "AlphaDog Studio")
STUDIO = "https://studio.youtube.com/"
PORT = 9333; PROFILE = r"D:\_Organizer\yt_profile"; CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
def _up():
    try: urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json/version", timeout=2); return True
    except Exception: return False
def open_browser(p):
    if not _up():
        subprocess.Popen([CHROME, f"--user-data-dir={PROFILE}", f"--remote-debugging-port={PORT}", "--no-first-run"])
        for _ in range(30):
            if _up(): break
            time.sleep(1)
    b = p.chromium.connect_over_cdp(f"http://127.0.0.1:{PORT}"); ctx = b.contexts[0]; pg = ctx.new_page()
    print("browser: dedicated profile", b.version); return b, ctx, pg
def save(context): print("session: persistent profile (nothing to save)")
def pause(lo=1.2, hi=3.5): time.sleep(random.uniform(lo, hi))
def goto(pg, url, settle=6000):
    pg.goto(url, wait_until="domcontentloaded", timeout=90000)
    try: pg.wait_for_load_state("networkidle", timeout=30000)
    except Exception: pass
    pg.wait_for_timeout(settle + random.randint(0, 2500))

CHALLENGE = re.compile(r"(verify it.s you|confirm it.s you|this extra step shows|unusual activity|couldn.t sign you in|"
                       r"2-step verification|enter the code|captcha|try another way|suspicious)", re.I)
def mask_url(u): return re.sub(r"[?#].*$", "", u)
def status(pg, need_channel=True):
    """'ok' | 'login' | 'challenge' | 'wrong_channel' | 'unknown'"""
    u = pg.url
    try: t = pg.inner_text("body", timeout=15000)[:20000]
    except Exception: t = ""
    if "accounts.google.com" in u:
        return "challenge" if ("challenge" in u or CHALLENGE.search(t)) else "login"
    if CHALLENGE.search(t[:3000]): return "challenge"
    if "studio.youtube.com" not in u: return "unknown"
    if not need_channel: return "ok"
    if CHANNEL.lower() in t.lower(): return "ok"
    try:  # channel name is in the left drawer; give it a moment
        pg.wait_for_selector(f"text={CHANNEL}", timeout=15000); return "ok"
    except Exception: return "wrong_channel" if re.search(r"Dashboard|Content|Analytics", t) else "unknown"

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"\+?\d[\d ()-]{8,}\d")
def redact(s): return PHONE.sub("<phone>", EMAIL.sub("<email>", s))
_BLUR_JS = r"""() => {
  const re = /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/;
  const els = [];
  document.querySelectorAll('img').forEach(i => { const s = i.src || ''; if (/googleusercontent|ggpht|gstatic.com\/.*avatar/.test(s)) els.push(i); });
  document.querySelectorAll('#avatar-btn, ytcp-topbar-avatar, [aria-label*="Account"], [data-email], [data-identifier]').forEach(e => els.push(e));
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = w.nextNode())) { if (re.test(n.nodeValue) && n.parentElement) els.push(n.parentElement); }
  els.forEach(e => { e.setAttribute('data-adblur', e.style.filter || ''); e.style.filter = 'blur(14px)'; });
  return els.length; }"""
_UNBLUR_JS = "() => document.querySelectorAll('[data-adblur]').forEach(e => { e.style.filter = e.getAttribute('data-adblur'); e.removeAttribute('data-adblur'); })"
def shot(pg, path):
    """Screenshot with account avatars and any email-like text blurred (safe for the public release)."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    try:
        pg.evaluate(_BLUR_JS); pg.screenshot(path=path, full_page=True); pg.evaluate(_UNBLUR_JS)
    except Exception as e: print("screenshot failed:", path, str(e)[:100])
def dump(pg, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    try: t = pg.inner_text("body", timeout=15000)
    except Exception as e: t = f"<inner_text failed: {e}>"
    open(path, "w").write(f"URL: {mask_url(pg.url)}\n\n" + redact(t))

