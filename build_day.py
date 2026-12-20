"""day2..5.txt -> dayN.js + dayN.html. Dictionary entries pile up day after day: each word is explained on the day it first appears."""
import glob, json, os, re, sys, unicodedata
from build_lex import ipa, P, NAMES, L, G, B, errs, FIX
P.update({'zoé': ['zo.e', ''], 'max': ['maks', ''], 'sur': ['syʁ', ''], 'quelqu’un': ['kɛl.kœ̃', ''], 'gentil': ['ʒɑ̃.ti', '']})
P.update({'oie': ['wa', ''], 'oies': ['wa', ''], 'd’oie': ['dwa', '']})
FIX.append((r'\bsis (?=[pm])', 'si '))
FIX += [(r'(?<!\S)ɛ([lnmst])(?=[aeiouyɔɑœøɛ])', r'\1'), (r'(?<!\S)de(?=[aeiouyɔɑœøɛ])', 'd'), (r'kɛl\.kœ̃\.n‿', 'kɛl.kœ̃ '), (r'\bdis (?=[bdfɡklmnpʁstʃvʒ])', 'di ')]  # l’/n’ read as letter names; no link after quelqu’un
P.update({'aile': ['ɛl', ''], 'ailes': ['ɛl', ''], 'bec': ['bɛk', ''], 'pie': ['pi', ''], 'résolvait': ['ʁe.zɔl.vɛ', ''], 'résolvaient': ['ʁe.zɔl.vɛ', '']})
def er_sounds(v, inf, short=None):
    """forms of a regular -er verb that the pronunciation dictionary lacks; inf = sound of the whole verb, short = sound of je/tu/il"""
    r, s = v[:-2], inf[:-1]; i = s.rindex('.'); short = short or s[:i] + s[i + 1:]
    g = 'e' if r[-1] == 'g' else ''; c = r[:-1] + 'ç' if r[-1] == 'c' else r + g
    for e, x in dict(er='e', ez='e', é='e', ée='e', és='e', iez='je', ions='jɔ̃').items(): P.setdefault(r + e, [s + x, ''])
    for e, x in dict(ais='ɛ', ait='ɛ', aient='ɛ', ons='ɔ̃').items(): P.setdefault(c + e, [s + x, ''])
    for e in ('e', 'es', 'ent'): P.setdefault(r + e, [short, ''])
for v in '''pêcher pɛ.ʃe|attraper a.tʁa.pe|voler vɔ.le|toucher tu.ʃe|marquer maʁ.ke|coller kɔ.le|former fɔʁ.me|participer paʁ.ti.si.pe|fabriquer fa.bʁi.ke|creuser kʁø.ze
briller bʁi.je|déranger de.ʁɑ̃.ʒe|organiser ɔʁ.ɡa.ni.ze|signer si.ɲe|publier py.bli.je py.bli|voter vɔ.te|ronfler ʁɔ̃.fle|tricoter tʁi.kɔ.te'''.replace('\n', '|').split('|'): er_sounds(*v.split())
for a, b in {'nettoie': 'ne.twa', 'nettoies': 'ne.twa', 'nettoyais': 'ne.twa.jɛ', 'nettoyait': 'ne.twa.jɛ', 'nettoyaient': 'ne.twa.jɛ'}.items(): P.setdefault(a, [b, ''])
P.update({'crêpe': ['kʁɛp', ''], 'crêpes': ['kʁɛp', ''], 'soixante-dix': ['swa.sɑ̃t.dis', ''], 'quatre-vingt-dix': ['ka.tʁə.vɛ̃.dis', ''], 'quatre-vingts': ['ka.tʁə.vɛ̃', '']})
P.update({f'admir{e}': [f'ad.mi.{x}', ''] for e, x in {'ais': 'ʁɛ', 'ait': 'ʁɛ', 'aient': 'ʁɛ', 'ions': 'ʁjɔ̃', 'iez': 'ʁje'}.items()})
P.update({'peut-être': ['pø.tɛtʁ', ''], 'tremblent': ['tʁɑ̃bl', ''], 'tremble': ['tʁɑ̃bl', ''], 'mènera': ['mɛn.ʁa', ''], 'mèneras': ['mɛn.ʁa', '']})
FIX += [(r'(?<=ɑ̃)t (?=ɑ̃)', '.t‿'), ('ʒii', 'ʒi'), (r'a\.və\.niʁ', 'av.niʁ')]
NAMES |= {'zoé', 'max', 'georgette'}; P['georgette'] = ['ʒɔʁ.ʒɛt', '']
P['aurai'] = ['o.ʁe', '']
for a, b in dict(castor='kas.tɔʁ', castors='kas.tɔʁ', dragon='dʁa.ɡɔ̃', dragons='dʁa.ɡɔ̃', escalader='ɛs.ka.la.de').items(): P.setdefault(a, [b, ''])
for a, b in dict(auras='o.ʁa', aurez='o.ʁe', aurons='o.ʁɔ̃', auront='o.ʁɔ̃', seras='sə.ʁa', serez='sə.ʁe', serons='sə.ʁɔ̃', seront='sə.ʁɔ̃', iras='i.ʁa', ira='i.ʁa', irez='i.ʁe', irons='i.ʁɔ̃', iront='i.ʁɔ̃',
                 fera='fə.ʁa', feras='fə.ʁa', ferez='fə.ʁe', ferons='fə.ʁɔ̃').items(): P.setdefault(a, [b, ''])
