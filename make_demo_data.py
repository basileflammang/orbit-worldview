"""Generate a fictional dataset for Orbit Worldview.

Everyone in it is invented: names, handles, messages, birthdays and stories.
Run:  python3 make_demo_data.py            -> demo_data.json
"""
import json, random, datetime, math, collections, hashlib

SEED = 20261201
rnd = random.Random(SEED)
TODAY = datetime.date.today()
BUILT = TODAY.isoformat()
START = 2018
YEARS = list(range(START, TODAY.year + 1))
NHY = (TODAY.year - START) * 2 + (1 if TODAY.month > 6 else 0) + 1

def months_between(a, b):
    out = []; y, m = a.year, a.month
    while (y, m) <= (b.year, b.month):
        out.append(f'{y}-{m:02d}'); m += 1
        if m == 13: y, m = y + 1, 1
    return out
ALL_MONTHS = months_between(datetime.date(START, 2, 1), TODAY)
def mdate(s): return datetime.date(int(s[:4]), int(s[5:7]), 15)
def ago(days): return (TODAY - datetime.timedelta(days=days)).isoformat()
def hy(d): return (d.year - START) * 2 + (1 if d.month > 6 else 0)
def uid(prefix, s): return prefix + hashlib.md5(s.encode()).hexdigest()[:12]

# ---------------- the demo person's life ----------------
ME = {'name': 'Alex', 'handle': 'alex.demo', 'birthday': '04-17'}
LIFE = [  # (from, to, home city, era title, summary, mood)
    ('2018-02', '2019-08', 'Lyon', 'Last years of school in Lyon', 'Final years of lycée, a tight friend group, weekend parties and the first serious crush. Talks about leaving France for university start early.', 'restless'),
    ('2019-09', '2020-06', 'Lyon', 'Gap year and first job', 'A year working in a café and saving money. Lots of late-night chats with school friends who have already left.', 'impatient'),
    ('2020-07', '2022-12', 'Montreal', 'Montréal: a new life', 'University in Montréal. A flatshare, a new crowd from class and the student association, winters spent indoors and summers on terraces.', 'expansive'),
    ('2023-01', '2024-08', 'London', 'London internship years', 'An internship that turns into a part-time job. Fewer, deeper friendships, long work weeks, and the Montréal group slowly going quiet.', 'driven'),
    ('2024-09', '2026-01', 'Amsterdam', 'Master in Amsterdam', 'A master programme with a very international class. Cycling everywhere, a study group that becomes close friends, a short relationship.', 'curious'),
    ('2026-02', BUILT[:7], 'Zürich', 'Starting out in Zürich', 'First full-time job. Rebuilding a social life from scratch while trying to keep the old circles alive.', 'settling'),
]
def home_of(mo):
    for a, b, c, *_ in LIFE:
        if a <= mo <= b: return c
    return LIFE[-1][2]
CIRCLES = {  # circle -> (city, active from, active to, type)
    'Lyon': ('Lyon', '2018-02', BUILT[:7], 'place'),
    'Lycée': ('Lyon', '2018-02', '2020-06', 'place'),
    'Family': (None, '2018-02', BUILT[:7], 'event'),
    'Montreal': ('Montreal', '2020-07', '2023-06', 'place'),
    'London': ('London', '2023-01', '2024-12', 'place'),
    'Amsterdam': ('Amsterdam', '2024-09', BUILT[:7], 'place'),
    'Study group': ('Amsterdam', '2024-10', BUILT[:7], 'place'),
    'Zürich': ('Zürich', '2026-02', BUILT[:7], 'place'),
    'Climbing club': ('Zürich', '2026-03', BUILT[:7], 'place'),
}
CONFIG = {
    'home': 'Zürich', 'exportDate': (TODAY - datetime.timedelta(days=3)).isoformat(), 'startYear': START,
    'moves': [{'city': 'Lyon', 'year': 2018}, {'city': 'Montreal', 'year': 2020}, {'city': 'London', 'year': 2023}, {'city': 'Amsterdam', 'year': 2024}, {'city': 'Zürich', 'year': 2026}],
    'circleLoc': {k: v[0] for k, v in CIRCLES.items() if v[0]},
    'cityMap': {'Lyon': 'Lyon', 'Montreal': 'Montreal', 'London': 'London', 'Amsterdam': 'Amsterdam', 'Zürich': 'Zürich'},
    'homeMap': {c: c for c in ('Lyon', 'Montreal', 'London', 'Amsterdam', 'Zürich')},
}

