#!/usr/bin/env python3
"""Weekly analysis helper (2026-12-21): per-post 24h/72h views interpolated from consecutive daily snapshots (/tmp/snaps/*.json copies of content/metrics/YYYY-MM-DD.json + latest.json), number-word hook classifier, slot/weekday/hook/topic/length groups normalised by window median. Edit paths/W0 before use."""
import json,glob,re,statistics as st,datetime as dt,collections
snaps=[]
for f in sorted(glob.glob('/tmp/snaps/*.json')):
    d=json.load(open(f)); snaps.append((dt.datetime.strptime(d['at'][:19],'%Y-%m-%dT%H:%M:%S'),d))
def P(s): 
    s=s.replace('Z','+0000') if s.endswith('Z') else s
    return dt.datetime.strptime(s[:19],'%Y-%m-%dT%H:%M:%S')
def dur(s):
    m=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',s); h,mi,se=[int(x or 0) for x in m.groups()]; return h*3600+mi*60+se
# series per platform: id -> dict(meta, series[(t,views)])
plat={k:{} for k in ['yts','ytl','ig','tt','fb']}
for t,d in snaps:
    for v in d['youtube']['videos']:
        if v['privacy']!='public': continue
        k='yts' if dur(v['duration'])<=60 else 'ytl'
        e=plat[k].setdefault(v['id'],dict(id=v['id'],text=v['title'],at=P(v['published']),dur=dur(v['duration']),ser=[]))
        e['ser'].append((t,v['views']))
    for v in d['instagram']['media']:
        e=plat['ig'].setdefault(v['id'],dict(id=v['id'],text=v['caption'],at=P(v['at']),dur=None,ser=[],x=[]))
        e['ser'].append((t,v['views'])); e['x']=v
    for v in d['tiktok']['videos']:
        e=plat['tt'].setdefault(v['id'],dict(id=v['id'],text=v['title'],at=P(v['at']),dur=v['duration'],ser=[]))
        e['ser'].append((t,v['views']))
    for v in d['facebook']['reels']:
        e=plat['fb'].setdefault(v['id'],dict(id=v['id'],text=v['text'],at=P(v['at']),dur=None,ser=[]))
        e['ser'].append((t,v['fb_reels_total_plays']))
def at_h(e,h):
    tgt=e['at']+dt.timedelta(hours=h); s=e['ser']
    if tgt>snaps[-1][0]: return None
    prev=(e['at'],0)
    for t,v in s:
        if t>=tgt:
            if prev[0]==e['at'] and t-tgt>dt.timedelta(hours=30): return None
            span=(t-prev[0]).total_seconds()
            if span>40*3600 and prev[0]!=e['at']: return None
            return prev[1]+(v-prev[1])*((tgt-prev[0]).total_seconds()/span) if span>0 else v
        if t>=e['at'] : prev=(t,v)
        elif True: prev=prev
    return None
NUM=r'\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion|half|dozen)\b'
CONTRAST=r"\b(never|nobody|no one|vanished|disappeared|died|dead|fell|but|yet|still|instead|only|without|lost|gone)\b"
def hook(t):
    f=re.split(r'[.!?\n]',t.strip())[0][:90].lower()
    if re.search(r'\d',f) or re.search(NUM,f): return 'number'
    if re.search(CONTRAST,f): return 'contrast'
    return 'other'
def topic(t):
    x=t.lower()
    if re.search(r'yosemite|sentinel|half dome|el capitan|tioga|ahwahnee|hetch|glacier point|ice age|valley ice|merced|giant sequoia|mariposa|muir',x): return 'Yosemite'
    if re.search(r'grand canyon|colorado river|condor|powell|kolb|havasu|kaibab|bright angel|cubic feet|cfs|rim|mule|canyon|hance|harvey|phantom|cyanobacteria|crust|artifact|rapid',x): return 'GrandCanyon'
    if re.search(r'zion|angels landing|narrows|kolob|grafton|rockville|springdale|cable mountain|tunnel|lodge|deer|lumber|lake lasted|dynamite|mountain fell|toroweap|dog',x): return 'Zion'
    if re.search(r'yellowstone|elk|bison|geyser|wolf|old faithful',x): return 'Yellowstone'
    return 'other'
def pt(e): 
    l=e['at']-dt.timedelta(hours=8); return l

# ---- run ----


W0=dt.datetime(2026,12,7)
def stats(plt,keyf,label,minage=24):
    rows=[]
    for e in plat[plt].values():
        if e['at']<W0: continue
        if plt=='yts' or plt=='ytl' or True:
            pass
        a24,a72=at_h(e,24),at_h(e,72)
        rows.append((e,a24,a72))
    v24=[r[1] for r in rows if r[1] is not None]; v72=[r[2] for r in rows if r[2] is not None]
    m24=st.median(v24) if v24 else None; m72=st.median(v72) if v72 else None
    print(f'\n== {plt} by {label}: n24={len(v24)} med24={m24} n72={len(v72)} med72={m72}')
    g=collections.defaultdict(lambda:([],[]))
    for e,a,b in rows:
        k=keyf(e)
        if a is not None and m24: g[k][0].append(a/m24)
        if b is not None and m72: g[k][1].append(b/m72)
    for k in sorted(g,key=str):
        r24,r72=g[k]
        f=lambda x:(f'{st.median(x):.2f}' if x else '-')
        print(f'  {k}: n24={len(r24)} r24={f(r24)} | n72={len(r72)} r72={f(r72)}')
lb=lambda d:'<36' if d<36 else ('36-50' if d<=50 else '>50')
for plt in ['yts','ig','tt','fb']:
    stats(plt,lambda e:pt(e).strftime('%H'),'hourPT')
    stats(plt,lambda e:pt(e).strftime('%a'),'weekday')
    stats(plt,lambda e:hook(e['text']),'hook')
    stats(plt,lambda e:topic(e['text']),'topic')
    if plt in('yts','tt'): stats(plt,lambda e:lb(e['dur']),'length')