O = ['pqp', 'pa', 'ps', 'imp', 'pc', 'pres', 'fa', 'fut', 'fp']
PR, AL = ['je', 'tu', 'il', 'nous', 'vous', 'ils'], ['vais', 'vas', 'va', 'allons', 'allez', 'vont']
def load(f): return json.loads(open(f, encoding='utf-8').read().removeprefix('const D=').rstrip().rstrip(';'))
def regular(v):
    """regular -er verb that the TCF tables lack"""
    r, pp = v[:-2], v[:-2] + 'é'
    j = lambda i, x: ('j’' if i == 0 and x[0] in 'aeiouyhéê' else PR[i] + ' ') + x
    end = dict(pres='e es e ons ez ent', imp='ais ais ait ions iez aient', ps='ai as a âmes âtes èrent', fut='erai eras era erons erez eront')
    t = {k: [j(i, r + e) for i, e in enumerate(x.split())] for k, x in end.items()}
    aux = dict(pc='ai as a avons avez ont', pqp='avais avais avait avions aviez avaient', pa='eus eus eut eûmes eûtes eurent', fa='aurai auras aura aurons aurez auront')
    t.update({k: [j(i, h) + ' ' + pp for i, h in enumerate(x.split())] for k, x in aux.items()})
    t['fp'] = [f'{p} {q} {v}' for p, q in zip(PR, AL)]
    return t
def conj(v):
    d = json.load(open(f'D:/0.study/tcf-french/site/forms/{unicodedata.normalize("NFD", v)[0]}.json', encoding='utf-8')).get(v)
    if not d: assert v.endswith('er'), v; return regular(v)
    return {k: [f'{p} {a} {v}' for p, a in zip(PR, AL)] if k == 'fp' else [x[0] for x in d['T'][k]] for k in O}
def verb_sounds(v):
    """simple future, imperfect and feminine/plural participles the pronunciation dictionary lacks, from the forms it has"""
    try: t = conj(v)
    except (AssertionError, KeyError): return
    snd = lambda f: (P.get(f) or [''])[0]; word = lambda f: re.split(r'[ ’]', f)[-1]; inf = snd(v)
    if not inf: return
    if v.endswith('er'):
        for x in ('é', 'ée', 'és', 'ées'): P.setdefault(v[:-2] + x, [inf, ''])
    fut, imp, pres = ([word(f) for f in t[k]] for k in ('fut', 'imp', 'pres'))
    E = ['e', 'a', 'a', 'ɔ̃', 'e', 'ɔ̃']
    base = next((snd(f)[:-len(e)] for f, e in zip(fut, E) if snd(f).endswith(e)), '')
    if not base and v.endswith('er'):
        s, sh = inf[:-1], snd(pres[0])
        base = sh + '.ʁ' if s[-1] in 'jɥ.' or not sh else s + 'ə.ʁ'
    if not base and inf[-1] == 'ʁ' and inf[-2] in 'iaɛ': base = inf[:-1] + '.ʁ'
    if base:
        for f, e in zip(fut, E): P.setdefault(f, [base + e, ''])
    I = ['ɛ', 'ɛ', 'ɛ', 'jɔ̃', 'je', 'ɛ']
    base = next((snd(f)[:-1] for f, e in zip(imp, I) if e == 'ɛ' and snd(f).endswith('ɛ')), '') or (snd(pres[3])[:-2] if snd(pres[3]).endswith('ɔ̃') else '') or (inf[:-1] if v.endswith('er') else '')
    if base:
        for f, e in zip(imp, I): P.setdefault(f, [base + (('i.' + e) if e[0] == 'j' and re.search('[pbtdkɡfv][ʁl]$', base) else e), ''])
    m = re.search(r'(\w+[éiu])\(e\)', t['pc'][0])
    if m and snd(m[1]):
        for x in ('e', 's', 'es'): P.setdefault(m[1] + x, [snd(m[1]), ''])
