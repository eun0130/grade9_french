"""Comic days (docs/comic-design.md). build_day.py calls run(): checks comicN.js + hooksN.js, writes comicN.d.js (IPA, ear words, words of the days before),
puts mock/comic/*.js into app.js. gen_audio.py calls jobs(). Importing this file does nothing."""
import glob, hashlib, itertools, json, os, re, subprocess, unicodedata
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = ['kit', 'voice', 'recap', 'views', 'book', 'home', 'write']
SY, AN, TH = ('fr-CA-%sNeural' % x for x in ('Sylvie', 'Antoine', 'Thierry'))
VOICE = {'lea': (SY, '+25Hz', '-5%'), 'zoe': (SY, '+70Hz', '-2%'), 'mum': (SY, '-15Hz', '-6%'), 'prof': (SY, '-30Hz', '-8%'), 'cap': (SY, '+0Hz', '-8%'),
         'dad': (AN, '+0Hz', '-6%'), 'driver': (AN, '-12Hz', '-5%'), 'roy': (TH, '-18Hz', '-8%'), 'gaston': (TH, '+50Hz', '+4%'),
         'sam': (AN, '+40Hz', '-3%'), 'myst': (TH, '+8Hz', '-14%'), 'seller': (AN, '-6Hz', '+3%'), 'captain': (TH, '-32Hz', '-8%'),
         'gran': (SY, '-24Hz', '-12%'), 'judge': (AN, '+12Hz', '+2%'), 'boss': (TH, '-10Hz', '-4%'),
         'trav': (SY, '+0Hz', '+0%'), 'clerk': (AN, '+0Hz', '-2%'), 'librarian': (SY, '-8Hz', '-6%'), 'server': (AN, '+18Hz', '+4%'), 'king': (TH, '-26Hz', '-12%'), 'queen': (SY, '+6Hz', '-8%'), 'royg': (TH, '-18Hz', '-8%'),
         'malik': (AN, '+26Hz', '-4%'), 'noah': (AN, '+70Hz', '-2%'), 'tremblay': (SY, '-18Hz', '-4%'), 'gagnon': (TH, '-24Hz', '-6%'), 'nurse': (SY, '+12Hz', '-6%'), 'dir': (SY, '-10Hz', '-4%'), 'voix': (SY, '-10Hz', '-4%'),
         'vet': (SY, '+18Hz', '-2%'), 'artist': (SY, '-20Hz', '-10%'), 'mamie': (SY, '-28Hz', '-10%'), 'cousin': (AN, '+8Hz', '+0%'),
         # Grade 11
         'guich': (AN, '+0Hz', '-2%'), 'recep': (SY, '+18Hz', '+0%'), 'cheese': (SY, '+10Hz', '-4%'), 'baker': (TH, '+4Hz', '-2%'), 'chef': (SY, '-22Hz', '+0%'), 'coach': (AN, '-8Hz', '+4%'), 'capit': (SY, '+30Hz', '-2%'), 'goalie': (AN, '+32Hz', '-2%'), 'doc': (SY, '-12Hz', '-10%'), 'infirm': (AN, '+6Hz', '-6%'), 'garag': (SY, '-4Hz', '+2%'), 'conte': (TH, '-30Hz', '-14%'), 'direc': (AN, '-4Hz', '+2%'), 'coif': (SY, '+20Hz', '+2%'), 'fact': (SY, '+8Hz', '+0%'), 'avoc': (SY, '-6Hz', '+4%'), 'ingen': (SY, '+2Hz', '-6%'), 'pomp': (SY, '-16Hz', '-2%'), 'elec': (SY, '+14Hz', '-4%'), 'salma': (SY, '+4Hz', '-2%'), 'yacine': (AN, '+16Hz', '-4%'), 'ines': (SY, '+16Hz', '-2%'), 'awa': (SY, '+36Hz', '-6%')}   # myst = the mystery person of week 2: Roy's own voice, a little disguised
