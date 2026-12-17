#!/usr/bin/env python3
"""Build the complete Grand Canyon film from p1.mp4 p2.mp4 p3.mp4 (cwd) - usage: gc_film_build.py "t1,t2,t3" /path/to/footage_clone
Same method as zion_film_build.py / yt_film_build.py: each part kept for t seconds (0 = whole, t<0 = cut |t| s off the end), 1080p30 AAC 48k uniform
re-encode, 0.4 s fade at the joins, EN/ES/PT subtitles (ES/PT built from the dub timeline), ES/PT dub tracks with the same cuts, merged chapters.
Optional film end card: out of $FB/gc-film-endcard.mp4 if present (built by gc_endcard.py)."""
import json, os, re, subprocess, sys, textwrap
trims = [float(x) for x in sys.argv[1].split(",")]; FB = sys.argv[2]; WS = os.environ.get("GITHUB_WORKSPACE", ".")
IDS = ["scoizFsVLp8", "tVb-NHcaKPk", "rM0Lx2rsEOA"]
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
D = [dur(f"p{i}.mp4") for i in (1, 2, 3)]
K = [t if t > 0 else (D[i] + t if t < 0 else D[i]) for i, t in enumerate(trims)]
OFF = [0, K[0], K[0] + K[1]]
print("durations", D, "kept", K, "offsets", OFF)
os.makedirs("out", exist_ok=True)
parts = []
for i in range(3):
    o = f"c{i+1}.mp4"; k = K[i]
    vf = "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p"
    if i < 2: vf += f",fade=t=out:st={k-0.4:.3f}:d=0.4"
    if i > 0: vf += ",fade=t=in:st=0:d=0.4"
    af = "aresample=48000,aformat=channel_layouts=stereo" + (f",afade=t=out:st={k-0.4:.3f}:d=0.4" if i < 2 else "") + (",afade=t=in:st=0:d=0.3" if i > 0 else "")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"p{i+1}.mp4", "-t", f"{k:.3f}", "-vf", vf, "-af", af, "-c:v", "libx264", "-preset", "medium",
                    "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", o], check=True)
    parts.append(o)
EC = f"{FB}/gc-film-endcard.mp4"; ECD = 0.0
if os.path.exists(EC):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", EC, "-vf", "scale=1920:1080,fps=30,format=yuv420p,fade=t=in:st=0:d=0.4", "-af", "aresample=48000,aformat=channel_layouts=stereo",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "c4.mp4"], check=True)
    parts.append("c4.mp4"); ECD = dur("c4.mp4")
open("list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", "-movflags", "+faststart", "film.mp4"], check=True)
FILM = dur("film.mp4"); print("film", FILM, "expected", sum(K) + ECD)
assert abs(FILM - sum(K) - ECD) < 1.0
# ---------- subtitles ----------
def ts(s):
    h, m, r = s.split(":"); sec, ms = r.split(","); return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000
def fmt(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000); return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
def sents(x): return [p.strip() for p in re.split(r'(?<=[.!?])\s+', x) if p.strip()]
def read_srt(p):
    out = []
    for blk in re.split(r"\n\s*\n", open(p, encoding="utf-8-sig").read().strip()):
        ln = blk.strip().splitlines()
        if len(ln) >= 3 and "-->" in ln[1]:
            a, b = [ts(x.strip()) for x in ln[1].split("-->")]; out.append((a, b, " ".join(ln[2:])))
    return out
def segs_of(i):
    """EN segments with start/end/slot taken from the EN SRT (cues are consumed per sentence count)."""
    segs = json.load(open(f"{WS}/content/grandcanyon/p{i+1}_segments.json")); cues = read_srt(f"{FB}/grandcanyon-release/p{i+1}/gc_p{i+1}.en.srt")
    n = [len(sents(s["text"])) for s in segs]
    if sum(n) != len(cues):
        print(f"WARN part {i+1}: sentence count {sum(n)} != cues {len(cues)}; fallback proportional"); return None
    res = []; c = 0
    for s, k in zip(segs, n):
        res.append({"id": s["id"], "start": cues[c][0], "end": cues[c + k - 1][1]}); c += k
    for j in range(len(res) - 1): res[j]["slot"] = res[j + 1]["start"] - res[j]["start"]
    res[-1]["slot"] = res[-1]["end"] - res[-1]["start"] + 0.35
    return res
