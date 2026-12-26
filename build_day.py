"""day2..5.txt -> dayN.js + dayN.html. Dictionary entries pile up day after day: each word is explained on the day it first appears."""
import glob, hashlib, json, os, random, re, subprocess, sys, unicodedata
from build_lex import ipa, P, NAMES, L, G, B, errs, FIX
P.update({'zoé': ['zo.e', ''], 'max': ['maks', ''], 'sur': ['syʁ', ''], 'quelqu’un': ['kɛl.kœ̃', ''], 'gentil': ['ʒɑ̃.ti', '']})
P.update({'oie': ['wa', ''], 'oies': ['wa', ''], 'd’oie': ['dwa', '']})
for a, b in dict(épice='e.pis', épices='e.pis', louche='luʃ', louches='luʃ', fricot='fʁi.ko', fricots='fʁi.ko', acadien='a.ka.djɛ̃', acadiens='a.ka.djɛ̃', acadienne='a.ka.djɛn', acadiennes='a.ka.djɛn',
                 brunswick='bʁœn.swik', miette='mjɛt', miettes='mjɛt', navet='na.vɛ', navets='na.vɛ', ruban='ʁy.bɑ̃', rubans='ʁy.bɑ̃').items(): P.setdefault(a, [b, ''])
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
FIX += [(r'(?<=ɑ̃)t (?=ɑ̃)', '.t‿'), ('ʒii', 'ʒi'), ('ʃɛf dœvʁ', 'ʃɛ dœvʁ'), (r'a\.və\.niʁ', 'av.niʁ')]
# Grade 10 words the pronunciation dictionary lacks
for a, b in dict(toutou='tu.tu', toutous='tu.tu', glissoire='ɡli.swaʁ', glissoires='ɡli.swaʁ', cauchemar='koʃ.maʁ', cauchemars='koʃ.maʁ', bille='bij', billes='bij', bidule='bi.dyl', bidules='bi.dyl',
                 colombie='kɔ.lɔ̃.bi', britannique='bʁi.ta.nik', michif='mi.ʃif', alberta='al.bɛʁ.ta', édouard='e.dwaʁ', ontario='ɔ̃.ta.ʁjo', métis='me.tis', métisse='me.tis', métisses='me.tis').items(): P.setdefault(a, [b, ''])
for v in ('gronder ɡʁɔ̃.de', 'collectionner kɔ.lɛk.sjɔ.ne'): er_sounds(*v.split())
NAMES |= {'zoé', 'max', 'georgette'}; P['georgette'] = ['ʒɔʁ.ʒɛt', '']
P['aurai'] = ['o.ʁe', '']
for a, b in dict(castor='kas.tɔʁ', castors='kas.tɔʁ', dragon='dʁa.ɡɔ̃', dragons='dʁa.ɡɔ̃', escalader='ɛs.ka.la.de').items(): P.setdefault(a, [b, ''])
for a, b in dict(auras='o.ʁa', aurez='o.ʁe', aurons='o.ʁɔ̃', auront='o.ʁɔ̃', seras='sə.ʁa', serez='sə.ʁe', serons='sə.ʁɔ̃', seront='sə.ʁɔ̃', iras='i.ʁa', ira='i.ʁa', irez='i.ʁe', irons='i.ʁɔ̃', iront='i.ʁɔ̃',
                 fera='fə.ʁa', feras='fə.ʁa', ferez='fə.ʁe', ferons='fə.ʁɔ̃').items(): P.setdefault(a, [b, ''])
# Grade 11 words the pronunciation dictionary lacks
if os.path.exists('sounds11.txt'):
    for l in open('sounds11.txt', encoding='utf-8'):
        if l.strip() and l[0] != '#': a, b = l.split(); P.__setitem__(a[1:], [b, '']) if a[0] == '!' else P.setdefault(a, [b, ''])   # !word = the dictionary is wrong
for v in ('griller ɡʁi.je', 'masser ma.se', 'enfiler ɑ̃.fi.le', 'boiter bwa.te'): er_sounds(*v.split())
O = ['pqp', 'pa', 'ps', 'imp', 'pc', 'pres', 'fa', 'fut', 'fp']
PR, AL = ['je', 'tu', 'il', 'nous', 'vous', 'ils'], ['vais', 'vas', 'va', 'allons', 'allez', 'vont']
# SVG colours: light-dark(A,B) becomes var(--sN); the pairs live in app.css between the svg-vars markers (old Safari lacks light-dark)
SVRX = re.compile(r'light-dark\(\s*([^,()]+?)\s*,\s*([^()]+?)\s*\)')
def svg_read():
    css = open('app.css', encoding='utf-8').read(); m = re.search(r'/\*svg-vars\*/(.*?)/\*svg-vars-end\*/', css, re.S)
    if not m: return {}
    r = m[1]; a = re.match(r'\s*:root\{(.*?)\}', r, re.S)[1]; b = re.search(r'prefers-color-scheme:dark\)\{:root\{(.*?)\}', r, re.S)[1]
    pa = dict(re.findall(r'--s(\d+):([^;]+)', a)); pb = dict(re.findall(r'--s(\d+):([^;]+)', b))
    return {(pa[i].lower(), pb[i].lower()): (int(i), pa[i], pb[i]) for i in pa}
SV = svg_read()
def sv(t):
    def one(m):
        k = (m[1].lower(), m[2].lower())
        if k not in SV: SV[k] = (max([v[0] for v in SV.values()] + [0]) + 1, m[1], m[2])
        return f'var(--s{SV[k][0]})'
    return SVRX.sub(one, t)
def svg_write():
    v = sorted(SV.values()); L = lambda i: ';'.join(f'--s{x[0]}:{x[i]}' for x in v)
    blk = f'/*svg-vars*/\n:root{{{L(1)}}}\n@media (prefers-color-scheme:dark){{:root{{{L(2)}}}}}\n:root[data-theme=light]{{{L(1)}}}\n:root[data-theme=dark]{{{L(2)}}}\n/*svg-vars-end*/'
    css = open('app.css', encoding='utf-8').read()
    css = re.sub(r'/\*svg-vars\*/.*?/\*svg-vars-end\*/', lambda m: blk, css, flags=re.S) if '/*svg-vars*/' in css else css.rstrip('\n') + '\n' + blk + '\n'
    open('app.css', 'w', encoding='utf-8', newline='\n').write(css)
js = open('app.js', encoding='utf-8').read(); js2 = sv(js)
if js2 != js: open('app.js', 'w', encoding='utf-8', newline='\n').write(js2)
def load(f): return json.loads(open(f, encoding='utf-8').read().removeprefix('const D=').rstrip().rstrip(';'))
def regular(v):
    """regular -er verb that the TCF tables lack"""
    r, pp = v[:-2], v[:-2] + 'é'
    o = r + 'e' if r[-1] == 'g' else r[:-1] + 'ç' if r[-1] == 'c' else r   # before a and o: nous chargeons, je lançais
    q = re.sub(r'[eé](?=[^aeiouyéèêâîôûç]$)', 'è', r); f = re.sub(r'e(?=[^aeiouyéèêâîôûç]$)', 'è', r)   # before a silent e: je mène; in the future: je mènerai
    st = lambda k, e: (f if k == 'fut' else q if k == 'pres' and e in ('e', 'es', 'ent') else o if e[0] in 'aoâ' else r) + e
    j = lambda i, x: ('j’' if i == 0 and x[0] in 'aeiouyhéê' else PR[i] + ' ') + x
    end = dict(pres='e es e ons ez ent', imp='ais ais ait ions iez aient', ps='ai as a âmes âtes èrent', fut='erai eras era erons erez eront')
    t = {k: [j(i, st(k, e)) for i, e in enumerate(x.split())] for k, x in end.items()}
    aux = dict(pc='ai as a avons avez ont', pqp='avais avais avait avions aviez avaient', pa='eus eus eut eûmes eûtes eurent', fa='aurai auras aura aurons aurez auront')
    t.update({k: [j(i, h) + ' ' + pp for i, h in enumerate(x.split())] for k, x in aux.items()})
    t['fp'] = [f'{p} {q} {v}' for p, q in zip(PR, AL)]
    return t
def conj(v):
    d = json.load(open(f'D:/0.study/tcf-french/site/forms/{unicodedata.normalize("NFD", v)[0]}.json', encoding='utf-8')).get(v)
    if not d or 'T' not in d: assert v.endswith('er'), v; return regular(v)   # no entry, or the entry is the noun (le goûter)
    return {k: [f'{p} {a} {v}' for p, a in zip(PR, AL)] if k == 'fp' else [x[0] for x in d['T'][k]] for k in O}
RP = ['me', 'te', 'se', 'nous', 'vous', 'se']
ASPH = ('hât', 'heurt', 'hiss', 'hasard', 'hai', 'haï', 'hauss')   # aspirated h: no elision (je me hâte)
def irregular_er(v):
    """an -er verb whose stem changes (ennuyer, allonger, lancer, lever) and that the TCF tables lack: regular() would print wrong forms"""
    return bool(re.search(r'(?:[ygc]|[eé][^aeiouyéèêâîôû]{1,2})er$', v)) and v not in json.load(open(f'D:/0.study/tcf-french/site/forms/{unicodedata.normalize("NFD", v)[0]}.json', encoding='utf-8'))