FXN = ('gaston', 'toc', 'max', 'ding', 'crunch')
# sounds of comic words the pronunciation dictionary does not have
SOUND = {'capsule': 'kap.syl', 'temporelle': 'tɑ̃.pɔ.ʁɛl', 'perle': 'pɛʁl', 'perles': 'pɛʁl', 'métisse': 'me.tis', 'créerai': 'kʁe.ʁe', 'traverserai': 'tʁa.vɛʁ.sə.ʁe', 'endors': 'ɑ̃.dɔʁ', 'brise': 'bʁiz', 'brises': 'bʁiz', 'laitue': 'lɛ.ty', 'béquille': 'be.kij', 'béquilles': 'be.kij', 'plâtre': 'plɑtʁ', 'oison': 'wa.zɔ̃', 'aile': 'ɛl', 'ailes': 'ɛl', 'rasoir': 'ʁa.zwaʁ', 'raser': 'ʁa.ze', 'paillette': 'pa.jɛt', 'paillettes': 'pa.jɛt', 'abracadabra': 'a.bʁa.ka.da.bʁa', 'miette': 'mjɛt', 'miettes': 'mjɛt', 'navet': 'na.vɛ', 'fricot': 'fʁi.ko', 'acadien': 'a.ka.djɛ̃', 'hi': 'i', 'honk': 'ɔ̃k', 'chandails': 'ʃɑ̃.daj', 'rubans': 'ʁy.bɑ̃', 'fourmis': 'fuʁ.mi', 'allumais': 'a.ly.mɛ', 'cauchemar': 'koʃ.maʁ', 'bec': 'bɛk', 'billes': 'bij', 'bille': 'bij', 'brillé': 'bʁi.je', 'grondé': 'ɡʁɔ̃.de', 'gronde': 'ɡʁɔ̃d', 'toutou': 'tu.tu', 'glissoire': 'ɡli.swaʁ', 'ronfle': 'ʁɔ̃fl', 'chantera': 'ʃɑ̃t.ʁa', 'utilisera': 'y.ti.liz.ʁa', 'bidule': 'bi.dyl', 'espion': 'ɛs.pjɔ̃', 'porterai': 'pɔʁ.tə.ʁe', 'tricote': 'tʁi.kɔt', 'grimperai': 'ɡʁɛ̃.pʁe', 'installerai': 'ɛ̃s.tal.ʁe', 'inventerai': 'ɛ̃.vɑ̃.tʁe', 'crêpe': 'kʁɛp', 'georgette': 'ʒɔʁ.ʒɛt', 'lapins': 'la.pɛ̃', 'découvrirai': 'de.ku.vʁi.ʁe', 'découvriras': 'de.ku.vʁi.ʁa', 'dérangé': 'de.ʁɑ̃.ʒe', 'patte': 'pat', 'oie': 'wa', 'entres': 'ɑ̃tʁ', 'd’oie': 'dwa', 'l’oie': 'lwa', 'lunch': 'lœntʃ', 'miam': 'mjam', 'toc': 'tɔk', 'crac': 'kʁak', 'zoé': 'zo.e', 'max': 'maks', 'roy': 'ʁɔj', 'dort': 'dɔʁ', 'l’autobus': 'lo.to.bys', 'oups': 'ups', 'hop': 'ɔp', 'oies': 'wa', 'baleine': 'ba.lɛn', 'crocodile': 'kʁɔ.kɔ.dil', 'chut': 'ʃyt',
         'eus': 'y', 'eut': 'y', 'eûmes': 'ym', 'eûtes': 'yt', 'eurent': 'yʁ', 'j’eus': 'ʒy'}
rd = lambda f: open(os.path.join(HERE, f), encoding='utf-8').read()
def wr(f, s):
    with open(os.path.join(HERE, f), 'w', encoding='utf-8', newline='\n') as o: o.write(s)
def slug(t):
    t = unicodedata.normalize('NFD', t.lower().replace('œ', 'oe'))
    return re.sub(r'^(aux|con|nul|prn|com\d|lpt\d)$', r'\1-w', re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in t if not unicodedata.combining(c))).strip('-')[:90])  # device names on Windows: git cannot open a/aux.mp3 (same rule in app.js slug)
plain = lambda t: re.sub(r'\(.*?\)', '', t.replace('*', ''))
dot = lambda t: t if t[-1] in '.!?' else t + '.'
READY = 195   # comics after this day are drafts: not built, not tested, not published
def comic_days(): return sorted(n for f in glob.glob(os.path.join(HERE, 'comic*.js')) if (m := re.search(r'comic(\d+)\.js$', f)) and (n := int(m[1])) <= READY)
def hook_days(): return sorted(n for f in glob.glob(os.path.join(HERE, 'hooks*.js')) if (n := int(re.search(r'hooks(\d+)\.js$', f)[1])) <= READY)