FIRST_F = 'Solène Ottilie Camille Nora Eva Rosa Margaux Elif Hana Priya Aiko Freya Lotte Sanne Isla Nadia Esme Mae Héloïse Capucine Apolline Maëlle Romane Océane Clémentine Ysaline Aurore Bettina Cosima Dagny Elodie Gwen Hedda Ilse Juna Katell Nell Odile Perrine Quitterie Roswitha Sigrid Tilde Ulla Vera Wilma Xenia Yolande'.split()
FIRST_M = 'Anselme Ruben Elio Nathan Tom Sami Malik Théo Matteo Liam Oscar Felix Jonas Daan Bram Pieter Omar Karim Ravi Kenji Diego Mateo Pablo Ethan Owen Callum Finn Rory Jasper Milan Bastien Damien Eloi Florian Gauthier Hippolyte Isidore Joachim Killian Lancelot Marius Néo Octave Philémon Quentin Rodolphe Sixtine Tancrède'.split()
LAST = 'Bernard Dubois Moreau Girard Roux Fontaine Chevalier Garnier Tremblay Gagnon Roy Côté Bouchard Gauthier Taylor Wilson Evans Hughes Clarke Patel Khan Jansen Visser Bakker Smit Meijer Müller Keller Huber Brunner Weber Rossi Ferrari Santos Nakamura Ito Novak Horvat Kowalski Lindqvist Aubert Barbier Carpentier Delacroix Esnault Fabre Guillot Hamon Imbert Joly Lacroix Noël Olivier Perrot Quéré Renaud Sauvage Texier Vasseur Devriendt'.split()
used = set()
def person_name(g):
    while True:
        n = rnd.choice(FIRST_F if g == 'F' else FIRST_M) + ' ' + rnd.choice(LAST)
        if n not in used: used.add(n); return n
def handle_of(name):
    a, b = name.lower().replace('é', 'e').replace('è', 'e').replace('ë', 'e').replace('ô', 'o').replace('ï', 'i').replace('ü', 'u').split(' ', 1)
    return rnd.choice([f'{a}.{b.replace(" ", "")}', f'{a}_{b[:3].replace(" ", "")}', f'{a}{b[0]}{rnd.randint(1, 99)}', f'_{a}.{b.split()[-1][:4]}_'])

