"""Bundle a/*.mp3 into voice-*.js (slug -> base64) for hosts that limit the number of files."""
import base64, glob, json, os, re, unicodedata
D = json.loads(open('data.js', encoding='utf-8').read().removeprefix('const D=').rstrip().rstrip(';'))
def slug(t):
    t = unicodedata.normalize('NFD', re.sub(r'\(.*?\)', '', t.replace('*', '')).lower().replace('œ', 'oe'))
    return re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in t if not unicodedata.combining(c))).strip('-')[:90]
verbs = {slug(f) for v in D['C'].values() for fs in v.values() for f in fs}
words = {slug(t) for e in D['LEX'] for t in [e['h']] + [x[0] for x in e['x']]} | {slug(x[0]) for b in D['B'] for x in b['x']}
g = {'voice-day1.js': {}, 'voice-verbs.js': {}, 'voice-words.js': {}}
day = {slug(t) for w in D['W'] for t in [w['w'], w['clue'][0]] + [s[0] for s in w['ex'] + list(w['t'].values())]}
for f in sorted(glob.glob('a/*.mp3')):
    k = os.path.basename(f)[:-4]
    n = 'voice-verbs.js' if k in verbs else 'voice-words.js' if k in words and k not in day else 'voice-day1.js'
    g[n][k] = base64.b64encode(open(f, 'rb').read()).decode()
for n, d in g.items():
    open(n, 'w').write('Object.assign(PACK,' + json.dumps(d) + ');\n'); print(n, len(d), os.path.getsize(n) // 1024, 'KB')