NODE = r'''
const fs=require("fs"),vm=require("vm"),[H,...F]=process.argv.slice(1),out={};
const c={console};c.window=c;vm.createContext(c);vm.runInContext("var goose=(x,y,s=1)=>`<g/>`;{"+fs.readFileSync(H+"/comic/kit.js","utf8")+"\nglobalThis.KIT=KIT;globalThis.VOX=Object.keys(NMS)}",c);
const f=(x)=>{if(typeof x==="function"){try{return "SVG"+x()}catch(e){return "ERR "+e.message}}if(Array.isArray(x))return x.map(f);if(x&&typeof x==="object")return Object.fromEntries(Object.entries(x).map(([k,v])=>[k,f(v)]));return x};
for(const n of F)try{const hk=H+`/hooks${n}.js`,cm=H+`/comic${n}.js`,o=out[n]={};
 if(fs.existsSync(cm)){vm.runInContext(`{${fs.readFileSync(cm,"utf8")}\nglobalThis.T1=CX(KIT)}`,c);o.X=f(c.T1)}
 if(fs.existsSync(hk)){vm.runInContext(fs.readFileSync(hk,"utf8")+`\n;globalThis.T1=window.HK[${n}](KIT)`,c);o.H=f(c.T1)}
}catch(e){out[n]={err:String(e.stack||e).slice(0,400)}}
process.stdout.write(JSON.stringify(out));'''
def load(days):
    """content of comicN.js and hooksN.js with every drawing already drawn (text starting with SVG)"""
    r = subprocess.run(['node', '-e', NODE, HERE, *map(str, days)], capture_output=True, encoding='utf-8', timeout=120)
    if r.returncode: raise RuntimeError('node: ' + r.stderr[-800:])
    return json.loads(r.stdout)
def combos(p): return [dot(' '.join(c)) for c in itertools.product(*[[o[0] for o in x['o']] for x in p])]
def texts(X, D):
    """every French text of one comic: [(kind, voice or '', French, English)]"""
    o = []
    for p in X['EP'] + [X['LAST']]:
        for b in p.get('b', []): o.append(('comic', b[0], b[4], b[5]))
    for d in X['DUB']:
        o.append(('dub', d['who'], d['fr'], d['en']))
        if d.get('before') and d['before'][0] != 'fx': o.append(('dub', d['before'][0], d['before'][1], '-'))
    for s in X['SUS']['opts']: o.append(('suspect', '', s['fr'], s['en']))
    for t in X['TF']: o.append(('true', '', t['fr'], t['en']))
    for p in X['BK']['pages']:
        for l in p['L']: o.append(('book', '', l['fr'], l['en']))
    for w in X.get('WD', []):
        for g in w['gag']: o.append(('gag', '', g[1], g[2]))
    for k in ('write', 'talk') if X.get('BX') else ():
        for s in X['BX'][k]:
            for c in itertools.product(*[x['o'] for x in s['p']]): o.append((k, '', dot(' '.join(x[0] for x in c)), dot(' '.join(x[1] for x in c))))
    return o
def tiles(X): return [] if not X.get('BX') else [o[0] for k in ('write', 'talk') for s in X['BX'][k] for p in s['p'] if len(p['o']) > 1 for o in p['o']]
def svgs(o, path=''):
    if isinstance(o, str):
        if o.startswith(('SVG', 'ERR ')) or '<svg' in o: yield path, o
    elif isinstance(o, dict):
        for k, v in o.items(): yield from svgs(v, f'{path}.{k}')
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from svgs(v, f'{path}[{i}]')