# ---------------- people ----------------
SPEC = [  # circle, how many, closeness range, category weights, share in Orbit, share on IG
    ('Lyon', 10, (4, 9), {'friend': 6, 'close': 2, 'special': 1}, .7, .95),
    ('Lycée', 12, (2, 7), {'friend': 8, 'acquaintance': 3, 'special': 1}, .6, .95),
    ('Family', 7, (6, 10), {'family': 1}, 1, .55),
    ('Montreal', 24, (2, 9), {'friend': 12, 'close': 3, 'special': 4, 'acquaintance': 5}, .55, 1),
    ('London', 14, (2, 8), {'friend': 6, 'colleague': 6, 'special': 1}, .55, .9),
    ('Amsterdam', 16, (2, 9), {'friend': 9, 'colleague': 3, 'special': 2, 'close': 2}, .6, 1),
    ('Study group', 6, (5, 9), {'friend': 4, 'close': 2}, .85, 1),
    ('Zürich', 9, (2, 7), {'friend': 4, 'colleague': 5}, .6, .9),
    ('Climbing club', 6, (3, 7), {'friend': 5, 'acquaintance': 1}, .6, .9),
]
REL_OF = {'close': 'best_friend', 'friend': 'friend', 'special': 'situationship', 'family': 'family', 'colleague': 'colleague', 'acquaintance': 'friend'}
people = []
for circ, n, (lo, hi), cats, p_orbit, p_ig in SPEC:
    city, a, b, _ = CIRCLES[circ]
    for _ in range(n):
        g = rnd.choice('FM') if circ != 'Family' else rnd.choice('FMFM')
        cat = rnd.choices(list(cats), weights=list(cats.values()))[0]
        name = person_name(g)
        if circ == 'Family':
            name = name.split()[0] + ' Moreau'; used.add(name)
        close = rnd.randint(lo, hi) if cat not in ('close',) else rnd.randint(8, 10)
        # message history: active window inside the circle's window, with a decay
        ma, mb = months_between(mdate(a), mdate(b)), None
        start_i = rnd.randint(0, max(0, len(ma) // 2))
        span = rnd.choice([3, 5, 8, 14, 24, 40, 70])
        stay = cat in ('close', 'family') or rnd.random() < .35
        months = {}
        base = {'close': 700, 'special': 600, 'friend': 160, 'family': 60, 'colleague': 90, 'acquaintance': 30}[cat] * (.4 + close / 10)
        for k, mo in enumerate(ma[start_i:] + (months_between(mdate(b), TODAY)[1:] if stay else [])):
            age = k / max(1, span)
            level = base * (math.exp(-age) if not stay else (0.35 + .65 * math.exp(-age))) * rnd.uniform(.3, 1.7)
            if cat == 'special' and k > span: level *= .15
            if rnd.random() < .18: level = 0
            v = int(level)
            if v > 0: months[mo] = v
        if not months: months[ma[start_i]] = rnd.randint(5, 40)
        # keep some current: recent contact for live people
        if stay and rnd.random() < .7:
            months[BUILT[:7]] = months.get(BUILT[:7], 0) + rnd.randint(4, 60)
        people.append(dict(name=name, g=g, circle=circ, city=city, cat=cat, close=close, months=months,
                           in_orbit=rnd.random() < p_orbit, on_ig=rnd.random() < p_ig))

# a few Instagram-only people outside any circle (old flings, internet friends)
for _ in range(10):
    g = rnd.choice('FM'); mo0 = rnd.choice(ALL_MONTHS[:-6])
    ms = months_between(mdate(mo0), min(TODAY, mdate(mo0) + datetime.timedelta(days=rnd.randint(30, 200))))
    people.append(dict(name=person_name(g), g=g, circle=home_of(mo0), city=home_of(mo0), cat='special' if rnd.random() < .5 else 'acquaintance', close=rnd.randint(2, 5),
                       months={m: rnd.randint(10, 400) for m in ms}, in_orbit=False, on_ig=True))

# ---------------- build Orbit + Instagram blocks ----------------
TOPICS = ['Studies', 'Career', 'Nights out', 'Travel', 'Dating', 'Sport & health', 'Money', 'Politics & world', 'Family', 'Food', 'Home', 'Culture']
EMOJI = ['', '', '', '🇫🇷', '🇨🇦', '🇬🇧', '🇳🇱', '🇨🇭', '🎓', '🧗', '☕', '🎸']
orbit_nodes = []; place_ids = {}
for c, (city, a, b, typ) in CIRCLES.items():
    pid = uid('p', c); place_ids[c] = pid
    orbit_nodes.append({'id': pid, 'type': typ, 'name': c, 'parentId': 'me', 'emoji': '', 'color': '', 'notes': '', 'photo': '', 'createdAt': 1700000000000, 'path': []})
entities, igIndex, igFull, mx, briefs, origin = [], [], {}, {}, {}, {}
def kmonths(months): return sorted(months)
for p in people:
    ig = None
    if p['on_ig'] and not (p['cat'] == 'family' and rnd.random() < .3):
        mk = kmonths(p['months']); n = sum(p['months'].values())
        first = mdate(mk[0]) - datetime.timedelta(days=rnd.randint(0, 14)); last = min(TODAY, mdate(mk[-1]) + datetime.timedelta(days=rnd.randint(0, 13)))
        if mk[-1] == BUILT[:7]: last = TODAY - datetime.timedelta(days=rnd.randint(0, 20))
        mine = int(n * rnd.uniform(.38, .62))
        u = handle_of(p['name']); iid = uid('ig_', p['name'])
        l30 = sum(v for m, v in p['months'].items() if (TODAY - mdate(m)).days <= 30)
        p6 = sum(v for m, v in p['months'].items() if 30 < (TODAY - mdate(m)).days <= 210)
        days = sorted({(TODAY - (mdate(m) + datetime.timedelta(days=rnd.randint(-14, 14)))).days for m, v in p['months'].items() for _ in range(min(20, v // 8 + 1))} - {d for d in range(-40, 0)})
        days = [d for d in days if 0 <= d <= 400]
        il = round(min(10, max(1, p['close'] * rnd.uniform(.6, 1.1))), 1); tl = round(min(10, max(1, p['close'] * rnd.uniform(.5, 1.2))), 1)
        fade = round(rnd.uniform(.05, .75), 3) if l30 and p6 else None
        bd = f'{rnd.randint(1, 12):02d}-{rnd.randint(1, 28):02d}'
        recent = (TODAY - last).days
        rec = 10 if recent < 30 else 8 if recent < 90 else 6 if recent < 180 else 4 if recent < 365 else 2
        closeIG = round(max(1, min(10, .35 * il + .2 * tl + .25 * rec + .2 * min(10, 1 + 9 * min(1, (n / 3000) ** .5)))), 1)
        ig = {'id': iid, 'title': p['name'].split()[0] if rnd.random() < .5 else p['name'], 'u': u, 'ug': False, 'g': p['g'], 'city': p['city'], 'n': n, 'mine': mine,
              'first': first.isoformat(), 'last': last.isoformat(), 'calls': rnd.randint(0, 30) if n > 300 else 0, 'tl': tl, 'il': il, 'tl_now': tl if recent < 365 else None, 'il_now': il if recent < 365 else None,
              'rt_me': float(rnd.choice([60, 180, 300, 600, 1200])), 'rt_them': float(rnd.choice([60, 120, 300, 900, 2400])), 'init': round(rnd.uniform(.25, .75), 3), 'months': p['months'],
              'rel': REL_OF[p['cat']], 'sum': None, 'bday': bd if rnd.random() < .5 else None, 'tw': sorted(rnd.sample(YEARS[1:-1], rnd.randint(0, 3))) if rnd.random() < .5 else [],
              'iw': sorted(rnd.sample(YEARS[1:-1], rnd.randint(0, 2))) if rnd.random() < .4 else [], 'fade': fade,
              'why': rnd.sample(['days_active', 'gap', 'their_words', 'their_rt', 'my_rt', 'vol_ratio'], 2) if fade and fade > .3 else [],
              'talked': rnd.randint(0, 60), 'byme': rnd.randint(0, 20), 'l30': l30, 'p6': p6, 'close': closeIG, 'days': days, 'deep': None, 'voice': None}
        igIndex.append([iid, ig['title'], u, n, ig['last'], p['city'], ig['bday'], ig['first']])
        p['ig'] = ig
    orb = None
    if p['in_orbit']:
        oid = uid('o', p['name']); lc_days = rnd.randint(3, 400)
        orb = {'id': oid, 'circle': p['circle'], 'circleType': CIRCLES[p['circle']][3], 'category': p['cat'], 'closeness': p['close'],
               'cadence': rnd.choice([0, 0, 14, 30, 30, 60, 90]) if p['close'] >= 5 else rnd.choice([0, 0, 90]),
               'birthday': f'{rnd.randint(1996, 2004)}-{rnd.randint(1, 12):02d}-{rnd.randint(1, 28):02d}' if rnd.random() < .45 else None,
               'lastContact': ago(lc_days), 'notes': rnd.choice(['', '', '', 'Met at a friend\'s birthday.', 'Owes me a book.', 'Wants to visit in spring.', 'Great at climbing.']),
               'socials': {'instagram': p['ig']['u']} if p.get('ig') and rnd.random() < .7 else {}, 'role': None, 'education': None, 'description': None, 'pinned': None,
               'emoji': rnd.choice(EMOJI), 'color': '', 'created': ago(rnd.randint(30, 300))}
        orbit_nodes.append({'id': oid, 'type': 'person', 'name': p['name'], 'parentId': place_ids[p['circle']], 'emoji': orb['emoji'], 'notes': orb['notes'], 'photo': '',
                            'socials': orb['socials'], 'birthday': orb['birthday'] or '', 'category': p['cat'], 'closeness': p['close'], 'cadenceDays': orb['cadence'],
                            'lastContact': int(datetime.datetime.combine(TODAY - datetime.timedelta(days=lc_days), datetime.time(12)).timestamp() * 1000),
                            'introducedById': None, 'createdAt': 1700000000000, 'path': []})
    if not orb and not p.get('ig'): continue
    e = {'id': ('o_' + orb['id']) if orb else ('i_' + p['ig']['id']), 'name': p['name'], 'src': (['orbit'] if orb else []) + (['ig'] if p.get('ig') else []),
         'photo': None, 'circle': p['circle'], 'category': p['cat'], 'comm': None}
    if orb: e['orbit'] = orb
    if p.get('ig'):
        e['ig'] = p['ig']; igFull[p['ig']['id']] = p['ig']
        if orb: e['match'] = rnd.choices(['high', 'medium', 'low'], weights=[8, 2, 1])[0]
    p['e'] = e; entities.append(e)

# extra minor Instagram chats (only in the index, for the relink picker)
for _ in range(60):
    g = rnd.choice('FM'); nm = person_name(g); mo = rnd.choice(ALL_MONTHS)
    igIndex.append([uid('ig_', nm), nm.split()[0], handle_of(nm), rnd.randint(2, 39), mdate(mo).isoformat(), home_of(mo), None, mdate(mo).isoformat()])

# ---------------- per-chat metrics ----------------
ARCS = ['flash', 'burst then fade', 'on-off', 'slow burn', 'rise and fall', 'steady']
SNIPPETS = {
    'q': ['Are you around this weekend?', 'Did you ever finish that book?', 'How did the interview go?', 'When are you back in town?', 'Is the offer for Sunday still on?', 'Can you send me the photos from Saturday?'],
    't': ['Haha that was such a good night', 'I just landed, call you tomorrow', 'Ok deal, see you there', 'Honestly I miss our long walks', 'Sending you the link now', 'Big news, I got the flat!', 'You were right about that place'],
}
for p in people:
    ig = p.get('ig')
    if not ig or ig['n'] < 40: continue
    e = p['e']; mk = kmonths(p['months'])
    cnt = [[0, 0] for _ in range(NHY)]
    for m, v in p['months'].items():
        h = hy(mdate(m))
        if 0 <= h < NHY: cnt[h][0] += int(v * .5); cnt[h][1] += v - int(v * .5)
    cq = [0 if not (a + b) else round(10 * (.6 * min(1, math.log10(a + b + 1) / 3.3) + .25 * min(1, (a + b) / 400) + .15 * min(a, b) / max(a, b, 1)), 1) for a, b in cnt]
    iq = [round(rnd.uniform(.2, .8), 2) if a + b > 30 else None for a, b in cnt]
    rme = [round(rnd.uniform(2, 60), 1) if a + b > 30 else None for a, b in cnt]; rth = [round(rnd.uniform(2, 90), 1) if a + b > 30 else None for a, b in cnt]
    first = mdate(mk[0]); nm = (TODAY.year - first.year) * 12 + TODAY.month - first.month + 1
    mm_a = [0] * nm; mm_b = [0] * nm
    for m, v in p['months'].items():
        k = (int(m[:4]) - first.year) * 12 + int(m[5:]) - first.month
        if 0 <= k < nm: s = rnd.uniform(.35, .65); mm_a[k] = int(v * s); mm_b[k] = v - int(v * s)
    peak = rnd.choice([21, 22, 23, 9, 12, 18])
    hr = [int(max(0, 30 * math.exp(-((h - peak) % 24 if (h - peak) % 24 < 12 else (h - peak) % 24 - 24) ** 2 / 14) + rnd.uniform(0, 4))) for h in range(24)]
    tail_who = rnd.choices(['them', 'me'], weights=[3, 5])[0]
    last_d = ig['last']
    r2 = lambda a, b: [round(rnd.uniform(a, b), 3), round(rnd.uniform(a, b), 3)]
    m = {'cq': cq, 'iq': iq, 'rq': [rme, rth], 'rth': [round(rnd.uniform(3, 60), 1) for _ in range(4)], 'hr': hr, 'hm': hr[:], 'wd': [rnd.randint(5, 60) for _ in range(7)],
         'late': [round(rnd.uniform(0, .2), 3), round(rnd.uniform(0, .25), 3)], 'w': [round(rnd.uniform(3, 9), 1), round(rnd.uniform(3, 11), 1)], 'q': r2(.05, .25), 'lol': r2(.02, .3),
         'emo': r2(.05, .4), 'warm': r2(0, .08), 'sorry': r2(0, .03), 'thx': r2(0, .06), 'plan': r2(0, .06), 'voice': [rnd.randint(0, 80), rnd.randint(0, 80)], 'reel': [rnd.randint(0, 120), rnd.randint(0, 120)],
         'lang': rnd.choice(['fr', 'en', 'mix']), 'top': [[t, rnd.randint(5, 200)] for t in rnd.sample(TOPICS, 3)],
         'last': {'who': tail_who, 'd': last_d, 'q': rnd.random() < .4, 't': rnd.choice(SNIPPETS['t'])},
         'tail': {'who': tail_who, 'n': rnd.randint(1, 4), 'd': last_d, 'q': rnd.random() < .5, 't': rnd.choice(SNIPPETS['q'] + SNIPPETS['t'])},
         'unq': [rnd.randint(0, 15), rnd.randint(0, 10)], 'rev': [0, 0, 0], 'streak': rnd.randint(2, 40), 'bigday': [mdate(max(p['months'], key=p['months'].get)).isoformat(), rnd.randint(40, 400)],
         'sess': rnd.randint(10, 400), 'maxsess': rnd.randint(20, 300), 'first': {'who': rnd.choice(['me', 'them']), 'k': rnd.choice(['question', 'statement', 'short text', 'story reply', 'greeting only', 'reel or link']), 'd': ig['first']},
         'arc': rnd.choice(ARCS), 'span': len(months_between(mdate(mk[0]), mdate(mk[-1]))), 'active': len(mk)}
    g0 = rnd.randint(0, 5); a1 = rnd.randint(0, g0); m['rev'] = [g0, a1, g0 - a1]
    if len(mk) >= 6: m['mm'] = [first.strftime('%Y-%m'), mm_a, mm_b]
    if ig['l30'] + ig['p6'] >= 30:
        n0, n1 = ig['l30'] * 3, max(1, ig['p6'] // 2)
        m['tr'] = {'n': [n0, n1], 'share': [round(rnd.uniform(.2, .6), 2), round(rnd.uniform(.3, .6), 2)], 'rt': [round(rnd.uniform(2, 240), 1), round(rnd.uniform(2, 60), 1)], 'len': [round(rnd.uniform(2, 9), 1), round(rnd.uniform(3, 9), 1)]}
    mx[ig['id']] = m

# ---------------- deep reads, voice notes, briefs ----------------
close_ig = sorted([p for p in people if p.get('ig') and p['ig']['n'] >= 300], key=lambda p: -p['ig']['n'])
for p in close_ig[:6]:
    nm = p['name'].split()[0]; ig = p['ig']
    ig['deep'] = {'who': f'{nm} is part of your {p["circle"]} circle; you met in {ig["first"][:4]}.', 'label': REL_OF[p['cat']],
        'summary': f'The chat with {nm} starts with logistics and in-jokes, peaks during your time in {p["city"]}, and settles into long catch-ups once you move on. Both of you keep it going, though {nm} tends to restart it after long silences.',
        'phases': [{'from': ig['first'][:7], 'to': ig['last'][:7], 'name': 'Getting to know each other', 'what': 'Daily messages, plans most weekends.', 'who_invests_more': 'balanced'}],
        'turning_points': [{'date': ig['first'], 'what': 'First long late-night conversation', 'effect': 'The friendship gets closer', 'quote': ''}],
        'dynamics': {'who_chases': 'Balanced', 'power_balance_over_time': 'Even', 'conflict_style': 'Avoids conflict, jokes it away', 'humour': 'Running jokes', 'emotional_depth': 'Medium', 'recurring_themes': ['plans', 'work'], 'inside_jokes': ['the train story']},
        'status_now': f'{nm} is busy with work; you still talk every few weeks.', 'best_moments': [{'date': ig['first'], 'quote': '', 'why': 'The trip you both still talk about'}],
        'missed_opportunities': [f'You promised to visit {nm} and never set a date.'], 'life_facts': [f'{nm} lives in {p["city"]}'],
        'lesson': f'{nm} responds best to concrete plans, not open-ended "we should".', 'next_move': f'Propose a specific weekend to see {nm}.',
        'rating_they_like_me': {'peak': 8, 'now': 7, 'why': 'Reaches out after silences'}, 'rating_i_like_them': {'peak': 8, 'now': 7, 'why': 'You make time for them'}}
    ig['voice'] = {'n': rnd.randint(20, 200), 'mine': rnd.randint(10, 100), 'wm': round(rnd.uniform(20, 60), 1), 'wt': round(rnd.uniform(20, 60), 1), 'note': f'Voice notes with {nm} are where the longer stories and plans happen; text is mostly quick reactions.'}
for p in [p for p in people if p.get('ig') and p['ig']['n'] >= 40][:40]:
    nm = p['name'].split()[0]
    briefs[p['ig']['id']] = {'who': f'{nm}, from your {p["circle"]} circle.', 'vibe': rnd.choice(['Quick, teasing back-and-forth, mostly in the evening.', 'Long messages and voice notes; you both overshare.', 'Practical and friendly; plans, links and updates.']),
        'cares_about': rnd.sample(['climbing', 'their new job', 'travel', 'cooking', 'a side project', 'their sister', 'football', 'photography', 'moving flats', 'exams'], 3),
        'life_now': f'Last update {p["ig"]["last"][:7]}: settling into a new routine in {p["city"]}.', 'open_threads': [{'d': p['ig']['last'][:7], 't': 'You said you would send them the restaurant list.'}],
        'starters': [f'Hey {nm}! Did the move go ok?', f'{nm}, are you free for a call this week?'], 'watch_out': '', 'you_with_them': 'You answer fast but rarely ask about their life.', 'confidence': rnd.choice(['high', 'medium', 'low'])}
# origins and bridges
ig_people = [p for p in people if p.get('ig') and p['ig']['id'] in mx]
for p in ig_people:
    r = rnd.random()
    if r < .1:
        other = rnd.choice(ig_people)
        if other is not p: origin[p['ig']['id']] = {'k': 'person', 'via': other['ig']['id'], 'n': rnd.randint(2, 9)}; continue
    if r < .25: origin[p['ig']['id']] = {'k': 'group', 'via': rnd.choice(['Flatshare 🏠', 'Class of 2022', 'Sunday football', 'Climbing crew']), 'n': rnd.randint(2, 30)}; continue
    origin[p['ig']['id']] = {'k': 'direct', 'who': mx[p['ig']['id']]['first']['who'], 'how': mx[p['ig']['id']]['first']['k']}
bridge = {p['ig']['id']: round(rnd.uniform(.1, 1), 3) for p in rnd.sample(ig_people, min(12, len(ig_people)))}

# ---------------- edges and communities ----------------
edges, snip = [], {}
ents_by_circle = collections.defaultdict(list)
for e in entities: ents_by_circle[e['circle']].append(e)
for c, es in ents_by_circle.items():
    for i in range(len(es)):
        for j in range(i + 1, len(es)):
            if rnd.random() < .22: edges.append([es[i]['id'], es[j]['id'], rnd.randint(0, 12), rnd.randint(0, 5)])
for _ in range(25):
    a, b = rnd.sample(entities, 2); edges.append([a['id'], b['id'], rnd.randint(1, 4), 0])
for a, b, wm, wg in edges[:40]:
    if wm: snip[a + '|' + b] = [[ago(rnd.randint(30, 900)), 'Alex', rnd.choice(['Did you see what happened at the party?', 'You two should meet, honestly', 'Tell her I said hi'])]]
comm = []
for k, c in enumerate([c for c in CIRCLES if c != 'Family']):
    es = ents_by_circle.get(c, [])
    for e in es: e['comm'] = k
    comm.append({'c': k, 'size': len(es), 'city': CIRCLES[c][0], 'top': [e['name'] for e in es[:5]]})

# ---------------- self ----------------
def yseries(f): return [f(y) for y in YEARS]
sent = yseries(lambda y: rnd.randint(6000, 22000) if y > START else rnd.randint(500, 2000))
SELF = {'years': YEARS, 'sent': sent,
    'words': yseries(lambda y: round(rnd.uniform(4.2, 5.8), 2)), 'q': yseries(lambda y: round(rnd.uniform(.09, .16), 3)), 'lol': yseries(lambda y: round(rnd.uniform(.08, .2), 3)),
    'emo': yseries(lambda y: round(rnd.uniform(.1, .3), 3)), 'warm': yseries(lambda y: round(rnd.uniform(.01, .04), 3)), 'sorry': yseries(lambda y: round(rnd.uniform(.005, .02), 3)),
    'plan': yseries(lambda y: round(rnd.uniform(.01, .04), 3)), 'late': yseries(lambda y: round(rnd.uniform(.04, .14), 3)), 'voice': yseries(lambda y: rnd.randint(50, 900)),
    'reel': yseries(lambda y: round(min(.12, .005 * (y - START) ** 1.5), 3)), 'init': yseries(lambda y: round(rnd.uniform(.4, .58), 3)), 'rt': yseries(lambda y: float(rnd.randint(4, 14))),
    'unq': yseries(lambda y: rnd.randint(10, 90)), 'people': yseries(lambda y: rnd.randint(60, 180)), 'newp': yseries(lambda y: rnd.randint(20, 120)),
    'top5': yseries(lambda y: round(rnd.uniform(.2, .55), 3)), 'fr': yseries(lambda y: round(max(.1, min(.95, .9 - .12 * (y - START) + rnd.uniform(-.05, .05))), 3)),
    'hw': [[int(max(0, 600 * math.exp(-((h - 22) % 24 if (h - 22) % 24 < 12 else (h - 22) % 24 - 24) ** 2 / 20) + rnd.uniform(20, 120) * (1.2 if d >= 5 else 1))) for h in range(24)] for d in range(7)],
}
SELF['hwy'] = {str(y): [int(v * rnd.uniform(.8, 1.2) / 9) for v in SELF['hw'][3]] for y in YEARS}
d0 = datetime.date(START, 1, 1); nd = (TODAY - d0).days + 1
SELF['cal'] = {'start': d0.isoformat(), 'days': [(0 if rnd.random() < .08 else int(rnd.expovariate(1 / 45))) if d0 + datetime.timedelta(k) >= datetime.date(START, 2, 1) else 0 for k in range(nd)]}
WORDS = {2018: ['bac', 'lycée', 'révisions', 'soirée'], 2019: ['café', 'shift', 'billet', 'visa'], 2020: ['montréal', 'coloc', 'confinement', 'zoom'], 2021: ['partiel', 'hiver', 'asso', 'terrasse'],
         2022: ['diplôme', 'stage', 'déménagement', 'adieu'], 2023: ['london', 'tube', 'deadline', 'pub'], 2024: ['amsterdam', 'bike', 'thesis', 'canal'], 2025: ['study', 'group', 'borrel', 'rain'], 2026: ['zürich', 'onboarding', 'climbing', 'apéro']}
SELF['dist'] = {str(y): [[w, rnd.randint(12, 80)] for w in WORDS.get(y, ['new', 'year'])] for y in YEARS}
SELF['topicY'] = {t: yseries(lambda y: round(rnd.uniform(.002, .04), 4)) for t in TOPICS}
SELF['openers'] = [['question', 180, .93, .2], ['greeting only', 150, .91, .21], ['statement', 220, .9, .25], ['short text', 210, .86, .2], ['story reply', 50, .78, .18], ['reel or link', 40, .6, .2]]
SELF['revive'] = [['statement', 130, .93, .22], ['question', 150, .92, .37], ['story reply', 55, .77, .1], ['short text', 210, .75, .16], ['reel or link', 40, .35, .02]]
SELF['speed'] = [['< 2 min', 15000, .955], ['2–10 min', 11000, .93], ['10–60 min', 12000, .89], ['1–6 h', 8000, .86], ['6–24 h', 5000, .8], ['> 1 day', 3000, .77]]
SELF['intense'] = {m: [rnd.randint(8, 45), rnd.randint(0, 6)] for m in ALL_MONTHS}
def curve(h):
    return [round(math.exp(-k / h * .69), 3) for k in range(61)]
SELF['surv'] = {'All': {'n': 520, 's': curve(4)}, 'Women': {'n': 300, 's': curve(3)}, 'Men': {'n': 200, 's': curve(14)}, 'You wrote first': {'n': 260, 's': curve(3)}, 'They wrote first': {'n': 260, 's': curve(6)}}
SELF['home'] = {m: home_of(m) for m in ALL_MONTHS}

# ---------------- portrait, mirror, groups, timeline ----------------
PORTRAIT = {'headline': 'Demo profile: quick to connect, slower to follow through.',
    'summary': 'This is a fictional portrait that shows what the page looks like. In a real build it is written by reading a sample of your own messages and the yearly numbers above.',
    'traits': [{'name': 'Fast starter', 'what': 'Answers within minutes and opens lots of new conversations.', 'evidence': ['Mar 2021: a new chat a day during freshers week'], 'upside': 'People feel welcome quickly.', 'cost': 'Many chats stay shallow.'},
               {'name': 'Plans without dates', 'what': 'Says "we should" often, names a day rarely.', 'evidence': ['Jun 2023: "we should go hiking" with no follow-up'], 'upside': 'Keeps the door open.', 'cost': 'Plans rarely happen.'},
               {'name': 'Humour first', 'what': 'Jokes are the default reply, even to serious news.', 'evidence': ['Nov 2024: a meme in reply to bad news'], 'upside': 'Easy to be around.', 'cost': 'Can feel dismissive.'}],
    'by_context': {'Close friends': 'Relaxed and fast; long voice notes.', 'New people': 'Curious and quick to propose a coffee.', 'In conflict': 'Goes quiet for a few days, then comes back as if nothing happened.'},
    'evolution': [{'period': f'{a[:4]}', 'title': t, 'text': s} for a, b, c, t, s, mood in LIFE],
    'strengths': ['Replies quickly.', 'Keeps old friends in the loop.', 'Good at starting group plans.'],
    'blind_spots': ['Leaves questions unanswered.', 'Rarely suggests a date.', 'Sends reels instead of words.'],
    'playbook': [{'rule': 'Put a date in the message', 'why': 'Plans with a day attached happen far more often.', 'instead_of': 'We should get dinner soon!', 'try': 'Dinner Thursday at 8?'},
                 {'rule': 'Reopen with a question', 'why': 'Questions get replies 92% of the time after a long silence; reels get 35%.', 'instead_of': '[sends a reel]', 'try': 'How did the new job turn out?'}],
    'questions': ['Who would you call with good news?', 'Which friendship do you miss most?']}
MIRROR = {'most_repeated': 'Demo data: people most often say you are funny.', 'over_time': 'Fictional example of how the themes shift over the years.', 'total': 600,
    'themes': [{'name': n, 'valence': v, 'gist': g, 'quotes': [{'d': '2023-05', 'who': 'Demo friend', 'x': q}], 'c': {'n': c, 'y': [rnd.randint(0, c // 4) for _ in YEARS], 'g': {'F': c // 2, 'M': c // 3}}}
               for n, v, g, q, c in [('Funny', 'positive', 'Your humour is the thing people mention most.', 'you are actually so funny', 90), ('Hard to read', 'negative', 'People cannot always tell when you are serious.', 'are you joking or not?', 40),
                                     ('Reliable', 'positive', 'Friends count on you for logistics.', 'thank god you booked it', 35), ('Always late', 'negative', 'A running complaint.', 'late again??', 25)]],
    'self_themes': [{'name': 'Busy', 'valence': 'mixed', 'gist': 'You often describe yourself as swamped.', 'quotes': [{'d': '2025-02', 'x': 'sorry I am so busy this week'}], 'c': {'n': 50, 'y': [rnd.randint(0, 12) for _ in YEARS]}}],
    'gaps': ['You call yourself direct; others say they cannot read you.']}
GROUPS = {'groups': [{'title': t, 'what': w, 'members': 'Demo members', 'your_role': r, 'dynamics': 'Fictional example.', 'closest': [], 'status': s, 'takeaway': k}
                     for t, w, r, s, k in [('Flatshare 🏠', 'Your Montréal flatshare.', 'Organiser of dinners.', f'quiet since {TODAY.year - 3}', 'Plan a reunion call.'),
                                           ('Class of 2022', 'University class chat.', 'Lurker.', f'quiet since {TODAY.year - 2}', ''),
                                           ('Climbing crew', 'Weekly climbing in Zürich.', 'The one who books the slots.', 'alive', 'Keep it going.')]],
          'across': ['Fictional: in groups you organise; one to one you joke more.']}
TL = {'eras': [{'from': a, 'to': b, 'title': t, 'city': c, 'summary': s, 'people': [], 'mood': mood} for a, b, c, t, s, mood in LIFE],
      'months': [], 'guesses': [{'claim': 'You are happiest in the first months after a move.', 'evidence': 'Message volume and new contacts peak then.', 'conf': 'medium'}], 'unknowns': ['Anything that happens outside this app.']}

# ---------------- assemble ----------------
circles = collections.Counter(e['circle'] for e in entities)
VOICE = {'n': 4200, 'mine': 2100, 'minutes': 1400.0, 'kpis': [['35', 'words in your average voice note'], ['4.8', 'words in your average text']], 'sections': [{'title': 'About this demo', 'html': '<p>Voice-note summaries appear here in a real build.</p>'}]}
VER = {k: {'n': 1000, 'words': 5.0, 'one2': .3, 'q': .12, 'laugh': .1, 'swear': .02, 'warm': .02, 'emoji': .2, 'night': .1, 'i': .3, 'you': .25} for k in ('EN', 'FR', 'women', 'men', 'group')}
FADE = {'auc': .73, 'base': .19, 'n': 2000, 'cmp': {}, 'coef': {}}
data = {'built': BUILT, 'config': CONFIG, 'me': ME, 'entities': entities, 'edges': edges, 'snip': snip, 'circles': circles, 'comm': comm,
        'orbitGroups': [{'id': place_ids[c], 'name': c, 'type': CIRCLES[c][3], 'emoji': '', 'color': None} for c in CIRCLES],
        'tl': TL, 'bdayStats': {'my': ME['birthday'], 'recv_by_year': {str(y): rnd.randint(5, 40) for y in YEARS[1:]}, 'sent_by_year': {str(y): rnd.randint(5, 25) for y in YEARS[1:]}},
        'voice': VOICE, 'igIndex': igIndex, 'igFull': igFull, 'ver': VER, 'fadeModel': FADE,
        'orbitRaw': {'app': 'orbit', 'version': 4, 'userName': ME['name'], 'me': {'name': ME['name'], 'color': '', 'photo': ''}, 'nodes': orbit_nodes, 'tombstones': {}, 'exported': (TODAY - datetime.timedelta(days=5)).isoformat() + 'T12:00:00Z'},
        'mx': mx, 'self': SELF, 'origin': origin, 'bridge': bridge, 'briefs': briefs, 'portrait': PORTRAIT, 'mirror': MIRROR, 'groups': GROUPS}
if __name__ == '__main__':
    json.dump(data, open('demo_data.json', 'w'), ensure_ascii=False, default=str)
    print('entities', len(entities), 'orbit', sum(1 for e in entities if 'orbit' in e), 'ig', sum(1 for e in entities if 'ig' in e), 'mx', len(mx), 'edges', len(edges), 'briefs', len(briefs))