def refl_rows(t):
    """the present of a reflexive verb from the plain present: je me lève, tu te lèves ... ; me/te/se become m’/t’/s’ before a vowel or a silent h (je m’habille)"""
    out = []
    for s, rp, x in zip(PR, RP, t):
        f = re.split(r'[ ’]', x)[-1]; out.append(f"{s} {rp[0] + '’' if rp in ('me', 'te', 'se') and f[0] in 'aeiouyhéèêâîôûœ' and not f.startswith(ASPH) else rp + ' '}{f}")
    return out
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
    if snd(fut[0]).endswith('ʁe'):   # the conditional: the stem of the future, the endings of the imperfect
        for e, x in dict(ais='ɛ', ait='ɛ', aient='ɛ', ions='jɔ̃', iez='je').items(): P.setdefault(fut[0][:-2] + e, [snd(fut[0])[:-1] + x, ''])
    if len(pres) > 3 and snd(pres[3]).endswith('ɔ̃'): P.setdefault(pres[3][:-3] + 'ant', [snd(pres[3])[:-2] + 'ɑ̃', ''])
    I = ['ɛ', 'ɛ', 'ɛ', 'jɔ̃', 'je', 'ɛ']
    base = next((snd(f)[:-1] for f, e in zip(imp, I) if e == 'ɛ' and snd(f).endswith('ɛ')), '') or (snd(pres[3])[:-2] if snd(pres[3]).endswith('ɔ̃') else '') or (inf[:-1] if v.endswith('er') else '')
    if base:
        for f, e in zip(imp, I): P.setdefault(f, [base + (('i.' + e) if e[0] == 'j' and re.search('[pbtdkɡfv][ʁl]$', base) else e), ''])
    m = re.search(r'(\w+[éiu])\(e\)', t['pc'][0])
    if m and snd(m[1]):
        for x in ('e', 's', 'es'): P.setdefault(m[1] + x, [snd(m[1]), ''])
VIS = re.compile(r'(^|\b(?:une|la|les|des|de|d’autres|cette|ces|chaque|sa|ses|ma|mes|ta|tes|nos|vos|deux|trois|quatre|cinq|six|dix|douze|petites?|grosses?|vieilles?|dernières?|premières?|bonnes?|mauvaises?|longues?) )vis(?!\w)', re.I)
def say(t):
    r = ipa(VIS.sub(r'\1visse', t.replace('*', '')))   # une vis (a screw) ends in s, je vis (I live) does not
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
# Grade table: the app and the map read it through course.js. Grade 9 week and day titles are the old map texts.
GRADES = [dict(g=9, first=1, last=65, final=65, story='Where is Gaston?', weeks=[
    ('Week 1: school, family, home, food', 'Now, yesterday and tomorrow: the three tenses you need first.', 'Where is Gaston?'),
    ('Week 2: me and my friends', 'Who writes the secret letters? Describe people to find out.', 'Who writes the secret letters?'),
    ('Week 3: my day', 'Who changed the school clock? Follow a whole day, from alarm to bed.', 'Who changed the school clock?'),
    ('Week 4: around town', 'Where is the golden feather? Ask the way and find it.', 'Where is the golden feather?'),
    ('Week 5: hobbies, then and now', 'Who is the goose in the old photo? Learn to say what people used to do.', 'Who is the goose in the old photo?'),
    ('Week 6: comparing things', 'Who took the gold medal? More, less, better and the best.', 'Who took the gold medal?'),
    ('Week 7: opinions', 'Who votes against Gaston? Say what you think, and why.', 'Who votes against Gaston?'),
    ('Week 8: travel', 'Where is Gaston going? Say what will happen one day.', 'Where is Gaston going?'),
    ('Week 9: the outdoors', 'What makes that terrible noise at night? Weather, nature and what happens if.', 'What makes that terrible noise?'),
    ('Week 10: stories', 'Who took the last page? Say what had happened before.', 'Who took the last page?'),
    ('Week 11: Québec', 'Who ordered a hundred crêpes? Vous, some, numbers to 100, polite orders.', 'Who ordered a hundred crêpes?'),
    ('Week 12: clothes and birthdays', 'Whose birthday is it? This and these, dates, avoir phrases, giving orders.', 'Whose birthday is it?'),
    ('Week 13: the last case', 'Who is the new inspector? Likes, venir, can and must, every tense.', 'Who is the new inspector?'),
    ], days=[
    ('Gaston disappears', 'école, cours, élève, devoirs, autobus'), ('Who bought the ticket?', 'famille, mère, père, sœur, chien'), ('A goose in the house', 'maison, chambre, jardin, fenêtre, lit'), ('The great fry robbery', 'pain, fromage, pomme, frites, cuisine'), ('Bring Gaston home', ''),
    ('The person in the yard', 'fille, garçon, cheveux, yeux, lunettes'), ('Left in the snow', 'manteau, chapeau, sac, chaussure, couleur'), ('A letter for a goose', 'lettre, question, réponse, voix, secret'), ('An invitation for Gaston', 'fête, cadeau, musique, jeu, photo'), ('Unmask the writer', ''),
    ('The clock that runs late', 'réveil, douche, dent, miroir, serviette'), ('The recess that never ends', 'horaire, récréation, casier, livre, note'), ('Who is in the library?', 'sport, équipe, piscine, guitare, bibliothèque'), ('Gaston’s secret night', 'émission, vaisselle, message, histoire, nuit'), ('Who changed the clock?', ''),
    ('The golden feather is gone', 'rue, magasin, parc, pont, place'), ('Follow the feathers', 'coin, feu, carte, chemin, panneau'), ('Gaston pays in feathers', 'argent, prix, boulangerie, vendeur, caisse'), ('The goose took the ferry', 'vélo, traversier, plage, pluie, parapluie'), ('Find the golden feather', ''),
    ('The old school album', 'album, dessin, danse, chanson, enfance'), ('The toy cupboard', 'jouet, ballon, patin, corde, cabane'), ('Grandma’s village', 'grand-mère, village, champ, cheval, lac'), ('The school concert', 'concert, piano, scène, groupe, costume'), ('Who is the old goose?', ''),
    ('Animals on the starting line', 'chat, oiseau, lapin, souris, tortue'), ('The big day of the contest', 'concours, médaille, juge, foule, course'), ('Arms, wings and noses', 'bras, main, aile, bec, nez'), ('Up in the tree', 'arbre, nid, trou, point, objet'), ('Who took the gold medal?', ''),
    ('No more goose at school', 'débat, avis, raison, problème, règle'), ('Gaston on the complaints list', 'bruit, odeur, tache, repas, sourire'), ('Posters on every door', 'affiche, directeur, réunion, signature, journal'), ('The vote', 'vote, boîte, liste, résultat, valise'), ('Who votes against Gaston?', ''),
    ('Is Gaston at the airport?', 'voyage, aéroport, avion, passeport, siège'), ('Whistles at the station', 'train, gare, quai, voyageur, arrêt'), ('A room for a goose', 'hôtel, clé, musée, souvenir, île'), ('Which country is it?', 'pays, langue, téléphone, adresse, retour'), ('Where is Gaston going?', ''),
    ('Is it the storm?', 'soleil, nuage, vent, orage, température'), ('Is it the river?', 'forêt, montagne, rivière, sentier, étoile'), ('Is it a bear?', 'tente, lampe, bois, moustique, ours'), ('Is it a beaver?', 'castor, eau, déchet, planète, plante'), ('What makes that terrible noise?', ''),
    ('The missing page', 'page, titre, personnage, auteur, conte'), ('The thief who left', 'voleur, trace, témoin, preuve, escalier'), ('The tale in the book', 'roi, reine, château, trésor, dragon'), ('The new ending', 'fin, début, mot, larme, coffre'), ('Who took the last page?', ''),
    ('Who called the café?', 'café, client, serveur, menu, commande'), ('What does the customer want?', 'chocolat, crêpe, sirop, soupe, sucre'), ('Feathers on the snow', 'carnaval, statue, défilé, tuque, traîneau'), ('Who is the customer?', 'verre, assiette, addition, dessert, pourboire'), ('Who ordered a hundred crêpes?', ''),
    ('Whose coat is grey?', 'chemise, robe, chandail, pantalon, botte'), ('When is the birthday?', 'saison, anniversaire, calendrier, mois, invitation'), ('How many candles?', 'bougie, surprise, couteau, boisson, paquet'), ('Who has no invitation?', 'rideau, lumière, chaise, masque, silence'), ('Whose birthday is it?', ''),
    ('Who will take Roy’s place?', 'métier, enquête, talent, loupe, rapport'), ('Does Max understand?', 'bureau, phrase, erreur, accent, conversation'), ('Roy’s big exam', 'examen, exercice, mission, effort, diplôme'), ('The goodbye ceremony', 'cérémonie, discours, étape, mémoire, avenir'), ('Who is the new inspector?', ''),
    ]),
    dict(g=10, first=66, last=130, diag=66, story='Inspector You', weeks=[
    ('Week 1: back to school', 'Who is Malik? Meet the new student and talk about yourself.', 'Who is Malik?'),
    ('Week 2: my home', 'Where is Roy’s map? Describe rooms and say where things are.', 'Where is Roy’s map?'),
    ('Week 3: trips and places', 'Who took the postcards? Tell what happened on a trip.', 'Who took the postcards?'),
    ('Week 4: memories', 'Whose is the memory box? Say how things used to be.', 'Whose is the memory box?'),
    ('Week 5: films and stories', 'Who is the stranger in the film? Tell a story in order and say what you thought.', 'Who is the stranger in the film?'),
    ('Week 6: food and meals', 'Who is the secret chef? Say how much, order politely, and use en.', 'Who is the secret chef?'),
    ('Week 7: people and gifts', 'Who sends the gifts? It, them, me and you, then the midterm.', 'Who sends the gifts?'),
    ('Week 8: friends and messages', 'Who writes at midnight? To him, to her, to them.', 'Who writes at midnight?'),
    ('Week 9: daily routine', 'Who takes the bathroom every morning? Say what you do to yourself.', 'Who takes the bathroom every morning?'),
    ('Week 10: health', 'Why does Malik go to the nurse? Say where it hurts and give advice.', 'Why does Malik go to the nurse?'),
    ('Week 11: technology', 'Who is the mystery voice? Verbs with à and de, each other, nobody.', 'Who is the mystery voice?'),
    ('Week 12: dreams and plans', 'Whose dream is in the time capsule? Say what you will do and what you would like.', 'Whose dream is in the time capsule?'),
    ('Week 13: French in Canada', 'Who sent the old postcards? Local words, people and peoples, then the final test.', 'Who sent the old postcards?'),
    ]),
    dict(g=11, first=131, last=195, diag=131, story='The Feather Agency', weeks=[
    ('Week 1: open for business', 'Who is the first client? Introduce yourself, hold an interview and choose the right past.', 'Who is the first client?'),
    ('Week 2: at the market', 'Who tastes everything at the market? It, them, some of it, there: the short words together.', 'Who tastes everything at the market?'),
    ('Week 3: in the kitchen', 'What is in the chef’s secret recipe? Give orders kindly and explain a recipe.', 'What is in the chef’s secret recipe?'),
    ('Week 4: training', 'Why does the champion lose every match? Say how long, how often, and what you do to yourself.', 'Why does the champion lose every match?'),
    ('Week 5: the clinic', 'Who is the patient in room 12? Before, after and while: health and advice.', 'Who is the patient in room 12?'),
    ('Week 6: inventions and cars', 'Whose machine is under the blue sheet? Say what it would do, and ask politely.', 'Whose machine is under the blue sheet?'),
    ('Week 7: when things break', 'Who takes everything apart? Report a problem, then the midterm.', 'Who takes everything apart?'),
    ('Week 8: lost in Québec City', 'Who moves the street signs? Say what will happen and how to get there.', 'Who moves the street signs?'),
    ('Week 9: services in town', 'Who writes the notes that tell the future? When it happens, as soon as it happens, which one.', 'Who writes the notes that tell the future?'),
    ('Week 10: a job for somebody', 'Who is the perfect candidate? If I am, if I were: letters, calls and interviews.', 'Who is the perfect candidate?'),
    ('Week 11: careers', 'Who is the guest nobody can name? Who, that, where, whose: longer sentences.', 'Who is the guest nobody can name?'),
    ('Week 12: news and opinions', 'Who started the rumour? Give reasons, spot a one-sided story, quote fairly.', 'Who started the rumour?'),
    ('Week 13: the French-speaking world', 'Who is calling from so far away? One language, many places, then the final test.', 'Who is calling from so far away?'),
    ])]