ELIDE = re.compile(r"(?<![\w’'-])(?:que|de|le|la|je|ne|se|me|te|jusque|lorsque|puisque) (?!onz|oui|huit|yog|hockey|hanche|hibou|haut|hon|un ou |hockeyeur|hors|hamburger|homard|hasard|héros|halte|hum|hublot|hall|haricot|hérisson|handicap|hache|hurl)[aeiouyhàâéèêëîïôöûüœ]", re.I)
def check(n, C, D):
    """problems of one comic day, as short texts"""
    if C.get('err'): return [C['err']]
    X, H = C.get('X'), C.get('H'); bad = []; add = bad.append; diag = D.get('kind') == 'diag'; test = diag or D.get('kind') == 'test' or bool(D.get('test'))   # diag: a first test with no words, no interview, no writing
    if not H: return [f'hooks{n}.js is missing']
    miss = [k for k in ('cover', 'coverAlt', 'EP', 'LAST', 'SUS', 'NEXT', 'TF', 'BK', 'DUB', 'BX', 'FUN') if k not in X and not (diag and k in ('BX', 'FUN'))] + ([] if test or 'WD' in X else ['WD'])
    if miss: return ['missing: ' + ', '.join(miss)]
    for pth, s in [*svgs(X, 'comic'), *svgs(H, 'hooks')]:
        if s.startswith('ERR '): add(f'{pth}: {s}'); continue
        s = s.removeprefix('SVG')
        if re.search(r'<(script|image|foreignObject|a|use|style)\b|\son\w+=|href|https?:|url\((?!#)|undefined|NaN', s): add(f'{pth}: a tag, address or value that is not allowed: ' + re.search(r'<(script|image|foreignObject|a|use|style)\b|\son\w+=|href|https?:|url\((?!#)|undefined|NaN', s)[0])
        try: ET.fromstring(f'<svg>{s}</svg>')
        except ET.ParseError as e: add(f'{pth}: broken drawing, {e}')
    for k, o in (('SUS', ('title', 'right', 'wrong')), ('NEXT', ('text',)), ('BK', ('title', 'en'))):
        for x in o:
            if not str(X[k].get(x) or '').strip(): add(f'{k}: no {x}')
    for x in [X['coverAlt'], *(p.get('al') or '' for p in X['EP'] + [X['LAST']]), *(p.get(k) or '' for p in X['BK']['pages'] for k in ('al', 'al2', 'q')), *(t.get('why') or '' for t in X['TF']), *(y for t in texts(X, D) for y in t[2:]), *(str(X[k].get(x)) for k, o in (('SUS', ('title', 'right', 'wrong')), ('NEXT', ('text',)), ('BK', ('title', 'en'))) for x in o)]:
        if re.search('["<>&]', x): add(f'a sign that breaks the page (" < > &) in: {x}')
    for t in texts(X, D):   # jobs() makes no sound for a line in capitals only
        if t[1] != 'max' and re.search(r'[^\W\d_]', plain(t[2])) and not re.search(r'[a-zà-ÿœ]', plain(t[2])): add(f'write it in small letters, capitals get no sound: {t[2]}')
    for t in texts(X, D):   # two words that must melt together: que + une = qu’une, le + ami = l’ami
        if m := ELIDE.search(plain(t[2])): add(f'"{m[0]}" must become one word with an apostrophe in: {t[2]}')
    pan = [p for p in X['EP'] if not p.get('sus')]; ids = [i for p in pan + [X['LAST']] for i in re.findall(r'<pattern id="([^"]+)"', p.get('art', ''))]
    for i in {i for i in ids if ids.count(i) > 1 or i in ('dl', 'dc')}: add(f'dots id "{i}" is used twice in the comic')
    if not 6 <= len(X['EP']) <= 10: add(f'{len(X["EP"])} panels, need 6 to 10')
    if sum(1 for p in X['EP'] if p.get('sus')) != 1: add('exactly one panel must be {sus:1}')
    for i, p in enumerate(X['EP'] + [X['LAST']]):
        if p.get('sus'): continue
        if not p.get('al') or 'art' not in p or not p.get('b'): add(f'panel {i}: needs al, art and b'); continue
        for b in p['b']:
            if b[0] not in (*VOICE, 'max'): add(f'panel {i}: unknown speaker {b[0]}')
            if len(b) < 6 or not str(b[5]).strip(): add(f'panel {i}: no English')
            if len(plain(b[4])) > 45: add(f'panel {i}: bubble longer than 45 letters: {b[4]}')
            if b[1] + b[3] > 100: add(f'panel {i}: bubble wider than the panel')
            if len(b) > 6 and not 4 <= b[6] <= 88: add(f'panel {i}: the tail of a bubble must stay between 4 and 88: {b[4]}')
    half = 0
    for i, p in enumerate(X['EP'] + [{'x': 1}]):
        if p.get('half'): half += 1
        else:
            if half % 2: add(f'panel {i - 1}: half panels come in pairs')
            half = 0
    if len(X['DUB']) != 3: add('DUB needs 3 scenes')
    for d in X['DUB']:
        p = X['EP'][d['p']] if d['p'] < len(X['EP']) else {}
        if not any(b[0] == d['who'] and plain(b[4]) == plain(d['fr']) for b in p.get('b', [])): add(f'DUB: "{d["fr"]}" is not said by {d["who"]} in panel {d["p"]}')
        if d.get('before') and d['before'][0] == 'fx' and d['before'][1] not in FXN: add('DUB: unknown sound ' + d['before'][1])
        if d['who'] not in VOICE: add('DUB: no voice ' + d['who'])
    if len(X['TF']) != 3 or len({bool(t['ok']) for t in X['TF']}) != 2: add('TF needs 3 lines, some true and some false')
    for t in X['TF']:
        if not 0 <= t['p'] < len(X['EP']) or X['EP'][t['p']].get('sus'): add('TF: p must be a panel with a picture')
        if not t.get('why'): add('TF: no why')
    S = X['SUS']
    if not 3 <= len(S['opts']) <= 4 or not 0 <= S['ok'] < len(S['opts']): add('SUS needs 3 or 4 suspects and a right one')
    P = X['BK']['pages']; O = X['BK']['order']
    if not 7 <= len(P) <= 10: add(f'book: {len(P)} pages, need 7 to 10')
    if len(O) != 4 or sorted(set(O)) != O or O[-1] >= len(P): add('book: order needs 4 different pages, in story order')
    for i, p in enumerate(P):
        if p.get('fx') and p['fx'] not in FXN: add(f'book page {i}: unknown sound {p["fx"]}')
        if p.get('o') and (len(p['L']) < 2 or not p.get('q') or not 0 <= p.get('a', -1) < len(p['o'])): add(f'book page {i}: a page with choices needs 2 lines, q and a')
        if not p.get('al') or 'art' not in p: add(f'book page {i}: needs al and art')
        for l in p['L']:
            if len(l['fr']) > 60: add(f'book page {i}: line longer than 60 letters')
    words = [w['w'] for w in D['W']]; has = lambda w, t: re.search(r'(?<!\w)' + re.escape(w) + r'(?!\w)', t, re.I)
    star = ' '.join(re.findall(r'\*(.+?)\*', ' '.join(b[4] for p in X['EP'] + [X['LAST']] for b in p.get('b', [])))) + ' ' + ' '.join(s['fr'] for s in S['opts']); book = ' '.join(l['fr'] for p in P for l in p['L'])
    if test:
        k = sum(1 for w in words if has(w, plain(star + ' ' + book + ' ' + ' '.join(b[4] for p in X['EP'] for b in p.get('b', [])))))
        if k < 10 and not diag: add(f'only {k} words of the week in the comic and the book, need 10')
        if H['words']: add('a test day has no words of its own')
    else:
        for w in words:
            if not has(w, star): add(f'{w} is not *marked* in the comic')
            if not has(w, book): add(f'{w} is not in the book')
            h = H['words'].get(w); d = next(x for x in D['W'] if x['w'] == w)
            for k in ('a', 'g', 'ipa', 'en'):
                if h and h.get(k) != d.get(k): add(f'{w}: {k} is "{h.get(k)}" in the hooks file, "{d.get(k)}" in the lesson')
            if not h or any(not h.get(k) for k in ('a', 'g', 'ipa', 'say', 'en', 'key', 'hook', 'art', 'pic')): add(f'{w}: memory picture is not complete')
        if len(X['WD']) != len(words): add('WD needs one entry for each word')
        for w, x in zip(words, X['WD']):
            if len(x['gag']) != 4 or not x.get('mean') or not x.get('title'): add(f'{w}: needs mean, title and 4 gag panels')
            elif not has(w, ' '.join(g[1] for g in x['gag'])): add(f'{w} is not in its own gag')
    if 'stick' not in H: add('no sticker')
    B = X.get('BX') or dict(letters=[], write=[], talk=[]); pool = words; m = min(4, len(words))
    if len(B['letters']) != m: add(f'letters needs {m} words')
    for l in B['letters']:
        if l['w'] not in pool: add(f'letters: {l["w"]} is not a word of today')
        elif set(l['g']) == {'_'}:
            if len(l['o']) != 3 or ''.join(l['o']) != l['w']: add(f'letters: the 3 parts must make {l["w"]}, in order')
        elif sum(re.sub('_+', o, l['g'], count=1) == l['w'] for o in l['o']) != 1: add(f'letters: exactly one choice must make {l["w"]}')
    if len(B['write']) != 5 and not diag: add('write needs 5 sentences')
    if sorted(t['k'] for t in B['talk']) != list(range(len(D['TALK']))): add(f'talk must use each of the {len(D["TALK"])} interview questions once')
    for k, s in [*(('write', s) for s in B['write']), *(('talk', s) for s in B['talk'])]:
        m = len(combos(s['p'])); nm = s.get('t') or f'talk {s["k"]}'
        if not 2 <= m <= 40: add(f'{nm}: {m} sentences can be built, need 2 to 40')
        for x in (s['x'] if s['x'] and isinstance(s['x'][0], list) else [s['x']]):
            if len(x) != len(s['p']) or any(not 0 <= j < len(p['o']) for j, p in zip(x, s['p'])): add(f'{nm}: example {x} does not fit the blocks')
        for p in s['p']:
            if p['r'] not in ('who', 'does', 'what', 'when'): add(f'{nm}: unknown colour {p["r"]}')
        if k == 'talk':
            if not 0 <= s['a'] < len(s['m']) or len(s['m']) != 3: add(f'{nm}: needs 3 meanings and a right one')
            if s['k'] < len(D['TALK']) and ' '.join(c[0] for c in s['c']) != plain(D['TALK'][s['k']][0]): add(f'{nm}: the parts do not make the question "{D["TALK"][s["k"]][0]}"')
    seen = {}
    for kd, who, fr, en in texts(X, D):
        if not str(en).strip(): add(f'{kd}: no English for "{fr}"')
        if "'" in fr: add(f'{kd}: straight apostrophe in "{fr}"')
        if re.search(r'\w[?!:;]', fr): add(f'{kd}: a space is missing before ? or ! in "{fr}"')
        k = slug((who + ' ' if who else '') + plain(fr)); o = seen.setdefault(k, plain(fr))
        if o.lower() != plain(fr).lower() and re.sub(r'\W', '', o.lower()) != re.sub(r'\W', '', plain(fr).lower()): add(f'two texts share one sound file: "{o}" and "{fr}"')
    return bad