def say(t):
    r = ipa(t.replace('*', ''))
    if 'dix,' in t: r = re.sub(r'di (?=sɛ)', 'dis ', r)  # a pause: dix keeps its s
    return r.replace('tus ', 'tu ') if re.search(r'\btous (mes|tes|ses|les|nos)\b', t) else r  # before a noun the s is silent
LINES = [[0, 'ex', 0], [1, 'ex', 2], [0, 'ex', 1], [4, 'ex', 4], [3, 't', 'pc'], [2, 't', 'pres'], [0, 't', 'fp'], [3, 't', 'fp'], [1, 't', 'pc'], [4, 'ex', 3]]
# the four verb lines of a day: from Day 21 the imperfect joins, from 36 the simple future, 46 to 50 the pluperfect, 51 to 60 as from 36, from 61 all five
core = lambda n: ['pres', 'pc', 'imp', 'pqp', 'fut'] if n > 60 else ['pc', 'imp', 'pqp', 'fut'] if 45 < n < 51 else ['pres', 'pc', 'imp', 'fut'] if n > 35 else ['pres', 'pc', 'imp', 'fp'] if n > 20 else ['pres', 'pc', 'fp']
def swap(a, n):
    """practice lines ask only for tenses the day has"""
    m = {'fp': 'fut', **({'pres': 'pqp'} if 45 < n < 51 else {})} if n > 35 else {}
    return [x[:2] + [m.get(x[2], x[2])] for x in a]
SAY = [[0, 'ex', 2], [1, 'ex', 1], [2, 'ex', 0], [3, 'ex', 2], [4, 't', 'pres'], [0, 't', 'pc'], [3, 't', 'fp'], [4, 't', 'pc']]
d1 = load('data.js')
days = {1: d1}
LEX = [dict(e, d=1) for e in L]
GL = dict(G)

def words_as_entries(D, n):
    """a finished day's five words join the dictionary of the next days"""
    for w in D['W']:
        f = [w['w']] + ([w['w'] + 's'] if w['w'][-1] != 's' and w['a'] != 'des' else [])
        LEX.append(dict(h=w['w'], k=f'Day {n} word', en=w['en'], note=f"{w['trick'][0]}. {w['trick'][1]}", ipa=w['ipa'], f=f, x=[s[:3] for s in w['ex'][:2]], d=n, w=n))