# ---- Grade 10 helpers -------------------------------------------------------------------------------------------------------
NAMES |= {'malik', 'tremblay', 'gagnon', 'noah', 'québec', 'vancouver', 'alex', 'm'}  # m: M. Gagnon
NAMES |= {'moncton', 'gabrielle', 'boniface', 'saint', 'calgary', 'paris'}   # week 13
for a, b in dict(moncton='mɔŋk.tɔn', calgary='kal.ɡa.ʁi', gabrielle='ɡa.bʁi.jɛl', boniface='bɔ.ni.fas', acadie='a.ka.di', haïti='a.i.ti', sénégal='se.ne.ɡal', autochtone='o.tɔk.tɔn', autochtones='o.tɔk.tɔn', perle='pɛʁl', perles='pɛʁl', broche='bʁɔʃ', broches='bʁɔʃ',
                 fâchait='fɑ.ʃɛ', intéressait='ɛ̃.te.ʁɛ.sɛ').items(): P.setdefault(a, [b, ''])
NAMES |= {'abracadabra', 'érables'}   # weeks 9 to 12: the magic word and Léa’s street (lower case: the checks compare lower case)
P.setdefault('abracadabra', ['a.bʁa.ka.da.bʁa', '']); P.setdefault('érables', ['e.ʁabl', ''])
for a, b in dict(capsule='kap.syl', capsules='kap.syl', temporelle='tɑ̃.pɔ.ʁɛl', temporelles='tɑ̃.pɔ.ʁɛl', dentifrice='dɑ̃.ti.fʁis', pyjama='pi.ʒa.ma', paillette='pa.jɛt', paillettes='pa.jɛt', rasoir='ʁa.zwaʁ', raser='ʁa.ze',
                 habiller='a.bi.je', doré='dɔ.ʁe', amusons='a.my.zɔ̃', béquille='be.kij', béquilles='be.kij', plâtre='plɑtʁ', laitue='lɛ.ty', oison='wa.zɔ̃', oisons='wa.zɔ̃',
                 chargeait='ʃaʁ.ʒɛ', chargez='ʃaʁ.ʒe').items(): P.setdefault(a, [b, ''])
for a, b in dict(malik='ma.lik', noah='nɔ.a', vancouver='vɑ̃.ku.vɛʁ', alex='a.lɛks', tremblay='tʁɑ̃.blɛ', gagnon='ɡa.ɲɔ̃', québec='ke.bɛk').items(): P.setdefault(a, [b, ''])
class BErr(Exception): pass
LN = 0
NAMES |= {'salma', 'yacine', 'inès'}   # Grade 11 guests
def gr(n): return next((x for x in GRADES if x['first'] <= n <= x['last']), None)
fold = lambda t: re.sub(r'[\u0300-\u036f]', '', unicodedata.normalize('NFD', t.lower().replace('œ', 'oe')))  # same as app.js fold()
wc = lambda t: len([x for x in t.split() if re.search(r'\w', x)])
# word range of a @read text: weeks 1 to 3, week 4, weeks 5 to 7, weeks 8 to 10, weeks 11 to 13 (design 3, 11.3 and 12.3)
R11 = [(4, (185, 205), (260, 290), 90, 72, 120, 100), (8, (210, 235), (280, 310), 120, 84, 140, 115), (11, (220, 245), (300, 330), 120, 96, 160, 135), (99, (240, 265), (300, 330), 150, 108, 175, 145)]
R11 = lambda week, T=R11: next(x for x in T if week < x[0])   # Grade 11 by week: listening words, reading words, seconds of speaking, words on Thursday, on Friday, on a Friday with pair talk (design-grade11 4)
READ_RANGE = lambda mode, week, g=10: R11(week)[1 if mode == 'listen' else 2] if g > 10 else (75, 85) if mode == 'both' else (((62, 72) if week < 4 else (90, 100) if week == 4 else (95, 110) if week < 8 else (125, 140) if week < 11 else (185, 205)) if mode == 'listen'
                                                              else ((90, 120) if week < 4 else (130, 150) if week == 4 else (140, 175) if week < 8 else (185, 225) if week < 11 else (240, 260)))
