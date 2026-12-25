"""lexicon.txt -> lexicon.json. Word and sentence IPA come from the TCF pronunciation dictionary and its liaison code."""
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode = True
sys.path.insert(0, 'D:/0.study/tcf-french/build')
from build import sent_ipa
P = json.load(open('D:/0.study/tcf-french/site/pron.json', encoding='utf-8'))
# not in the dictionary, or the dictionary gives the stand-alone sound
P.update({'gaston': ['ɡas.tɔ̃', ''], 'sam': ['sam', ''], 'léa': ['le.a', ''], 'montréal': ['mɔ̃.ʁe.al', ''], 't': ['t', ''], "t’appelles": ['ta.pɛl', '']})
P['plus'] = ['ply', '']
NAMES = {'léa', 'gaston', 'sam', 'rivière', 'montréal', 'snow'}
L = []; forms = {}; errs = []
ONE = {'de': 'də', 'que': 'kə', 'ne … pas': 'nə … pa', '-t-': 't', 'dix': 'dis', 'six': 'sis', 'tout': 'tu', 'il y a': 'i.lja', 'qu’est-ce que': 'kɛs kə', 'huit': 'ɥit', 'aller': 'a.le'}
FIX = [('klɑs', 'klas'), (r'ʒu\.e\b', 'ʒwe'), (r'ʒu\.ɔ̃', 'ʒwɔ̃'), (r'ɥit (?=[œɑe])', 'ɥi.t‿'), (r'sɛt (?=œ)', 'sɛ.t‿'), (r'kɛl œʁ', 'kɛ.l‿œʁ'), (r'kɛ sə kə', 'kɛs kə'), (r'bɔ̃ a\.mi', 'bɔ.n‿a.mi'),
       (r' t (?=[iɛ]l)', '.t‿'), (r'\bʒi(?=[aɑɛeoɔ])', 'ʒ'), (r'\bɛlwa\b', 'lwa'), ('ne.ʒe', 'nɛ.ʒe'), ('s‿a.pə', 'sa.pə'), (r'\btus le', 'tu le'), (r'\bil i a\b', 'i.lja'), (r'\bkil i a\b', 'ki.lja'), (r'kɛ sə ki', 'kɛs ki'), (r'ʁɑ̃ jø\b', 'ʁɑ̃.z‿jø'), (r'\bdis ʒuʁ', 'di ʒuʁ'), (r'\bdi[sz]\.?z?‿', 'di.z‿'), (r'\bsi[sz]\.?z?‿', 'si.z‿'), (r'\bsis matʃ', 'si matʃ'), (r'aʃ\.tə\.ʁ', 'a.ʃɛt.ʁ'), (r'(?<![.‿])\bdɑ̃ (?=yn\b|œ̃)', 'dɑ̃.z‿'), (r'\bsɛ̃k œʁ', 'sɛ̃.k‿œʁ')]
def ipa(t):
    t2 = re.sub(r'[-]', ' ', t)
    x, miss = sent_ipa(t2, P)
    if miss: errs.append(('no ipa', t, miss)); return ''
    for a, b in FIX: x = re.sub(a, b, x)
    return x.replace('g', 'ɡ')
for ln in open('lexicon.txt', encoding='utf-8'):
    if not ln.strip() or ln[0] == '#': continue
    h, k, en, note, fs, ex = [x.strip() for x in ln.split(' | ')]
    e = dict(h=h, k=k, en=en, note=note, ipa=ONE.get(h) or ipa(h), f=[f.replace('est_ce', 'est-ce').replace('_', ' ') for f in fs.split()], x=[])
    for p in ex.split(' ; '):
        fr, e2 = p.split(' = '); e['x'].append([fr, ipa(fr), e2])
    for f in e['f']:
        if f in forms: errs.append(('form twice', f, forms[f], h))
        forms[f] = h
    L.append(e)
D = json.loads(open('data.js', encoding='utf-8').read().removeprefix('const D=').rstrip().rstrip(';'))
for w in D['W']: forms.update({w['w']: w['w'], w['w'] + 's': w['w']})
S = [s[0] for w in D['W'] for s in w['ex'] + list(w['t'].values()) + [w['clue']]] + [t for q in D['TALK'] for t in (q[0], q[3])] + [m[1] for m in D['MODEL']] + [D['END'][0]]
phr = sorted((f for f in forms if ' ' in f or '’' in f[:-1]), key=len, reverse=True)
rx = re.compile('|'.join(map(re.escape, phr)) + r'|[^\W\d_]+’|[^\W\d_]+', re.I)
tok = lambda s: [t.lower() for t in rx.findall(s.replace('*', ''))]
miss = sorted({t for s in S for t in tok(s)} - set(forms) - NAMES)
print(len(L), 'entries; uncovered in lessons:', miss)
print('example words without an entry:', sorted({t for e in L for x in e['x'] for t in tok(x[0])} - set(forms) - NAMES))
for e in errs: print(*e)
G = {}
for l in open('forms.txt', encoding='utf-8'):
    if l.strip() and l[0] != '#': k, v = l.strip().split(' = '); G[k] = v
for f, h in forms.items():
    if f not in G:
        e = next((e for e in L if e['h'] == h), None)
        if e and f == h.lower(): G[f] = e['en'].split(',')[0].split(';')[0].split(' (')[0]
        else: print('no gloss', f)
print('gloss for unknown form', set(G) - set(forms))
B = []
for l in open('basics.txt', encoding='utf-8'):
    if l.strip() and l[0] != '#':
        t, a, n, x = [c.strip() for c in l.split(' | ')]
        B.append(dict(t=t, a=a.split(','), note=n, x=[[f, ipa(f), e] for f, e in (y.split(' = ') for y in x.split(' ; '))]))
print('basics words without an entry', {t for b in B for x in b['x'] for t in tok(x[0])} - set(forms) - NAMES)
json.dump(dict(G=G, B=B), open('basics.json', 'w', encoding='utf-8'), ensure_ascii=False)
N = [l.strip() for l in open('tutor.txt', encoding='utf-8') if l.strip()]
assert len(N) == 85, len(N)
print('tutor words without an entry:', sorted({t for n in N for q in re.findall(r'\*(.+?)\*', n) for t in tok(q)} - set(forms) - NAMES))
json.dump(N, open('tutor.json', 'w', encoding='utf-8'), ensure_ascii=False)
json.dump(L, open('lexicon.json', 'w', encoding='utf-8'), ensure_ascii=False)
