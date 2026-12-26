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
sys.path.insert(0, HERE); import build_comic
rj = lambda f, k: json.loads(open(os.path.join(HERE, f), encoding='utf-8').read().removeprefix(f'const {k}=').rstrip().rstrip(';'))
DAYS = {1: D}; DAYS.update({int(re.search(r'day(\d+)', f)[1]): rj(f, 'D') for f in glob.glob(os.path.join(HERE, 'day*.js'))})
OLD = set()   # sounds that days 1 to 130 use: always in a/
def take(ds):
    """the lines of these days and of their dictionary"""
    for n in sorted(ds):
        for t, man in build_comic.day_lines(DAYS[n]): add(t, M if man else F)
        for b in DAYS[n].get('B', []):
            for x in b['x']: add(x[0])
    for e in D['LEX'] + [e for f in sorted({DAYS[n]['lex'] for n in ds if DAYS[n].get('lex')}) for e in rj(f, 'LEXF')['LEX']]:
        add(e['h'])
        for x in e['x']: add(x[0])
    C = build_comic.jobs({n: DAYS[n] for n in ds})   # comic lines: {slug: (text, voice, pitch, rate)}; a plain line another day already has keeps its clip
    for s, j in C.items(): jobs.setdefault(s, j)
take([n for n in DAYS if n <= 130]); OLD = {s[:90] for s in jobs}
if max(DAYS) > 130: take([n for n in DAYS if n > 130])
LIST = os.path.join(HERE, '..', 'tools', 'audio1.txt'); A2 = os.path.join(HERE, '..', 'french_audio2', 'a')
def path(s):
    """a/ for the sounds of days 1 to 130 and for every name on the list; the sister repository french_audio2 for the rest"""
    s = s[:90]; return os.path.join(HERE, 'a' if s in OLD or s in build_comic.A1() else A2, s + '.mp3')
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
        p = path(s)
        if os.path.exists(p) and os.path.getsize(p) > 1000: return
        async with sem:
            for k in range(4):
                try:
                    await asyncio.wait_for(edge_tts.Communicate({'vis': 'visse'}.get(t, t).replace('?!', '?'), v, rate=rate, pitch=pitch).save(p + '.part'), 30); os.replace(p + '.part', p); return
                except Exception as e: err = e; await asyncio.sleep(1 + k)
            bad.append((s, repr(err)))
    os.makedirs(os.path.join(HERE, 'a'), exist_ok=True); os.makedirs(A2, exist_ok=True); fx()
    if new := OLD - build_comic.A1(): open(LIST, 'w', encoding='utf-8', newline='\n').write('\n'.join(sorted(build_comic.A1() | new)) + '\n')
    await asyncio.gather(*(one(s, *j) for s, j in jobs.items()))
    print(len(jobs), 'clips', 'failed', bad)
if __name__ == "__main__": asyncio.run(main())