LAST = max(int(re.search(r'\d+', f)[0]) for f in glob.glob('day*.txt'))
DAYS = [1] + [n for n in range(2, LAST + 1) if os.path.exists(f'day{n}.txt')]
for n in DAYS[1:]:
    for a, b in re.findall(r'(?m)^@word .*?\| [mfb] \| .*? \| (\S+) \||^(\S+) \| verb', open(f'day{n}.txt', encoding='utf-8').read()): verb_sounds(a or b)
    prev = DAYS[DAYS.index(n) - 1]
    if not days[prev].get('test'): words_as_entries(days[prev], prev)
    D = dict(day=n, W=[], C={}, TALK=[], MODEL=[], GAP=[], LIE=[], CLW=[], ART={}, TIPM={}, B=B, LINES=LINES, SAY=SAY)
    if n > 20:
        sw = lambda a, at: [x if i != at else [x[0], 't', 'imp'] for i, x in enumerate(a)]
        D.update(core=core(n), LINES=swap(sw(LINES, 8), n), SAY=swap(sw(SAY, 5), n))
    sec = None; w = None; gl = {}; talks = []
    for raw in open(f'day{n}.txt', encoding='utf-8'):
        s = raw.strip()
        if not s: continue
        if s[0] == '@':
            tag, _, rest = s[1:].partition(' ')
            if tag in ('title', 'intro', 'prompt', 'after', 'next'): D[tag] = rest
            elif tag == 'pins': D['PINS'] = [[int(z) for z in y.split(',')] for y in rest.split()]
            elif tag == 'end':
                a, b, c = rest.split(' = '); D['END'] = [a, say(a), b]; D['TIPM'][a] = c
            elif tag == 'word':
                h, art, g, en, v, ven, t1, t2, one = rest.split(' | ')
                w = dict(w=h, a=art, g=g, ipa=say(h), v=v, en=en, ven=ven, trick=[t1, t2], ex=[], t={}); D['W'].append(w); D['C'][v] = conj(v)
                sec = 'word'
                if one != '-': D['ART'][len(D['W']) - 1] = one  # '-': no a/an question (uncountable)
            elif tag == 'clue':
                a, r, x1, x2, tip, n1, n2 = rest.split(' = '); w['clue'] = [a, say(a), r, x1, x2]; D['TIPM'][a] = tip; D['CLW'].append([n1, n2])
            elif tag == 'tool': t, x = rest.split(' = '); D['TOOL'] = dict(t=t, x=x, ex=[]); sec = 'tool'
            else: sec = tag
            continue
        c = s.split(' = ')
        if sec == 'word':
            assert len(c) == 3, s
            row = [c[0], say(c[0]), c[1], 0]; D['TIPM'][c[0].replace('*', '')] = c[2]
            if len(w['ex']) < 5: w['ex'].append(row)
            else: w['t'][core(n)[len(w['t'])]] = row
        elif sec == 'tool': assert len(c) == 3, s; D['TOOL']['ex'].append([c[0], say(c[0]), c[1], 0]); D['TIPM'][c[0].replace('*', '')] = c[2]
        elif sec == 'talk':
            assert len(c) == 7, s
            D['TALK'].append([c[0], say(c[0]), c[1], c[3], say(c[3]), c[4], c[6]]); D['TIPM'][c[0]] = c[2]; D['TIPM'][c[3]] = c[5]
        elif sec == 'model': assert len(c) == 3, s; D['MODEL'].append(c)
        elif sec == 'gap': assert len(c) == 5, s; D['GAP'].append([c[0], c[1].split(' / '), c[2:]]); assert len(D['GAP'][-1][1]) == 3, s
        elif sec == 'lie': assert len(c) == 6, s; D['LIE'].append(c[:3] + [c[3:]])
        elif sec in ('lex', 'add'):
            p = s.split(' | ')
            fs = [(x.split(':') + [''])[:2] for x in (p[4] if sec == 'lex' else p[1]).replace('est_ce', 'est-ce').replace(', ', ',_').split()]
            fs = [(a.replace('_', ' '), b.replace('_', ' ')) for a, b in fs]
            if sec == 'lex':
                h, k, en, note = p[:4]
                old = next((i for i, e in enumerate(LEX) if e['h'] == h), None)
                if old is not None or any(w['w'] == h for w in D['W']):  # explained before: only new forms are added
                    if old is not None: LEX[old] = dict(LEX[old], f=LEX[old]['f'] + [a for a, _ in fs if a not in LEX[old]['f']])
                    for a, b in fs: GL.setdefault(a, b or en)
                    continue
                e = dict(h=h, k=k, en=en, note=note, ipa={'est-ce que': 'ɛs kə', 'cinq': 'sɛ̃k'}.get(h) or say(h), f=[a for a, _ in fs], d=n,
                         x=[[a, say(a), b] for a, b in (y.split(' = ') for y in p[5].split(' ; '))]); LEX.append(e)
                GL.setdefault(h, en.split(',')[0].split(' (')[0])
            else:
                i = next(i for i, e in enumerate(LEX) if e['h'] == p[0]); LEX[i] = dict(LEX[i], f=LEX[i]['f'] + [a for a, _ in fs if a not in LEX[i]['f']])
            for a, b in fs:
                if b: GL[a] = b
                elif a not in GL: GL[a] = GL.get(p[0], p[0])
    for w in D['W']:
        assert len(w['ex']) == 5 and len(w['t']) == len(core(n)) and w['clue'], w['w']
        GL[w['w']] = w['en'].split(',')[0]; GL[w['w'] + 's'] = GL[w['w']] if w['g'] == 'b' else GL[w['w']] + ('es' if GL[w['w']].endswith(('ch', 's')) else 's')
    if not D['W']:  # weekly test: everything from the four days
        D['test'] = 1; off = 0; D['days'] = [k for k in DAYS if n - 5 < k < n]; D['ART'] = {} if n > 5 else {0: 'a school', 1: 'a class', 3: 'homework, the whole pile', 4: 'a bus'}; keep = {}
        for k in D['days']:
            S = days[k]
            D['W'] += S['W']; D['C'].update(S['C']); D['TALK'].append(S['TALK'][[1, 2, 0, 0][(k - 1) % 5]]); D['MODEL'] += S['MODEL'][:1] if k > 1 and D['MODEL'] is not None else []
            D['GAP'] += S.get('GAP', []); D['LIE'] += S.get('LIE', [])
            for i, x in S.get('ART', {}).items(): D['ART'][off + int(i)] = x
            if k == 1: D['TIPM'].update(TIP1)
            else: D['TIPM'].update({a: b for a, b in S['TIPM'].items()})
            off += 5
        D['LINES'] = [[0, 'ex', 0], [5, 'ex', 0], [6, 't', 'pc'], [8, 't', 'fp'], [10, 't', 'pres'], [11, 'ex', 2], [13, 't', 'pc'], [15, 'ex', 0], [17, 't', 'pres'], [19, 'ex', 4]]
        D['SAY'] = [[2, 'ex', 4], [4, 't', 'pc'], [5, 'ex', 1], [7, 't', 'fp'], [11, 't', 'pres'], [14, 'ex', 1], [16, 'ex', 1], [18, 'ex', 1]]
        if n > 20: D['LINES'][6] = [13, 't', 'imp']; D['LINES'][4] = [10, 't', 'imp']; D['SAY'][4] = [11, 't', 'imp']
        D['LINES'], D['SAY'] = swap(D['LINES'], n), swap(D['SAY'], n)
        if n == 65: D['final'] = 1; D['XGAP'] = [g for k in DAYS if 1 < k < 61 and not days[k].get('test') for g in days[k]['GAP']]
        D['prompt'] = D.get('prompt') or 'Write about your week: your family, your home and your food. Use yesterday, today and tomorrow.'
    if n == 2:  # day 1 notes by sentence, for later reuse
        T1 = d1['TIP']; TIP1 = {}
        for i, x in enumerate(d1['W']):
            for j, r in enumerate(x['ex'] + [x['t'][k] for k in O] + [x['clue']]): TIP1[r[0].replace('*', '')] = T1[i * 15 + j]
        for i, q in enumerate(d1['TALK']): TIP1[q[0]] = T1[75 + 2 * i]; TIP1[q[3]] = T1[76 + 2 * i]
    D['REV'] = [[w['w'], w['ipa'], w['en'], w['trick'], k] for k in DAYS if k < n and not days[k].get('test') for w in days[k]['W']]
    D['LEX'] = list(LEX); D['G'] = dict(GL)
    if os.path.exists(f'day{n}.svg'): D['scene'] = open(f'day{n}.svg', encoding='utf-8').read().strip()
    if D.get('PINS'): D['PIN'] = [[*p, w['w']] for p, w in zip(D['PINS'], D['W'])]
    D['more'] = n < LAST
    days[n] = D
    seen = set()
    for i, e in enumerate(LEX):
        keep_f = [f for f in e['f'] if f not in seen]; seen |= set(e['f'])
        if len(keep_f) < len(e['f']): print(f'day {n}: shared form', e['h'], sorted(set(e['f']) - set(keep_f))); LEX[i] = dict(e, f=keep_f)
    D['LEX'] = list(LEX)
    # every word of every sentence must be explained somewhere
    forms = {f.lower() for e in LEX for f in e['f']} | {x for w in D['W'] for x in (w['w'], w['w'] + 's')}
    dup = [f for e in LEX for f in e['f']]; dup = {f for f in dup if dup.count(f) > 1}
    phr = sorted((f for f in forms if ' ' in f or '-' in f or '’' in f[:-1]), key=len, reverse=True)
    rx = re.compile('|'.join(re.escape(p) + r'(?!\w)' for p in phr) + r'|[^\W\d_]+’|[^\W\d_]+', re.I)
    tok = lambda t: {x.lower() for x in rx.findall(t.replace('*', ''))}
    sents = list(D['TIPM']) + [m[1] for m in D['MODEL']] + [x[0] for e in LEX for x in e['x']] + [g[0].replace('___', o) for g in D['GAP'] for o in g[1][:1]] + [x for l in D['LIE'] for x in l[1:3]]
    notes = [q for t in D['TIPM'].values() for q in re.findall(r'\*(.+?)\*', t)]
    print(f'day {n}:', len(LEX), 'entries | unexplained', sorted({t for s in sents for t in tok(s)} - forms - NAMES), '| double', dup,
          '| no gloss', sorted(f for f in forms if f not in GL and f not in {w["w"] + "s" for w in D["W"]}), '| only in notes', sorted({t for s in notes for t in tok(s)} - forms - NAMES))
    open(f'day{n}.js', 'w', encoding='utf-8', newline='\n').write('const D=' + json.dumps(D, ensure_ascii=False).replace('}, {', '},\n{') + ';\n')
    h = open('day1.html', encoding='utf-8').read().replace('>Day 1<', f'>Day {n}<').replace('src="data.js"', f'src="day{n}.js"')
    open(f'day{n}.html', 'w', encoding='utf-8', newline='\n').write(h)
for e in errs: print(*e)