def lang_cues(i, L):
    src = {"es": f"{WS}/content/grandcanyon/p{i+1}_segments_es.json", "pt": f"{WS}/content/grandcanyon/p{i+1}_segments_pt.json"}[L]
    txt = {s["id"]: s["text"] for s in json.load(open(src))}; sg = segs_of(i); out = []
    if sg is None: return out
    d = {"es": f"p{i+1}_es/em_alex", "pt": f"p{i+1}_pt/pm_alex"}[L]
    for s in sg:
        ss = sents(txt.get(s["id"], "")); 
        if not ss: continue
        p = f"{FB}/grandcanyon-narr/{d}/{s['id']}.m4a"
        x = dur(p) if os.path.exists(p) else s["slot"] - 0.35
        tempo = min(1.12, x / (s["slot"] - 0.05)) if x > s["slot"] - 0.05 else 1.0
        span = min(x / tempo, s["slot"] - 0.2); tot = sum(len(y) for y in ss); t = s["start"]
        for y in ss:
            dd = span * len(y) / tot; out.append((t, t + dd - 0.05, textwrap.fill(y, 42))); t += dd
    return out
for L in ("en", "es", "pt"):
    cues = []
    for i in range(3):
        src = lang_cues(i, L) if L != "en" else read_srt(f"{FB}/grandcanyon-release/p{i+1}/gc_p{i+1}.en.srt")
        for a, b, t in src:
            if a >= K[i]: continue
            cues.append((a + OFF[i], min(b, K[i]) + OFF[i], t if L != "en" else textwrap.fill(" ".join(t.split()), 42)))
    open(f"out/gc_film.{L}.srt", "w", encoding="utf-8").write("".join(f"{n+1}\n{fmt(a)} --> {fmt(b)}\n{t}\n\n" for n, (a, b, t) in enumerate(cues)))
    print("srt", L, len(cues))
# ---------- ES / PT dub tracks with the same cuts ----------
for L in ("es", "pt"):
    ins = []; fc = []
    for i in range(3):
        ins += ["-i", f"{FB}/audio-tracks/{IDS[i]}_{L}.m4a"]
        fx = (f",afade=t=out:st={K[i]-0.4:.3f}:d=0.4" if i < 2 else "") + (",afade=t=in:st=0:d=0.3" if i > 0 else "")
        fc.append(f"[{i}:a]atrim=0:{K[i]:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={K[i]:.3f}{fx}[a{i}]")
    n = 3
    if ECD:
        ins += ["-i", "c4.mp4"]; fc.append("[3:a]aresample=48000,aformat=channel_layouts=stereo[a3]"); n = 4
    fc.append("".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[a]")
    # film_<l>.m4a (192k, used by Spotify ES mux) and a low-bitrate copy for the YouTube multi-audio upload (Zion lesson: big files fail processing)
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[a]", "-t", f"{FILM:.3f}", "-c:a", "aac", "-b:a", "192k", f"out/film_{L}.m4a"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"out/film_{L}.m4a", "-t", f"{FILM - 0.05:.3f}", "-c:a", "aac", "-b:a", "80k", "-ac", "2", f"out/film_{L}_yt80k.m4a"], check=True)
    print("dub", L, dur(f"out/film_{L}.m4a"), "yt80k", dur(f"out/film_{L}_yt80k.m4a"), os.path.getsize(f"out/film_{L}_yt80k.m4a") // 1000, "kB")
# ---------- chapters ----------
def chap(i):
    out = []
    for ln in open(f"{FB}/grandcanyon-release/p{i+1}/desc_long.txt", encoding="utf-8"):
        m = re.match(r"^(\d+):(\d\d)\s+(.*)", ln.strip())
        if m:
            t = int(m.group(1)) * 60 + int(m.group(2))
            if t < K[i] - 5: out.append((t + OFF[i], m.group(3)))
    return out
def mmss(t): t = int(t); h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
lines = []
for i, name in enumerate(["Part 1: Ten Men, Four Boats", "Part 2: The People Who Were Already Home", "Part 3: Two Airliners and Leave It As It Is"]):
    for k, (t, title) in enumerate(chap(i)):
        lines.append(f"{mmss(t)} {name}" if k == 0 else f"{mmss(t)} {name.split(':')[0]} · {title}")
if ECD: lines.append(f"{mmss(sum(K))} Thanks for watching")
open("out/chapters.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(open("out/chapters.txt").read())
json.dump({"durations": D, "kept": K, "offsets": OFF, "endcard": ECD, "film": FILM}, open("out/film_cuts.json", "w"))