VOC = None
def ear(w):
    """one shown word -> (its key, the words the recogniser knows it by, what voice.js would guess by itself)"""
    global VOC
    if VOC is None: VOC = {l.rsplit(' ', 1)[0] for l in open(os.path.join(HERE, 'ear', 'words.txt'), encoding='utf-8')}
    k = re.sub(r"[^\w'-]|_", '', w.lower().replace('’', "'")).strip('-')
    q = [k] if k in VOC else [x if x in VOC else x.rstrip("'") for x in re.findall(r"[^'-]+'?", k)]
    return k, q if all(x in VOC for x in q) else [], [x for x in [re.sub(r"^(?:l|d|m|t|s|n|qu)'(?!est$|il|elle|on$|accord)", '', k)] if x]
def walk(o):
    if isinstance(o, str): yield o
    elif isinstance(o, (list, dict)):
        for y in (o.values() if isinstance(o, dict) else o): yield from walk(y)

def engine():
    """mock/comic/*.js -> between the marks in app.js"""
    s = rd('app.js'); a, b = '/*comic>*/', '/*<comic*/'
    if a not in s: raise RuntimeError('app.js has no comic marks')
    body = ''.join(rd(f'comic/{p}.js').strip('\n') + '\n' for p in PARTS)
    i, j = s.index(a), s.index(b); n = s[:i] + a + '\nif(typeof CX==="function"){\n' + body + '}\n' + s[j:]
    if n != s: wr('app.js', n)

