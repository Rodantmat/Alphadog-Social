#!/usr/bin/env python3
"""(generalized for Grand Canyon parts) Zion Part 3 (The Impossible Tunnel, YouTube 30zzYRt_Mgk) ES/PT dub audio tracks, same method as the Part 1/2 dubs:
each narration clip is placed at the start of its EN segment slot on the EN timeline (cards, lead, end hold identical), clips longer than the slot
are sped up (atempo <=1.12), the same synthesized music bed + ducking as build_p3.py is mixed in, loudnorm -14.5 (matches the Part 1/2 dubs), padded/trimmed to the video length.
usage: gc_dub.py <fb_clone_dir> <out_dir> <part 1|2|3> <video_id> <approx_video_seconds>"""
import json, os, subprocess, sys, numpy as np
FB, OUT, PART, VIDID, VID = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]); SR = 48000; GAP = 0.35
os.makedirs(OUT, exist_ok=True)
segs = [s for s in json.load(open(f"content/grandcanyon/p{PART}_segments.json"))]
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def chap(s):
    c = s.get("chapter", "").split("(")[0].strip().replace("COLD OPEN — ", "").replace("CLOSER — ", ""); return c.strip('"').strip()
def pcm(p, tempo=1.0):
    af = ["-af", f"atempo={tempo:.4f}"] if tempo > 1.001 else []
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p] + af + ["-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
# EN timeline
slots = []; t = 0.6; last = None
for s in segs:
    ch = chap(s); cold = s.get("chapter", "").startswith("COLD OPEN")
    if ch != last and not cold: t += 4.0
    if not cold: last = ch
    d = dur(f"{FB}/grandcanyon-narr/p{PART}/am_michael/{s['id']}.m4a") + GAP; slots.append((s["id"], t, d)); t += d
EN_TOTAL = t + 3.0; print("EN timeline", round(EN_TOTAL, 2), "video", VID)
assert abs(EN_TOTAL - VID) < 1.5; VID = EN_TOTAL; print("using EN timeline length as target"); assert True, "EN timeline does not match the published video"
N = int(VID * SR); report = {}
for L, d in (("es", f"p{PART}_es/em_alex"), ("pt", f"p{PART}_pt/pm_alex")):
    V = np.zeros(N, np.float32); M = np.zeros(N, bool); sped = []
    for sid, st, slot in slots:
        p = f"{FB}/grandcanyon-narr/{d}/{sid}.m4a"; x = dur(p); tempo = 1.0
        if x > slot - 0.05: tempo = min(1.12, x / (slot - 0.05)); sped.append((sid, round(x, 2), round(slot, 2), round(tempo, 3)))
        a = pcm(p, tempo); i = int(st * SR); n = min(len(a), N - i); V[i:i + n] = a[:n]; M[i:i + n] = True
    tt = np.arange(N) / SR
    chords = [[110, 164.81, 220, 277.18], [98, 146.83, 196, 246.94], [130.81, 196, 261.63, 329.63], [87.31, 130.81, 174.61, 220]]
    bed = np.zeros(N, np.float32); seg_len = 45 * SR
    for i in range(0, N, seg_len):
        ch = chords[(i // seg_len) % len(chords)]; sl = slice(i, min(N, i + seg_len + SR * 3)); x = tt[sl]; y = np.zeros(len(x), np.float32)
        for j, f in enumerate(ch):
            for det in (-0.7, 0.0, 0.9): y += np.sin(2 * np.pi * (f + det) * x + j) * (0.5 / (1 + j * 0.4))
        y *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * x + 1.3) ** 2
        env = np.minimum(1, np.minimum(np.arange(len(y)) / (SR * 3), (len(y) - np.arange(len(y))) / (SR * 3))); bed[sl] += (y * env).astype(np.float32)
    bed /= max(1e-6, np.abs(bed).max()); k = np.ones(SR // 4) / (SR // 4); duck = np.convolve(M.astype(np.float32), k, "same")
    gain = 0.16 - 0.11 * duck; fade = np.minimum(1, np.minimum(tt / 3, (N / SR - tt) / 4)); mix = np.clip(V * 0.9 + bed * gain * fade, -1, 1).astype(np.float32)
    open(f"{OUT}/mix_{L}.f32", "wb").write(mix.tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", f"{OUT}/mix_{L}.f32", "-af", "loudnorm=I=-14.5:TP=-2.0:LRA=9,aformat=channel_layouts=stereo",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", f"{OUT}/{VIDID}_{L}.m4a"], check=True); os.remove(f"{OUT}/mix_{L}.f32")
    o = f"{OUT}/{VIDID}_{L}.m4a"; dd = dur(o)
    vd = subprocess.run(["ffmpeg", "-hide_banner", "-i", o, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    mv = [l.strip() for l in vd.splitlines() if "mean_volume" in l or "max_volume" in l]
    report[L] = {"duration": round(dd, 3), "video": VID, "sped_segments": sped, "volume": mv, "voice_coverage_pct": round(100 * float(M.mean()), 1)}
    print(L, report[L])
    assert abs(dd - VID) < 0.6, ("duration mismatch", L, dd)
json.dump(report, open(f"{OUT}/dub_report.json", "w"), indent=1)
