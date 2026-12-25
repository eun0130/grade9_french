"""Make mp3 clips (a/<slug>.mp3) for every French line in data.js. Skips clips that exist."""
import asyncio, glob, json, math, os, random, re, struct, subprocess, sys, unicodedata, wave
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.loads(open(os.path.join(HERE, 'data.js'), encoding='utf-8').read().removeprefix('const D=').rstrip().rstrip(';'))
F, M = 'fr-CA-SylvieNeural', 'fr-CA-AntoineNeural'
def slug(t):
    t = unicodedata.normalize('NFD', t.lower().replace('œ', 'oe'))
    s = re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in t if not unicodedata.combining(c))).strip('-')
    return re.sub(r'^(aux|con|nul|prn|com\d|lpt\d)$', r'\1-w', s)  # device names on Windows: git cannot open a/aux.mp3 (same rule in app.js slug)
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
def day_jobs(E):
    for w in E['W']:
        add(w['w'])
        for s in w['ex'] + list(w['t'].values()) + [w['clue']]: add(s[0])
    for q in E['TALK']: add(q[0], M); add(q[3])
    for s in E.get('TOOL', {}).get('ex', []): add(s[0])
    for m in E['MODEL']:
        add(m[1])
        for x in re.findall(r'[^.!?]+[.!?]', m[1]): add(x.strip())
    if E.get('END'): add(E['END'][0])
    for v in E['C'].values():
        for fs in v.values():
            for f in fs: add(f)
    for l in E.get('READ', {}).get('lines', []) + E.get('SOUND', {}).get('lines', []): add(l[0])  # Grade 10 fields
    for q in E.get('SPEAK', []): add(q[0], M); add(q[2])
    for q in E.get('AROUND', []): add(q[1])
    for q in E.get('PAIR', {}).get('q', []): add(q[0], M)
    for c in E.get('COG', []): add(c[0])
    for x in E.get('EXAM', []):  # midterm part 1: both texts, line by line
        for l in x['READ']['lines']: add(l[0])
    for t in E.get('TABLE', []):
        for f in t[2]: add(f)
    for q in E.get('DIAG', []):
        if q['q'] == 'tense': add(q['s'])
        if q['q'] == 'gap': add(q['g'][0].replace('___', q['g'][1][0]))
        if q['q'] == 'lie': [add(x) for x in q['l'][:3]]
LEXF = {'LEX': []}
for f in sorted(glob.glob(os.path.join(HERE, 'day*.js')), key=lambda p: int(re.search(r'day(\d+)', p)[1])):
    E = json.loads(open(f, encoding='utf-8').read().removeprefix('const D=').rstrip().rstrip(';'))
    if E.get('lex') and LEXF['LEX'] == []:  # one dictionary file serves every day: its entries are the sentences of all days
        LEXF = json.loads(open(os.path.join(HERE, E['lex']), encoding='utf-8').read().removeprefix('const LEXF=').rstrip().rstrip(';'))
    day_jobs(E)
for e in LEXF['LEX']:
    add(e['h'])
    for x in e['x']: add(x[0])
sys.path.insert(0, HERE); import build_comic
DAYS = {1: D}; DAYS.update({int(re.search(r'day(\d+)', f)[1]): json.loads(open(f, encoding='utf-8').read().removeprefix('const D=').rstrip().rstrip(';')) for f in glob.glob(os.path.join(HERE, 'day*.js'))})
CJ = build_comic.jobs(DAYS)   # comic lines: {slug: (text, voice, pitch, rate)}; a plain line another day already has keeps its clip
def fx():
    """sound effects drawn with numbers: (start Hz, end Hz, seconds, harshness, noise)"""
    H = (0, 0, .15, 1, 0); T = (210, 80, .08, 4, 0)
    S = {'toc': [T, H, T, H, T, H], 'gaston': [(330, 420, .16, 3, 0), (0, 0, .05, 1, 0), (400, 270, .32, 3, 0)], 'max': [(260, 150, .13, 4, 0), (0, 0, .1, 1, 0), (240, 130, .16, 4, 0)],
         'ding': [(1320, 1310, .7, .6, 0)], 'crunch': [(120, 60, .09, 2, 1), (0, 0, .04, 1, 0), (150, 60, .12, 2, 1), (0, 0, .03, 1, 0), (110, 50, .1, 2, 1)]}
    assert set(S) == set(build_comic.FXN)
    for name, parts in S.items():
        p = os.path.join(HERE, 'a', f'fx-{name}.mp3')
        if os.path.exists(p): continue
        R = 22050; out = []; ph = 0; rnd = random.Random(1)
        for a, b, s, g, nz in parts:
            n = int(R * s)
            for q in range(n):
                x = q / n; ph += (a + (b - a) * x) * (1 + .05 * math.sin(x * 60) * (name != 'ding')) / R; env = min(1, x * 14, (1 - x) * 7) if a else 0
                if name == 'ding': env = min(1, x * 60) * math.exp(-5 * x)
                out.append(env * .5 * (rnd.uniform(-1, 1) if nz else math.tanh(g * (math.sin(6.283 * ph) + .5 * math.sin(12.566 * ph) + .35 * math.sin(18.85 * ph)))))
        w = p + '.wav'
        with wave.open(w, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(R); f.writeframes(b''.join(struct.pack('<h', int(v * 26000)) for v in out))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-b:a', '48k', p], check=True); os.remove(w)
async def main():
    import edge_tts
    sem = asyncio.Semaphore(8); bad = []
    async def one(s, t, v, pitch='+0Hz', rate='-8%'):
        p = os.path.join(HERE, 'a', s[:90] + '.mp3')
        if os.path.exists(p) and os.path.getsize(p) > 1000: return
        async with sem:
            for k in range(4):
                try:
                    await asyncio.wait_for(edge_tts.Communicate(t.replace('?!', '?'), v, rate=rate, pitch=pitch).save(p + '.part'), 30); os.replace(p + '.part', p); return
                except Exception as e: err = e; await asyncio.sleep(1 + k)
            bad.append((s, repr(err)))
    os.makedirs(os.path.join(HERE, 'a'), exist_ok=True); fx()
    for s, j in CJ.items():
        if s not in jobs: jobs[s] = j
    await asyncio.gather(*(one(s, *j) for s, j in jobs.items()))
    print(len(jobs), 'clips', 'failed', bad)
if __name__ == "__main__": asyncio.run(main())