def run(days, ipa, P, lex=()):
    """check and write everything; returns (days with a comic, problems). days: {n: D}"""
    for w, s in SOUND.items(): P.setdefault(w, [s, ''])
    engine(); N = [n for n in comic_days() if n in days]; errs = []; done = []
    if not N: return [], []
    HD = hook_days(); C = load(sorted({*N, *HD})); fh = lambda f: hashlib.sha256(open(os.path.join(HERE, f), 'rb').read()).hexdigest()[:8]
    lx = {}
    for e in lex: lx.setdefault(e.get('d', 1), []).extend([e['h'], *(x[0] for x in e['x'])])
    sounds = lambda ok: {slug(t) for d, v in lx.items() if ok(d) for t in v} | {s for d in days if ok(d) for s in names(days[d], d, days)}
    K0 = A1() | sounds(lambda d: d <= 130); K1 = K0 | sounds(lambda d: d > 130) if max(days) > 130 else K0   # every sound that exists or will be made
    for n in N:
        D = days[n]; b = check(n, C[str(n)], D)
        if b: errs += [f'comic{n}.js: {x}' for x in b]; continue
        X = C[str(n)]['X']; I = {plain(q[0]): q[1] for q in D['TALK']}
        for kd, who, fr, en in texts(X, D):
            t = plain(fr)
            if who == 'max' or not re.search(r'[a-zà-ÿœ]', t): continue   # a noise in capitals is not a line to learn
            I[t] = ipa(t)
            if not I[t]: errs.append(f'comic{n}.js: no sound for "{t}"')
        soft = [f for v in D['C'].values() for fs in v.values() for f in fs] + [x.strip() for m in D['MODEL'] for x in [m[1], *re.findall(r'[^.!?]+[.!?]', m[1])]]
        for v in D['C']:   # storybook past of -er verbs: rule, the dictionary has few of them
            inf = (P.get(v) or [''])[0]
            if v.endswith('er') and v != 'aller' and inf.endswith('e'):
                for e, s in {'ai': 'e', 'as': 'a', 'a': 'a', 'âmes': 'am', 'âtes': 'at', 'èrent': 'ɛʁ'}.items():
                    st = v[:-2] + {'g': 'e', 'c': ''}.get(v[-3], '') * (e != 'èrent'); st = st[:-1] + 'ç' if v[-3] == 'c' and e != 'èrent' else st; P.setdefault(st + e, [inf[:-1] + s, ''])
        for t in dict.fromkeys(map(plain, soft)):
            k = len(ipa.__globals__['errs']); x = ipa(t); del ipa.__globals__['errs'][k:]   # a verb form without a sound is only left out
            if x: I.setdefault(t, x)
        before = [m for m in days if m < n and days[m].get('g', 9) == D.get('g', 9) and (days[m].get('kind') or 'lesson') == 'lesson' and str(m) in C and C[str(m)].get('H')]
        prev = [[w['w'], m, *(C[str(m)]['H']['words'][w['w']][k] for k in ('a', 'g', 'ipa', 'en'))] for m in before for w in days[m]['W'] if w['w'] in C[str(m)]['H']['words']]
        wk = [m for m in HD if m in days and days[m].get('week', 1) == D.get('week', 1) and days[m].get('g', 9) == D.get('g', 9)]
        cnt = []; nw = lambda m: len(C[str(m)]['H'].get('words') or {}) if C[str(m)].get('H') else 0; k = len(prev) - sum(nw(m) for m in before if m in wk)
        for m in wk:
            if k: cnt.append([m, k])
            k += nw(m)
        E = {}; lines = set(I) | {plain(s).strip() for s in walk(D)} | {plain(s).strip() for d, v in lx.items() if d <= n for s in v} | {plain(l) for l in tiles(X)}
        for t in lines:
            if len(t) > 200 or t not in I and slug(t) not in (K1 if n > 130 else K0): continue
            for w in t.split():
                if not re.search(r'[^\W_]', w): continue
                k, q, js = ear(w)
                if q != js: E[k] = q
        E = dict(sorted(E.items())); unk = [k for k, q in E.items() if not q and any(k in x.lower().replace('’', "'") for x in I)]
        if unk: print(f'comic {n}: the ear does not know', ', '.join(unk))
        old = {str(m): f'hooks{m}.js?v={fh(f"hooks{m}.js")}' for m in sorted({*before, *wk} - {n})}
        dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
        wr(f'comic{n}.d.js', f'window.CXD={dump(dict(ipa=I, prev=prev, hk=old, wk=wk, cnt=cnt, wn={m: nw(m) for m in wk if nw(m) != 5}))};\nwindow.EARW={dump(E)};\n'); done.append(n)
    return done, errs
