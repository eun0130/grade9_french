"""Make mp3 clips (a/<slug>.mp3) for every French line in data.js. Skips clips that exist."""
import asyncio, json, os, re, unicodedata
import edge_tts
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.loads(open(os.path.join(HERE, 'data.js'), encoding='utf-8').read().removeprefix('const D=').rstrip().rstrip(';'))
F, M = 'fr-CA-SylvieNeural', 'fr-CA-AntoineNeural'
def slug(t):
    t = unicodedata.normalize('NFD', t.lower().replace('œ', 'oe'))
    return re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in t if not unicodedata.combining(c))).strip('-')
jobs = {}
def add(t, v=F):
    t = re.sub(r'\(.*?\)', '', t.replace('*', ''))
    s = slug(t)
    if s in jobs and jobs[s][0].lower() != t.lower(): print('COLLISION', jobs[s][0], '|', t)
    jobs.setdefault(s, (t, v))
for w in D['W']:
    add(w['w'])
    for s in w['ex'] + list(w['t'].values()) + [w['clue']]: add(s[0])
for q in D['TALK']: add(q[0], M); add(q[3])
for m in D['MODEL']:
    add(m[1])
    for x in re.findall(r'[^.!?]+[.!?]', m[1]): add(x.strip())
add(D['END'][0])
for v in D['C'].values():
    for fs in v.values():
        for f in fs: add(f)
for e in D['LEX']:
    add(e['h'])
    for x in e['x']: add(x[0])
for b in D['B']:
    for x in b['x']: add(x[0])
for n in range(2, 66):
    if not os.path.exists(os.path.join(HERE, f'day{n}.js')): continue
    E = json.loads(open(os.path.join(HERE, f'day{n}.js'), encoding='utf-8').read().removeprefix('const D=').rstrip().rstrip(';'))
    for w in E['W']:
        add(w['w'])
        for s in w['ex'] + list(w['t'].values()) + [w['clue']]: add(s[0])
    for q in E['TALK']: add(q[0], M); add(q[3])
    for s in E.get('TOOL', {}).get('ex', []): add(s[0])
    for m in E['MODEL']:
        add(m[1])
        for x in re.findall(r'[^.!?]+[.!?]', m[1]): add(x.strip())
    add(E['END'][0])
    for v in E['C'].values():
        for fs in v.values():
            for f in fs: add(f)
    for e in E['LEX']:
        add(e['h'])
        for x in e['x']: add(x[0])
async def main():
    sem = asyncio.Semaphore(8); bad = []
    async def one(s, t, v):
        p = os.path.join(HERE, 'a', s[:90] + '.mp3')
        if os.path.exists(p) and os.path.getsize(p) > 1000: return
        async with sem:
            for k in range(4):
                try:
                    await asyncio.wait_for(edge_tts.Communicate(t, v, rate='-8%').save(p + '.part'), 30); os.replace(p + '.part', p); return
                except Exception as e: err = e; await asyncio.sleep(1 + k)
            bad.append((s, repr(err)))
    os.makedirs(os.path.join(HERE, 'a'), exist_ok=True)
    await asyncio.gather(*(one(s, *j) for s, j in jobs.items()))
    print(len(jobs), 'clips', 'failed', bad)
asyncio.run(main())