TABLEN = 'Come back to this card when you need it.'   # from Day 86 on, the look-only card says this
TN = dict(pres='présent', pc='passé composé', imp='imparfait', fut='futur simple')
KINDS = dict(lesson=(10, 3), test=(20, 16), final=(30, 24), diag=(30, None), part1=(20, None), part2=(20, None))
TESTS = ('test', 'final', 'part1', 'part2')   # days that read the week's lesson days
# tenses of the two verb lines: weeks 1-2 present + passé composé, 3-5 imperfect + pc, 6 present + pc, 7-8 pc + simple future, 9-10 present + pc, 11 imperfect + pc, 12 present + simple future, 13 pc + simple future
core10 = lambda n: [['pres', 'pc'], ['pres', 'pc'], ['imp', 'pc'], ['imp', 'pc'], ['imp', 'pc'], ['pres', 'pc'], ['pc', 'fut'], ['pc', 'fut'], ['pres', 'pc'], ['pres', 'pc'], ['imp', 'pc'], ['pres', 'fut'], ['pc', 'fut']][min((n - 66) // 5, 12)]
# Grade 11 (design-grade11 4): imp+pc, pres+pc, imp+pc, pres+pc, pc+fut, pres+fut, pc+fut, pres+fut, pc+fut, pres+fut, imp+pc, pres+fut, pc+fut. The conditional is taught in sentences, not as a verb line
core11 = lambda n: [x.split() for x in 'imp pc,pres pc,imp pc,pres pc,pc fut,pres fut,pc fut,pres fut,pc fut,pres fut,imp pc,pres fut,pc fut'.split(',')][min((n - 131) // 5, 12)]
def spread(nw, core):
    """LINES (10) and SAY (8) for a Grade 10 day from its word count: spread over all words and both sentence kinds, no fixed indexes"""
    if not nw: return [], []
    O = [(i, r) for r in range(4) for i in range(nw)]
    Pk = [O[j * len(O) // 18] for j in range(18)] if len(O) >= 18 else [O[j % len(O)] for j in range(18)]
    row = lambda p: [p[0], 'ex', p[1] // 2] if p[1] % 2 == 0 else [p[0], 't', core[p[1] // 2]]
    return [row(Pk[i]) for i in (0, 2, 3, 5, 6, 8, 9, 11, 12, 14)], [row(Pk[i]) for i in (1, 4, 7, 10, 13, 15, 16, 17)]
# ONE plural rule for every grade: -s/-x/-z stay, -eau/-au/-eu take x, -al takes -aux, the rest takes s (carnavals, chandails, trous), plus the usual exceptions
PLX = {'cheval': 'chevaux', 'journal': 'journaux', 'œil': 'yeux', 'travail': 'travaux', 'vitrail': 'vitraux', 'corail': 'coraux', 'émail': 'émaux', 'soupirail': 'soupiraux'}
PL_X = {'bijou', 'caillou', 'chou', 'genou', 'hibou', 'joujou', 'pou'}   # -ou nouns that take x
PL_S = {'bal', 'carnaval', 'chacal', 'festival', 'récital', 'régal', 'bleu', 'pneu', 'landau'}   # -al nouns that take s, and -eu/-au nouns that take s
def pl_word(x):
    if x in PLX: return PLX[x]
    if x in PL_X: return x + 'x'
    if x in PL_S: return x + 's'
    if x.endswith(('s', 'x', 'z')): return x
    if x.endswith('al'): return x[:-2] + 'aux'
    return x + 'x' if re.search(r'(?:eau|au|eu)$', x) else x + 's'
EN_PL = dict(tooth='teeth', foot='feet', child='children', man='men', woman='women', person='people', mouse='mice', knife='knives', leaf='leaves', wolf='wolves', half='halves', shelf='shelves', life='lives', wife='wives', loaf='loaves', thief='thieves')
def en_pl(x):
    """English plural of a gloss (its last word): city -> cities, knife -> knives, tooth -> teeth, church -> churches, the rest takes s"""
    if ' of ' in x: a, _, b = x.partition(' of '); return en_pl(a) + ' of ' + b   # piece of advice -> pieces of advice
    h, _, t = x.rpartition(' '); h = h + ' ' if h else ''
    if t in EN_PL: return h + EN_PL[t]
    if re.search(r'[^aeiou]y$', t): return h + t[:-1] + 'ies'
    return h + t + ('es' if t.endswith(('ch', 'sh', 's', 'x', 'z')) else 's')
def pl_form(w):
    """plural of a noun or phrase: grand-mère -> grand-mères; carte de souhaits -> cartes de souhaits; pièce jointe -> pièces jointes; the word itself when it has no separate plural"""
    last = lambda x: x[:x.rfind('-') + 1] + pl_word(x[x.rfind('-') + 1:])
    ws = w.split(' ')
    if len(ws) > 1 and any(x in ('de', 'd’', 'à') or x.startswith('d’') for x in ws[1:]): ws[0] = last(ws[0])
    else: ws = [last(x) for x in ws]
    return ' '.join(ws)
def reg_plural(w, p):
    """the sound of a new plural form: that of the singular (-x and -s are silent), cheval and journal explicit"""
    P.setdefault('chevaux', ['ʃə.vo', '']); P.setdefault('journaux', ['ʒuʁ.no', ''])
    a, b = re.split(r'[ -]', w), re.split(r'[ -]', p)
    if len(a) == len(b):
        for x, y in zip(a, b):
            if x != y and y not in P and x in P: P[y] = list(P[x])
def plural(w, art, g, given):
    """Grade 10 plural field: the given one, else the plural rule; '' when the word is always plural or the plural sounds and looks the same"""
    p = given if given is not None else ('' if g == 'b' else pl_form(w))
    if p and given is None: reg_plural(w, p)
    return '' if p == w else p

# ---- state --------------------------------------------------------------------------------------------------------------
d1 = load('data.js'); d1['kind'] = 'lesson'
days = {1: d1}
LEX = [dict(e, d=1) for e in L]
GL = dict(G); GL.setdefault('écoles', 'schools')
SNAP = {1: (list(LEX), dict(GL))}   # dictionary after each day (the dictionary file is made from these)
FD1 = {f: 1 for e in LEX for f in e['f']}  # first day a form is in the dictionary
READS = {}   # (grade, week) -> [(day, folded text)]
FAIL = []

def words_as_entries(D, n):
    """a finished day's words join the dictionary of the next days"""
    g = gr(n)
    for w in D['W']:
        if g['g'] == 9:
            p = pl_form(w['w']) if w['a'] != 'des' else w['w']; reg_plural(w['w'], p); k = f'Day {n} word'
            f = [w['w']] + ([p] if p != w['w'] else [])
        else: f = [w['w']] + ([w['pl']] if w['pl'] else []) + w.get('xf', []); k = f"Grade {g['g']} Day {n - g['first'] + 1} word"
        LEX.append(dict(h=w['w'], k=k, en=w['en'], note=f"{w['trick'][0]}. {w['trick'][1]}", ipa=w['ipa'], f=f, x=[s[:3] for s in w['ex'][:2]], d=n, w=n))

FILES = sorted(int(f[3:-4]) for f in glob.glob('day*.txt') if re.fullmatch(r'day\d+\.txt', f) and gr(int(f[3:-4])))
DAYS = [1] + [n for n in FILES if n >= 2]
LASTG = {x['g']: max([n for n in DAYS if gr(n) == x] + [0]) for x in GRADES}
for n in DAYS[1:]:
    for a, b in re.findall(r'(?m)^@word .*?\| [mfb] \| .*? \| (\S+) \||^(\S+) \| verb', open(f'day{n}.txt', encoding='utf-8').read()): verb_sounds(a or b)

def make_diag11():
    """Grade 11 Day 1: 30 questions chosen by hand from the Grade 10 days (tools/diag11.txt: day|gap or lie|index|concept)"""
    items = []
    for l in open(os.path.join('..', 'tools', 'diag11.txt'), encoding='utf-8'):
        if l.strip() and l[0] != '#':
            k, q, i, c = l.strip().split('|'); k = int(k); items.append({'q': q, 'g' if q == 'gap' else 'l': days[k]['GAP' if q == 'gap' else 'LIE'][int(i)], 'tag': f'Grade 10, Day {k - 65}', 'c': c, 'k': k})
    random.Random(131).shuffle(items); assert len(items) == 30, len(items)
    return items
def make_diag():
    """Grade 10 Day 1: 30 questions from Grade 9, fixed seed. Item = {q, c (concept), k (Grade 9 day), ...}; options come right answer first, the app shuffles"""
    R = random.Random(66); g9 = [k for k in sorted(days) if 1 < k <= 65 and days[k]['W'] and not days[k].get('test')]
    items = []
    for v in ('être', 'avoir', 'aller', 'faire'):
        t = conj(v)['pres']
        for i in R.sample(range(6), 2):
            sp = lambda x: re.split(r'(?<=’)|(?<= )', x, maxsplit=1) if '’' in x.split(' ')[0] else x.split(' ', 1)
            p, f = sp(t[i]); p = p.strip(); o = [f] + R.sample(list(dict.fromkeys(sp(x)[1] for x in t if sp(x)[1] != f)), 3)
            k = FD1.get(f) or FD1.get(v) or 2
            items.append(dict(q='conj', s=f"{p}{'' if p.endswith('’') else ' '}___ ({v})", o=o, c='verbs', k=k if k in days and k <= 65 else 2))
    for tk, c in (('pres', 'present'), ('pc', 'pc'), ('imp', 'imp'), ('fut', 'fut')):
        cand = [(k, w['t'][tk]) for k in g9 for w in days[k]['W'] if tk in w['t'] and re.search(r'\*', w['t'][tk][0])]
        ks = sorted({k for k, _ in cand})
        for k in R.sample(ks, 4):
            r = R.choice([x for kk, x in cand if kk == k])
            items.append(dict(q='tense', s=r[0], f=re.search(r'\*(.+?)\*', r[0])[1], en=r[2], o=[TN[tk]] + [TN[x] for x in TN if x != tk], c=c, k=k))
    tk = [k for k in g9 if days[k].get('TOOL')]
    for i, k in enumerate(R.sample(tk, 6)):
        D = days[k]; tag = f'Grade 9, Day {k} sentences'  # neutral: the day's TOOL title names an unrelated topic
        items.append(dict(q='gap', g=R.choice(D['GAP']), tag=tag, c='grammar', k=k) if i < 3 else dict(q='lie', l=R.choice(D['LIE']), tag=tag, c='grammar', k=k))
    R.shuffle(items); assert len(items) == 30, len(items)
    return items

def build(n):
    """one day file -> day dict; raises on any problem (the caller prints file:line and goes on)"""
    global LN, TIP1
    G = gr(n); g = G['g']; k = n - G['first'] + 1; week = (k - 1) // 5 + 1
    src = open(f'day{n}.txt', encoding='utf-8').read().split('\n')
    flags = {m[1] for l in src if (m := re.match(r'@(diag|test|final|part1|part2)\s*$', l.strip()))}
    kind = 'diag' if 'diag' in flags or G.get('diag') == n else 'final' if 'final' in flags or G.get('final') == n else 'part1' if 'part1' in flags else 'part2' if 'part2' in flags else 'test' if 'test' in flags or (g == 9 and k % 5 == 0) else 'lesson'
    NEX = 5 if g == 9 else 2; CORE = core(n) if g == 9 else core10(n) if g == 10 else core11(n)
    D = dict(day=n, W=[], C={}, TALK=[], MODEL=[], GAP=[], LIE=[], CLW=[], ART={}, TIPM={}, B=B, LINES=LINES, SAY=SAY)
    if g == 9 and n > 20:
        sw = lambda a, at: [x if i != at else [x[0], 't', 'imp'] for i, x in enumerate(a)]
        D.update(core=CORE, LINES=swap(sw(LINES, 8), n), SAY=swap(sw(SAY, 5), n))
    elif g >= 10: D.update(core=CORE, LINES=[], SAY=[])
    sec = None; w = None; gl = {}; talks = []; extra = {}; exam = []
    def need(c, cnt, what):
        if len(c) != cnt: raise BErr(f'{what}: expected {cnt} fields separated by " = ", found {len(c)}')
    for LN, raw in enumerate(src, 1):
        s = raw.strip()
        if not s: continue
        if s[0] == '@':
            tag, _, rest = s[1:].partition(' ')
            if kind == 'part2' and tag in ('word', 'gap', 'lie'): raise BErr('@part2 takes its words, gaps and lies from the week days: remove its own @word, @gap and @lie lines')
            if tag in ('title', 'intro', 'prompt', 'after', 'next'): D[tag] = rest
            elif tag in ('diag', 'test', 'final', 'part1', 'part2'): pass
            elif tag == 'compare':
                c = rest.split(); ws = [int(m[1]) for x in c if (m := re.fullmatch(r'w(\d+)', x))]
                if len(ws) != len(c) or not c: raise BErr('@compare: expected week numbers like "@compare w1 w4"')
                D['CMP'] = []
                for x in ws:   # the week's Friday @speak
                    s = days.get(G['first'] - 1 + 5 * x, {}).get('SPEAK') if g >= 10 else None
                    if not s: raise BErr(f'@compare: week {x} has no Friday @speak (the Friday test of that week must be built before this day)')
                    D['CMP'].append(dict(w=x, q=s[0][0], ipa_q=s[0][1], model=s[0][2], ipa_model=s[0][3], en=s[0][4]))
            elif tag == 'real':
                if not rest.strip(): raise BErr('@real: expected one real-life task in English')
                D['REAL'] = rest.strip()
            elif tag == 'sense':
                c = rest.split(' = '); need(c, 3, '@sense (head = new meaning = explanation)')
                if not all(x.strip() for x in c): raise BErr('@sense: an empty field')
                h, mean, expl = (x.strip() for x in c); o = next((i for i, e in enumerate(LEX) if e['h'] == h), None)
                if o is None: o = next((i for i, e in enumerate(LEX) if h in e['f']), None)
                if o is None: raise BErr(f'@sense: {h!r} is not in the dictionary (use @lex for a new word)')
                LEX[o] = dict(LEX[o], homo=LEX[o].get('homo', []) + [[h, mean, n, expl]]); print(f'day {n}: new meaning', h, '=', mean)
                GL[h] = f"{GL.get(h, LEX[o]['h'])} / {mean.split(' (')[0]}"   # the gloss shows both meanings; a trailing (...) stays in the homo row only
            elif tag == 'pins': D['PINS'] = [[int(z) for z in y.split(',')] for y in rest.split()]
            elif tag == 'end': c = rest.split(' = '); need(c, 3, '@end'); a, b, c = c; D['END'] = [a, say(a), b]; D['TIPM'][a] = c
            elif tag == 'word':
                p = rest.split(' | ')
                if len(p) != 9 and not (g >= 10 and len(p) == 10): raise BErr(f'@word: expected 9 fields separated by " | "{" (10 with the plural)" if g >= 10 else ""}, found {len(p)}')
                h, art, gen, en, v, ven, t1, t2, one = p[:9]
                if '*' in rest: raise BErr(f'@word {h}: no * here, the word card shows it as it is')
                if gen not in ('m', 'f', 'b'): raise BErr(f'@word {h}: gender must be m, f or b, not {gen!r}')
                if g >= 10 and (any(e['h'] == h for e in LEX) or any(x['w'] == h for x in D['W'])): raise BErr(f'@word {h}: already in the dictionary (use @add for new forms)')
                w = dict(w=h, a=art, g=gen, ipa=say(h), v=v, en=en, ven=ven, trick=[t1, t2], ex=[], t={})
                if g >= 10 and n > 85 and '-' in h and len(p) == 9: raise BErr(f'@word {h}: a hyphenated word needs the plural as a 10th field')
                if g >= 10: w['pl'] = plural(h, art, gen, p[9] if len(p) == 10 else None)
                if g > 10 and re.search(r'(?:y|e[lt])er$', v) and irregular_er(v): raise BErr(f'@word {h}: no conjugation table for the verb {v!r} (its stem changes)')
                try: D['C'][v] = conj(v)
                except (AssertionError, KeyError, OSError): raise BErr(f'@word {h}: no conjugation table for the verb {v!r}')
                D['W'].append(w); sec = 'word'
                if one != '-': D['ART'][len(D['W']) - 1] = one  # '-': no a/an question (uncountable)
            elif tag == 'clue':
                if w is None: raise BErr('@clue before any @word')
                c = rest.split(' = '); need(c, 7, '@clue'); a, r, x1, x2, tip, n1, n2 = c; w['clue'] = [a, say(a), r, x1, x2]; D['TIPM'][a] = tip; D['CLW'].append([n1, n2])
            elif tag == 'tool': c = rest.split(' = '); need(c, 2, '@tool'); D['TOOL'] = dict(t=c[0], x=c[1], ex=[]); sec = 'tool'
            elif g == 9 and tag in ('read', 'rq', 'speak', 'around', 'sound', 'culture', 'source', 'cognate', 'aim', 'check', 'rubric', 'pair', 'table', 'tablenote'): raise BErr(f'@{tag} is a Grade 10 tag')
            elif tag == 'read':
                c = rest.split(' = ', 1)
                if len(c) != 2 or c[0] not in ('listen', 'read', 'both'): raise BErr('@read: expected "@read listen|read|both = Title"')
                if kind == 'part1':   # the two exam texts: each @read keeps its own @rq lines
                    if c[0] == 'both': raise BErr('@read both: a midterm part 1 has one @read listen and one @read read')
                    exam.append(dict(READ=dict(mode=c[0], t=c[1], lines=[]), RQ=[]))
                else: D['READ'] = dict(mode=c[0], t=c[1], lines=[])
                sec = 'read'
            elif tag == 'sound':
                c = rest.split(' = ', 1); need(c, 2, '@sound'); D['SOUND'] = dict(t=c[0], x=c[1], lines=[]); sec = 'sound'
            elif tag == 'rq':
                c = rest.split(' = '); need(c, 7, '@rq')
                for i, x in enumerate(c):
                    if not x.strip(): raise BErr(f'@rq: field {i + 1} is empty' + (' (the right answer)' if i == 1 else ''))
                if kind == 'part1':
                    if not exam: raise BErr('@rq before any @read')
                    exam[-1]['RQ'].append(c)
                else: D.setdefault('RQ', []).append(c)
            elif tag == 'speak':
                c = rest.split(' = '); need(c, 4, '@speak')
                if not c[3].strip().isdigit(): raise BErr('@speak: the last field must be the seconds')
                D.setdefault('SPEAK', []).append([c[0], say(c[0]), c[1], say(c[1]), c[2], int(c[3])])
            elif tag == 'around': c = rest.split(' = '); need(c, 3, '@around'); D.setdefault('AROUND', []).append([c[0], c[1], say(c[1]), c[2]])
            elif tag == 'aim':
                if not rest.strip().isdigit(): raise BErr('@aim: expected a number')
                D['AIM'] = int(rest)
            elif tag == 'check':
                c = rest.split(' = '); need(c, 3, '@check (description = regex = sentence that must NOT match)')
                try: re.compile(c[1])
                except re.error as e: raise BErr(f'@check: bad regex {c[1]!r}: {e}')
                D.setdefault('CHECK', []).append([c[0], c[1]]); extra.setdefault('chk', []).append((LN, c))
            elif tag == 'rubric':
                c = [x.strip() for x in rest.split(' / ')]
                if len(c) != 3 or not all(c): raise BErr(f'@rubric: expected 3 lines separated by " / ", found {len(c)}')
                D['RUBRIC'] = c
            elif tag == 'culture': D['CULT'] = rest
            elif tag == 'source': D['SRC'] = rest
            elif tag == 'cognate':
                c = rest.split(' = '); need(c, 4, '@cognate')
                if not all(x.strip() for x in c): raise BErr('@cognate: an empty field')
                D.setdefault('COG', []).append(c); extra.setdefault('cog', []).append((LN, c[0]))
            elif tag == 'pair':
                c = rest.split(' = ', 1); need(c, 2, '@pair'); q = [x.strip() for x in c[1].split(' / ')]
                if len(q) != 6 or not all(q): raise BErr(f'@pair: expected 6 questions separated by " / ", found {len(q)}')
                D['PAIR'] = dict(role=c[0], q=[[x, say(x)] for x in q])
            elif tag == 'table':
                D['TABLE'] = []
                for v in re.findall(r'(?:se |s’)?\S+', rest):   # a reflexive verb is written with its pronoun: se lever, s’habiller
                    refl = v.startswith(('se ', 's’')); base = v[3:] if v.startswith('se ') else v[2:] if refl else v
                    try: t = conj(base)['pres']
                    except (AssertionError, KeyError, OSError): raise BErr(f'@table: no conjugation table for {v!r}')
                    if refl and irregular_er(base): raise BErr(f'@table: no conjugation table for {v!r}')
                    fs = [v, base] + [re.split(r'[ ’]', x)[-1] for x in t]
                    fdays = [FD1[f] for f in fs if f in FD1] + ([e['d'] for e in LEX if e['h'] in (v, base)] if refl else [])   # a reflexive verb may be explained by an @lex line of the same day, before the @table
                    if not fdays: raise BErr(f'@table: {v!r} is not in the dictionary yet')
                    if refl: t = refl_rows(t)
                    D['TABLE'].append([v, min(fdays), t])
            elif tag == 'tablenote':
                if not rest.strip(): raise BErr('@tablenote: expected the sentence for the look-only card')
                D['TABLEN'] = rest.strip()
            else: sec = tag
            if tag in ('rq', 'speak', 'around', 'aim', 'check', 'rubric', 'culture', 'source', 'cognate', 'pair', 'table', 'tablenote', 'diag', 'test', 'final', 'part1', 'part2', 'compare', 'real', 'sense'): sec = None
            continue
        c = s.split(' = ')
        if sec == 'word':
            need(c, 3, 'sentence line (French = English = note)')
            row = [c[0], say(c[0]), c[1], 0]; D['TIPM'][c[0].replace('*', '')] = c[2]
            if len(w['ex']) < NEX: w['ex'].append(row)
            elif len(w['t']) < len(CORE): w['t'][CORE[len(w['t'])]] = row
            else: raise BErr(f"word {w['w']}: too many sentence lines ({NEX} sentences + {len(CORE)} verb lines, then @clue)")
        elif sec == 'tool': need(c, 3, 'tool line (French = English = note)'); D['TOOL']['ex'].append([c[0], say(c[0]), c[1], 0]); D['TIPM'][c[0].replace('*', '')] = c[2]
        elif sec == 'talk':
            need(c, 7, '@talk line')
            D['TALK'].append([c[0], say(c[0]), c[1], c[3], say(c[3]), c[4], c[6]]); D['TIPM'][c[0]] = c[2]; D['TIPM'][c[3]] = c[5]
        elif sec == 'model': need(c, 3, '@model line'); D['MODEL'].append(c)
        elif sec == 'gap':
            need(c, 5, '@gap line'); D['GAP'].append([c[0], c[1].split(' / '), c[2:]])
            if len(D['GAP'][-1][1]) != 3 or '___' not in c[0]: raise BErr('@gap: need ___ and 3 options separated by " / "')
        elif sec == 'lie': need(c, 6, '@lie line'); D['LIE'].append(c[:3] + [c[3:]])
        elif sec in ('read', 'sound'): need(c, 2, f'@{sec} line (French = English)'); (exam[-1]['READ'] if sec == 'read' and kind == 'part1' else D[sec.upper()])['lines'].append([c[0], say(c[0]), c[1]])
        elif sec in ('lex', 'add'):
            p = s.split(' | ')
            if sec == 'lex' and len(p) != 6: raise BErr(f'@lex line: expected 6 fields separated by " | ", found {len(p)}')
            if sec == 'add' and len(p) != 2: raise BErr(f'@add line: expected 2 fields separated by " | ", found {len(p)}')
            fs = [(x.split(':') + [''])[:2] for x in (p[4] if sec == 'lex' else p[1]).replace('est_ce', 'est-ce').replace(', ', ',_').split()]
            fs = [(a.replace('_', ' '), b.replace('_', ' ')) for a, b in fs]
            if sec == 'lex':
                h, k_, en, note = p[:4]
                old = next((i for i, e in enumerate(LEX) if e['h'] == h), None)
                if old is not None or any(w['w'] == h for w in D['W']):  # explained before: only new forms are added
                    if old is not None: LEX[old] = dict(LEX[old], f=LEX[old]['f'] + [a for a, _ in fs if a not in LEX[old]['f']])
                    for a, b in fs: GL.setdefault(a, b or en)
                    continue
                e = dict(h=h, k=k_, en=en, note=note, ipa={'est-ce que': 'ɛs kə', 'cinq': 'sɛ̃k'}.get(h) or say(h), f=[a for a, _ in fs], d=n,
                         x=[[a, say(a), b] for a, b in (y.split(' = ') for y in p[5].split(' ; '))])
                o = next((i for i, x in enumerate(LEX) if g >= 10 and h in x['f']), None)  # same spelling as a form of another word (entre / il entre)
                if o is not None:
                    e0 = en.split(',')[0].split(' (')[0]; HOMO.add(h); print(f'day {n}: same spelling', h, '=', LEX[o]['h'])
                    e['homo'] = [[h, GL.get(h, LEX[o]['h']), n]]; LEX[o] = dict(LEX[o], homo=LEX[o].get('homo', []) + [[h, e0, n]]); GL[h] = f"{GL.get(h, LEX[o]['h'])} / {e0}"
                LEX.append(e); GL.setdefault(h, en.split(',')[0].split(' (')[0])
            else:
                i = next((i for i, e in enumerate(LEX) if e['h'] == p[0]), None)
                if i is not None: LEX[i] = dict(LEX[i], f=LEX[i]['f'] + [a for a, _ in fs if a not in LEX[i]['f']])
                elif g >= 10 and any(x['w'] == p[0] for x in D['W']):  # forms of a word taught today: they join its entry tomorrow
                    x = next(x for x in D['W'] if x['w'] == p[0]); x['xf'] = x.get('xf', []) + [a for a, _ in fs if a not in x.get('xf', [])]
                else: raise BErr(f'@add: {p[0]!r} is not in the dictionary')
            for a, b in fs:
                if b: GL[a] = b
                elif a not in GL: GL[a] = GL.get(p[0], p[0])
        elif g >= 10: raise BErr(f'line outside a section: {s[:50]!r}')
    LN = len(src)
    # ---- checks and assembly ------------------------------------------------------------------------------------------
    if kind == 'part2' and (D['GAP'] or D['LIE'] or D['W']): raise BErr('@part2 takes its words, gaps and lies from the week days: remove its own @word, @gap and @lie lines')
    if kind == 'lesson' and not D['W']: raise BErr('a lesson day has no @word (use @test, @final or @diag for the other days)')
    for w in D['W']:
        if len(w['ex']) != NEX or len(w['t']) != len(CORE) or 'clue' not in w: raise BErr(f"word {w['w']}: needs {NEX} sentences, {len(CORE)} verb lines and a @clue (has {len(w['ex'])}, {len(w['t'])}, {'a clue' if 'clue' in w else 'no clue'})")
        GL[w['w']] = w['en'].split(',')[0]
        if g == 9:
            p = pl_form(w['w']) if w['a'] != 'des' else w['w']
            if p != w['w']: GL[p] = GL[w['w']] if w['g'] == 'b' else en_pl(GL[w['w']])
            if p != w['w'] + 's' and w['a'] != 'des': w['pl'] = p   # the app guesses word + s: say it when the plural is another form (manteaux)
        elif w['pl']: GL[w['pl']] = en_pl(GL[w['w']])
    if g >= 10 and D.get('PINS') and len(D['PINS']) != len(D['W']): raise BErr(f"@pins has {len(D['PINS'])} places for {len(D['W'])} words")
    if 'READ' in D:
        R = D['READ']; R['n'] = wc(' '.join(x[0] for x in R['lines'])); lo, hi = READ_RANGE(R['mode'], week, g)
        if not lo <= R['n'] <= hi: raise BErr(f"@read {R['mode']}: {R['n']} words, expected {lo} to {hi} in week {week}")
        want = 5 if R['mode'] == 'both' or g > 10 else 3
        if len(D.get('RQ', [])) != want: raise BErr(f"@read {R['mode']} needs {want} @rq lines, found {len(D.get('RQ', []))}")
        READS.setdefault((g, week), []).append((n, fold(' '.join(x[0] for x in R['lines']))))
    if kind == 'part1':
        modes = sorted(e['READ']['mode'] for e in exam)
        if modes != ['listen', 'read']: raise BErr('@part1 needs one @read listen and one @read read, found: ' + (', '.join(modes) or 'no @read'))
        D['EXAM'] = sorted(exam, key=lambda e: e['READ']['mode'] != 'listen')   # the listening text first
        for e in D['EXAM']:
            R = e['READ']; R['n'] = wc(' '.join(x[0] for x in R['lines'])); lo, hi = READ_RANGE(R['mode'], week, g)
            if not lo <= R['n'] <= hi: raise BErr(f"@read {R['mode']}: {R['n']} words, expected {lo} to {hi} in week {week}")
            if len(e['RQ']) != 5: raise BErr(f"@read {R['mode']} needs 5 @rq lines, found {len(e['RQ'])}")
    elif kind == 'part2' and ('READ' in D or 'RQ' in D): raise BErr('@part2 has no @read (only @part1 does)')
    if 'SOUND' in D and len(D['SOUND']['lines']) != 3: raise BErr(f"@sound needs 3 lines, found {len(D['SOUND']['lines'])}")
    if g > 10:   # seconds of speaking and words to write are fixed by the week
        _, _, _, sec_, thu, fri, pair = R11(week); aim = D.get('AIM')
        for q in D.get('SPEAK', []):
            if q[5] != sec_: raise BErr(f'@speak: {q[5]} seconds, expected {sec_} in week {week}')
        want = thu if kind == 'lesson' else {7: 60, 13: 70}.get(week) if kind == 'part2' else pair if D.get('PAIR') else fri
        if aim is not None and aim != want: raise BErr(f'@aim: {aim}, expected {want}')
    mod = fold(' '.join(m[1] for m in D['MODEL']))
    for ln, c in extra.get('chk', []):
        LN = ln
        if not re.search(c[1], mod): raise BErr(f'@check {c[0]!r}: the regex does not match the @model text')
        if re.search(c[1], fold(c[2])): raise BErr(f'@check {c[0]!r}: the regex also matches the counter-example {c[2]!r}')
    for ln, wd in extra.get('cog', []):
        LN = ln; fw = fold(wd)
        if not any(d <= n and re.search(r'(?<![a-z])' + re.escape(fw) + r'(?![a-z])', t) for d, t in READS.get((g, week), [])): raise BErr(f'@cognate {wd!r} is not in a @read text of this week (this day or earlier)')
    LN = len(src)
    D.update(g=g, k=k, week=week, kind=kind)
    D['skill'] = D['READ']['mode'] if 'READ' in D else ('write' if 'AIM' in D else 'speak' if 'SPEAK' in D or 'AROUND' in D else 'lesson') if kind == 'lesson' else 'diag' if kind == 'diag' else 'test'
    if g >= 10: D['NQ'], D['NEED'] = KINDS[kind]
    if g >= 10 and kind == 'lesson': D['LINES'], D['SAY'] = spread(len(D['W']), CORE)
    if kind == 'diag': D['DIAG'] = make_diag() if g == 10 else make_diag11()
    if kind in TESTS:  # weekly test (and the two midterm parts): everything from the week's lesson days
        D['test'] = 1; off = 0; D['days'] = [x for x in DAYS if x < n and x in days and gr(x) == G and (x - G['first']) // 5 == (k - 1) // 5 and days[x]['kind'] == 'lesson']; keep = {}
        D['ART'] = {0: 'a school', 1: 'a class', 3: 'homework, the whole pile', 4: 'a bus'} if g == 9 and n == 5 else {}
        for x in D['days']:
            S = days[x]
            D['W'] += S['W']; D['C'].update(S['C']); D['TALK'].append(S['TALK'][[1, 2, 0, 0][(x - 1) % 5] % len(S['TALK'])]) if S['TALK'] else None; D['MODEL'] += S['MODEL'][:1] if x > 1 else []
            D['GAP'] += S.get('GAP', []); D['LIE'] += S.get('LIE', [])
            for i, v in S.get('ART', {}).items(): D['ART'][off + int(i)] = v
            if x == 1: D['TIPM'].update(TIP1)
            else: D['TIPM'].update({a: b for a, b in S['TIPM'].items()})
            off += len(S['W'])
        if g == 9:
            D['LINES'] = [[0, 'ex', 0], [5, 'ex', 0], [6, 't', 'pc'], [8, 't', 'fp'], [10, 't', 'pres'], [11, 'ex', 2], [13, 't', 'pc'], [15, 'ex', 0], [17, 't', 'pres'], [19, 'ex', 4]]
            D['SAY'] = [[2, 'ex', 4], [4, 't', 'pc'], [5, 'ex', 1], [7, 't', 'fp'], [11, 't', 'pres'], [14, 'ex', 1], [16, 'ex', 1], [18, 'ex', 1]]
            if n > 20: D['LINES'][6] = [13, 't', 'imp']; D['LINES'][4] = [10, 't', 'imp']; D['SAY'][4] = [11, 't', 'imp']
            D['LINES'], D['SAY'] = swap(D['LINES'], n), swap(D['SAY'], n)
            D['prompt'] = D.get('prompt') or 'Write about your week: your family, your home and your food. Use yesterday, today and tomorrow.'
        else:
            D['LINES'], D['SAY'] = spread(len(D['W']), CORE)
            if kind in ('test', 'final'): D['RQS'] = [r + [x] for x in D['days'] for r in days[x].get('RQ', [])]   # the midterm parts have their own questions
            if kind != 'part1':   # part 1 has no recording and no writing
                sc = D['SPEAK'][0][5] if D.get('SPEAK') else (30 if week < 4 else 45); D['REC'] = dict(prep=60, rec=30, play=30) if sc < 45 else dict(prep=30, rec=sc, play=sc if g < 11 else min(sc, 60))
                D['prompt'] = D.get('prompt') or 'Rewrite your Thursday text, longer.'
            if kind in ('part1', 'part2'):
                D['MID'] = {'pair': n + 1 if kind == 'part1' else n - 1, 'pass': 32, 'of': 40, **({'final': 1} if n >= G['last'] - 1 else {})}   # the last two days of a grade are its final test
                before = [x for x in DAYS if G['first'] < x < n and x in days and gr(x) == G and days[x]['kind'] == 'lesson']
                if kind == 'part1': D['XREV'] = [[w['w'], w['ipa'], w['en'], w['trick'], x] for x in before for w in days[x]['W']]   # every word of weeks 1 to 7
                else:
                    old = [x for x in before if x not in D['days']]   # lesson days of the weeks before this one
                    D['XGAP'] = [[gp, x] for x in old for gp in days[x]['GAP']]; D['XLIE'] = [[l, x] for x in old for l in days[x]['LIE']]
                    D['GAPD'] = [x for x in D['days'] for _ in days[x]['GAP']]; D['LIED'] = [x for x in D['days'] for _ in days[x]['LIE']]; D['WD'] = [x for x in D['days'] for _ in days[x]['W']]
        if kind == 'final': D['final'] = 1; D['XGAP'] = [gp for x in DAYS if G['first'] < x <= G['last'] - 5 and gr(x) == G and days[x]['kind'] == 'lesson' for gp in days[x]['GAP']]
    if D.get('TABLE') and n > 85: D.setdefault('TABLEN', TABLEN)
    if n == 2:  # day 1 notes by sentence, for later reuse
        T1 = d1['TIP']; TIP1 = {}
        for i, x in enumerate(d1['W']):
            for j, r in enumerate(x['ex'] + [x['t'][k_] for k_ in O] + [x['clue']]): TIP1[r[0].replace('*', '')] = T1[i * 15 + j]
        for i, q in enumerate(d1['TALK']): TIP1[q[0]] = T1[75 + 2 * i]; TIP1[q[3]] = T1[76 + 2 * i]
    if os.path.exists(f'day{n}.svg'): D['scene'] = sv(open(f'day{n}.svg', encoding='utf-8').read().strip())
    if D.get('PINS'): D['PIN'] = [[*p, w['w']] for p, w in zip(D['PINS'], D['W'])]
    D['more'] = n < (LASTG[9] if g == 9 else FILES[-1])   # the last day of Grade 10 leads to Grade 11 when it is there
    days[n] = D
    seen = set()
    for i, e in enumerate(LEX):
        keep_f = [f for f in e['f'] if f not in seen or f in HOMO]; seen |= set(e['f'])
        if len(keep_f) < len(e['f']): print(f'day {n}: shared form', e['h'], sorted(set(e['f']) - set(keep_f))); LEX[i] = dict(e, f=keep_f)
    # every word of every sentence must be explained somewhere
    pls = lambda w: (w['w'], pl_form(w['w']) if w['a'] != 'des' else '') if g == 9 else (w['w'], w['pl'])
    forms = {f.lower() for e in LEX for f in e['f']} | {x.lower() for w in D['W'] for x in [*pls(w), *w.get('xf', [])] if x}
    dup = [f for e in LEX for f in e['f']]; dup = {f for f in dup if dup.count(f) > 1 and f not in HOMO}
    for k in [k for k in GL if k != k.lower()]: GL.setdefault(k.lower(), GL[k])  # names in @lex: the app looks glosses up in lower case
    phr = sorted((f for f in forms if ' ' in f or '-' in f or '’' in f[:-1]), key=len, reverse=True)
    rx = re.compile('|'.join(re.escape(p) + r'(?!\w)' for p in phr) + r'|[^\W\d_]+’|[^\W\d_]+', re.I)
    tok = lambda t: {x.lower() for x in rx.findall(t.replace('*', ''))}
    fr_new = [x[0] for x in D.get('READ', {}).get('lines', [])] + [x[0] for x in D.get('SOUND', {}).get('lines', [])] + [x[0] for x in D.get('SPEAK', [])] + [x[2] for x in D.get('SPEAK', [])] + \
             [x[1] for x in D.get('AROUND', [])] + [x[0] for x in D.get('PAIR', {}).get('q', [])] + [x[0] for x in D.get('COG', [])] + [l[0] for e in D.get('EXAM', []) for l in e['READ']['lines']]
    sents = list(D['TIPM']) + [m[1] for m in D['MODEL']] + [x[0] for e in LEX for x in e['x']] + [gp[0].replace('___', o) for gp in D['GAP'] for o in gp[1][:1]] + [x for l in D['LIE'] for x in l[1:3]] + fr_new
    notes = [q for t in D['TIPM'].values() for q in re.findall(r'\*(.+?)\*', t)]
    print(f'day {n}:', len(LEX), 'entries | unexplained', sorted({t for s in sents for t in tok(s)} - forms - NAMES), '| double', dup,
          '| no gloss', sorted(f for f in forms if f not in GL and f not in {x for w in D["W"] for x in pls(w)}), '| only in notes', sorted({t for s in notes for t in tok(s)} - forms - NAMES))
    SNAP[n] = (list(LEX), dict(GL))
    for e in LEX:
        for f in e['f']: FD1.setdefault(f, n)
    return D

HOMO = set(); TIP1 = {}
done = [1]
for n in DAYS[1:]:
    prev = done[-1]
    st = (list(LEX), dict(GL), set(HOMO), dict(FD1))
    try:
        if not days[prev].get('test'): words_as_entries(days[prev], prev)
        build(n); done.append(n)
    except Exception as e:
        FAIL.append(n); print(f"day{n}.txt:{LN}: {e}" if isinstance(e, BErr) else f"day{n}.txt:{LN}: {type(e).__name__}: {e}")
        LEX[:] = st[0]; GL.clear(); GL.update(st[1]); HOMO.clear(); HOMO |= st[2]; FD1.clear(); FD1.update(st[3]); days.pop(n, None); SNAP.pop(n, None)
DAYS = done
LASTG = {x['g']: max([n for n in DAYS if gr(n) == x] + [0]) for x in GRADES}

# ---- dictionary file: every entry once, forms with the day they came (and went) --------------------------------------------
def lex_build(upto):
    ent = {}; order = []; fd = {}; td = {}; fl = {}; gd = {}; gv = {}; prevsets = {}
    for n in sorted(x for x in SNAP if x <= upto):
        lx, gl = SNAP[n]
        for h, e in enumerate(lx):  # position in the list is the key: two entries can share a headword
            if h not in ent: order.append(h); fd[h] = {}; td[h] = {}; fl[h] = []
            ent[h] = e
            cur = set(e['f'])
            for f in e['f']:
                if f not in fd[h]: fd[h][f] = n; fl[h].append(f)
                elif f in td[h]: print('dictionary: form comes back', h, f, n); del td[h][f]
            for f in fd[h]:
                if f not in cur and f not in td[h]: td[h][f] = n
        for f, v in gl.items():
            gd.setdefault(f, n); vs = gv.setdefault(f, [])
            if not vs or vs[-1][1] != v: vs.append([n, v])
    out = []
    for h in order:
        e = dict(ent[h]); e['f'] = fl[h]; e['fd'] = fd[h]
        if td[h]: e['td'] = td[h]
        out.append(e)
    LF = dict(LEX=out, G={f: gv[f][0][1] for f in gv}, GD=gd, REV=[[w['w'], w['ipa'], w['en'], w['trick'], k] for k in DAYS if k <= upto and not days[k].get('test') for w in days[k]['W']])
    ch = {f: v for f, v in gv.items() if len(v) > 1}
    if ch: LF['GV'] = ch
    return LF
def lex_write(head, LF):
    txt = 'const LEXF=' + json.dumps(LF, ensure_ascii=False, separators=(',', ':')).replace('},{"h"', '},\n{"h"') + ';\n'
    f = head + hashlib.sha256(txt.encode('utf-8')).hexdigest()[:8] + '.js'
    open(f, 'w', encoding='utf-8', newline='\n').write(txt); return f
LF = lex_build(130); LEXES = {0: lex_write('lex-', LF)}   # days 1 to 130 keep their own file; Grade 11 days load a complete second one
if DAYS[-1] > 130: LF = lex_build(DAYS[-1]); LEXES[1] = lex_write('lex11-', LF)
LEXNAME = lambda n: LEXES[n > 130]
def lex_in_use():
    """dictionary files named by the day pages committed in git (HEAD); None when git cannot tell (then nothing is deleted)"""
    try:
        git = lambda *a: subprocess.run(['git', *a], capture_output=True, encoding='utf-8', timeout=60, cwd=os.path.dirname(os.path.abspath(__file__)))
        ls = git('ls-tree', '--name-only', 'HEAD')
        if ls.returncode: return None
        used = set()
        for pg in ls.stdout.split('\n'):
            if not re.fullmatch(r'day\d+\.html', pg): continue
            sh = git('show', 'HEAD:' + pg)
            if sh.returncode: return None
            used |= set(re.findall(r'lex(?:11)?-[0-9a-f]{8}\.js', sh.stdout))
        return used
    except (OSError, subprocess.SubprocessError): return None
USED = lex_in_use()  # old cached pages and the committed (live) pages still point at these: never delete them
if USED is not None:
    for f in glob.glob('lex-*.js') + glob.glob('lex11-*.js'):
        if f not in LEXES.values() and f not in USED: os.remove(f)

# ---- course.js ------------------------------------------------------------------------------------------------------------
def course_sub(n, G, D):
    k = n - G['first'] + 1
    if D['kind'] == 'diag': return f"Thirty questions on Grade {G['g'] - 1}: what to review"
    if D['kind'] == 'final': return 'Final test: 30 rounds on the whole course'
    if D['kind'] in ('part1', 'part2'): return ('Final test' if D['MID'].get('final') else 'Midterm') + (', part 1: listening, reading, words' if D['kind'] == 'part1' else ', part 2: grammar and sentences')
    if D['kind'] == 'test':
        if G['g'] == 9: return f'Weekly test: 20 rounds on Days {n - 4} to {n - 1}'
        ds = [x - G['first'] + 1 for x in D['days']]
        return 'Weekly test: 20 rounds' + (f' on Days {ds[0]} to {ds[-1]}' if len(ds) > 1 else f' on Day {ds[0]}' if ds else '')
    return ', '.join(w['w'] for w in D['W'])
CD = []
for n in DAYS:
    G = gr(n); D = days[n]; k = n - G['first'] + 1
    title = G['days'][k - 1][0] if G['g'] == 9 else D.get('title', '')
    sub = (G['days'][k - 1][1] or course_sub(n, G, D)) if G['g'] == 9 else course_sub(n, G, D)
    CD.append(dict(n=n, g=G['g'], k=k, week=(k - 1) // 5 + 1, kind=D['kind'], title=title, sub=sub, done=0))
CJ = dict(v=1, grades=[dict(g=x['g'], first=x['first'], last=x['last'], **({'final': x['final']} if 'final' in x else {}), **({'diag': x['diag']} if 'diag' in x else {}), story=x['story'],
          weeks=[dict(w=i + 1, title=a, blurb=b, case=c) for i, (a, b, c) in enumerate(x['weeks'])]) for x in GRADES],
          kinds={a: dict(nq=b[0], need=b[1]) for a, b in KINDS.items()}, days=CD)
open('course.js', 'w', encoding='utf-8', newline='\n').write('const COURSE=' + json.dumps(CJ, ensure_ascii=False).replace('}, {"n"', '},\n{"n"') + ';\n')

# ---- comic days (docs/comic-design.md): days with a comicN.js ---------------------------------------------------------------
import build_comic
COMIC, CERR = build_comic.run(days, ipa, P, LF['LEX'])
for n in COMIC: print(f'comic {n}: ok')

# ---- day files and pages --------------------------------------------------------------------------------------------------
svg_write()
fh = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()[:8]
def stamp(h): return re.sub(r'((?:src|href)=")([^"?#:]+\.(?:js|css))(?:\?v=\w+)?"', lambda m: f'{m[1]}{m[2]}?v={fh(m[2])}"' if os.path.exists(m[2]) else m[0], h)
TPL = open('day1.html', encoding='utf-8').read()
TPL = re.sub(r'<script src="(?:course|lex(?:11)?-[0-9a-f]{8})\.js[^"]*"></script>\n?', '', TPL); TPL = build_comic.unpage(re.sub(r'\?v=\w+', '', TPL))
for n in DAYS:
    G = gr(n); D = days[n]
    if n > 1:
        D['lex'] = LEXNAME(n)
        if n > 130: D['A1'] = sorted(build_comic.A1() & build_comic.names(D, n, days))   # sounds of this day that live in the first sound folder
        open(f'day{n}.js', 'w', encoding='utf-8', newline='\n').write('const D=' + json.dumps(D, ensure_ascii=False).replace('}, {', '},\n{') + ';\n')
    label = f'Day {n}' if G['g'] == 9 else f"Grade {G['g']} · Day {n - G['first'] + 1}"
    scripts = '<script src="course.js"></script>\n' + ('' if n == 1 else f'<script src="{LEXNAME(n)}"></script>\n') + f'<script src="{"data" if n == 1 else f"day{n}"}.js"></script>'
    h = TPL.replace('>Day 1<', f'>{label}<').replace('<script src="data.js"></script>', scripts)
    if n in COMIC: h = build_comic.page(h, n)
    open(f'day{n}.html', 'w', encoding='utf-8', newline='\n').write(stamp(h))
ix = open('index.html', encoding='utf-8').read()
if 'course.js' not in ix: ix = ix.replace('<script>\n{', '<script src="course.js"></script>\n<script>\n{', 1)
open('index.html', 'w', encoding='utf-8', newline='\n').write(stamp(ix))
for e in errs: print(*e)
for e in CERR: print(e)
if CERR: print('FAILED comics'); sys.exit(1)
if FAIL: print('FAILED days:', FAIL); sys.exit(1)