def A1():
    """names of the sounds in the first folder a/ (tools/audio1.txt). Days 1 to 130 use only these; other sounds of Grade 11 live in the sister repository french_audio2"""
    if not hasattr(A1, 'v'): A1.v = set(open(os.path.join(HERE, '..', 'tools', 'audio1.txt'), encoding='utf-8').read().split())
    return A1.v
def day_lines(E):
    """every French line of one day that can be heard, with 1 for the man's voice"""
    for w in E['W']:
        yield w['w'], 0
        for s in w['ex'] + list(w['t'].values()) + [w['clue']]: yield s[0], 0
    for q in E['TALK']: yield q[0], 1; yield q[3], 0
    for s in E.get('TOOL', {}).get('ex', []): yield s[0], 0
    for m in E['MODEL']:
        yield m[1], 0
        for x in re.findall(r'[^.!?]+[.!?]', m[1]): yield x.strip(), 0
    if E.get('END'): yield E['END'][0], 0
    for v in E['C'].values():
        for fs in v.values():
            for f in fs: yield f, 0
    for l in E.get('READ', {}).get('lines', []) + E.get('SOUND', {}).get('lines', []): yield l[0], 0  # from Grade 10 on
    for q in E.get('SPEAK', []): yield q[0], 1; yield q[2], 0
    for q in E.get('AROUND', []): yield q[1], 0
    for q in E.get('PAIR', {}).get('q', []): yield q[0], 1
    for c in E.get('COG', []): yield c[0], 0
    for x in E.get('EXAM', []):  # midterm part 1: both texts, line by line
        for l in x['READ']['lines']: yield l[0], 0
    for t in E.get('TABLE', []):
        for f in t[2]: yield f, 0
    for q in E.get('DIAG', []):
        if q['q'] == 'tense': yield q['s'], 0
        if q['q'] == 'gap': yield q['g'][0].replace('___', q['g'][1][0]), 0
        if q['q'] == 'lie': yield from ((x, 0) for x in q['l'][:3])
def names(D, n, days):
    """file names of every sound of day n: lines, base entries, comic lines and noises"""
    return {slug(plain(t)) for t, _ in day_lines(D)} | {slug(plain(x[0])) for b in D.get('B', []) for x in b['x']} | set(jobs({n: D})) | {'fx-' + x for x in FXN}
def page(h, n):
    """the page of a comic day: two more fonts, the comic style, content before app.js"""
    h = h.replace('&display=swap">', '&family=Bangers&family=Patrick+Hand&display=swap">', 1).replace('<link rel="stylesheet" href="app.css">', '<link rel="stylesheet" href="app.css">\n<link rel="stylesheet" href="comic.css">')
    return h.replace('<script src="app.js">', ''.join(f'<script src="{f}"></script>\n' for f in (f'comic{n}.js', f'hooks{n}.js', f'comic{n}.d.js')) + '<script src="app.js">')

def unpage(h):
    """day1.html is the template of all pages: the same page without the comic parts"""
    h = h.replace('&family=Bangers&family=Patrick+Hand', '').replace('\n<link rel="stylesheet" href="comic.css">', '')
    return re.sub(r'<script src="(?:comic\d+|hooks\d+|comic\d+\.d)\.js"></script>\n', '', h)

def jobs(days):
    """sound files of the comics: {slug: (text, voice, pitch, rate)}; fx-*.mp3 are made by gen_audio.py"""
    o = {}; N = [n for n in comic_days() if n in days]
    if not N: return o
    C = load(N)
    for n in N:
        X = C[str(n)]['X']
        for kd, who, fr, en in texts(X, days[n]):
            t = plain(fr)
            if who and who != 'max': o[slug(who + ' ' + t)] = (t, *VOICE[who])
            if who != 'max' and re.search(r'[a-zà-ÿœ]', t): o.setdefault(slug(t), (t, SY, '+0Hz', '-8%'))
        for t in tiles(X): o.setdefault(slug(t), (t, SY, '+0Hz', '-8%'))
        for q in days[n]['TALK']: o[slug('roy ' + plain(q[0]))] = (plain(q[0]), *VOICE['roy'])
    return o
