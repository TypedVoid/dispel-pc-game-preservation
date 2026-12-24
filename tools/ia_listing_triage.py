#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ia_listing_triage.py — resumable full-listing triage of IA disc items via IA's server-side archive listing (download/<id>/<file>/ -> view_archive.php).

Unlike tools/ia_coverdisc_triage.py (ISO path table = folder names only), this greps EVERY file path inside each
ISO/BIN/IMG/ZIP/RAR/7Z, and flags large executables/archives by size and timestamp (the demo: ~349 MB, 2001-09).

  python ia_listing_triage.py build      # corpus: coverdiscs 2001-09..2004-06 + undated-with-year + Korean software
  python ia_listing_triage.py build2     # append demo/magazine discs outside the coverdiscs collection
  python ia_listing_triage.py run [N]    # worker A, corpus order (resumable; state output/ia_listing/state.json)
  python ia_listing_triage.py runrev     # optional worker B from the end (state_b.json); the two stop where they meet
  python ia_listing_triage.py report     # hits + size/date candidates from both states
Raw images IA cannot list (.bin/.mdf/.img/.nrg) end as 'fail' -> walk them with iso_tree_walk.py.
Stdlib only.
"""
import json, os, re, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'dispel-preservation/ia-listing-triage (lost-media research; 1 req/s)'}
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output', 'ia_listing'); os.makedirs(D, exist_ok=True)
CORPUS = os.path.join(D, 'corpus.json'); STATE = os.path.join(D, 'state.json')
PAT = re.compile(r'DISPEL|DROIYAN|MIRROR ?WAR|MIRRORWAR|E2 ?SOFT|E2_SOFT|ABALON|AVALON[ _-]?(?:ENT|STUDIO)|EXCALIBUG|디스펠|드로이얀|거울전쟁|이투소프트|E2 ?소프트|아발론|神鬼|封魔|ЧЕРНОКНИЖНИК|ДИСПЕЛ|CHERNOKNI[ZJ]', re.I)
EXT = re.compile(r'\.(iso|bin|img|mdf|nrg|zip|rar|7z)$', re.I)
BIGEXT = re.compile(r'\.(exe|zip|rar|7z|cab|bin)$', re.I)
ROW = re.compile(r'<tr><td>(?:<a href="[^"]*">)?([^<]+)(?:</a>)?<td>.*?<td>([^<]*)<td id="size">(\d*)</tr>')


def get(u, to=120, tries=3):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=to).read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):
                raise
            if i == tries - 1:
                raise
        except Exception:
            if i == tries - 1:
                raise
        time.sleep(10)


def search(q, fields=('identifier', 'title', 'date')):
    out = []; page = 1
    while True:
        u = 'https://archive.org/advancedsearch.php?' + urllib.parse.urlencode(
            [('q', q), ('rows', 1000), ('page', page), ('output', 'json'), ('sort[]', 'identifier asc')] + [('fl[]', f) for f in fields])
        docs = json.loads(get(u))['response']['docs']
        out += docs
        if len(docs) < 1000:
            return out
        page += 1; time.sleep(1)


def build():
    groups = [('w1', 'collection:coverdiscs AND date:[2001-09-01 TO 2002-06-30]'),
              ('w2', 'collection:coverdiscs AND date:[2002-07-01 TO 2004-06-30]')]
    corpus = []; seen = set()
    for tag, q in groups:
        for d in search(q):
            if d['identifier'] not in seen:
                seen.add(d['identifier']); corpus.append({'id': d['identifier'], 'title': d.get('title', ''), 'date': d.get('date', ''), 'g': tag})
    YR = re.compile(r'(?<!\d)(2001|2002|2003|2004)(?!\d)|(?<!\d)(01|02|03|04)[-_ ]?(0[1-9]|1[0-2])(?!\d)')
    for d in search('collection:coverdiscs AND NOT date:*'):
        t = '%s %s' % (d['identifier'], d.get('title', ''))
        if YR.search(t) and d['identifier'] not in seen:
            seen.add(d['identifier']); corpus.append({'id': d['identifier'], 'title': d.get('title', ''), 'date': '', 'g': 'undated'})
    for d in search('(language:kor OR language:korean OR language:Korean) AND mediatype:software'):
        dt = str(d.get('date', ''))[:4]
        t = '%s %s' % (d['identifier'], d.get('title', ''))
        if (dt and '1999' <= dt <= '2005') or re.search(r'부록|CD|cd|게임|game|2001|2002|2003', t):
            if d['identifier'] not in seen:
                seen.add(d['identifier']); corpus.append({'id': d['identifier'], 'title': d.get('title', ''), 'date': d.get('date', ''), 'g': 'kor'})
    json.dump(corpus, open(CORPUS, 'w', encoding='utf-8'), ensure_ascii=False)
    from collections import Counter
    print('corpus', len(corpus), Counter(c['g'] for c in corpus))


def build2():
    """Round 2: demo/magazine discs outside the coverdiscs collection (appended; existing state kept)."""
    corpus = json.load(open(CORPUS, encoding='utf-8')); seen = {c['id'] for c in corpus}; n0 = len(corpus)
    YR = re.compile(r'(?<!\d)(2001|2002|2003|2004)(?!\d)')
    qs = [('demo', 'mediatype:software AND NOT collection:coverdiscs AND (title:demo OR title:demos OR title:"demo disc" OR title:"demo cd") AND date:[2001-06-01 TO 2003-12-31]', False),
          ('cdbbs', 'collection:cdbbsarchive AND date:[2001-06-01 TO 2003-12-31]', False),
          ('cover', 'mediatype:software AND NOT collection:coverdiscs AND (title:(cover CD) OR title:(coverdisc) OR title:(cd-rom magazine) OR title:(bonus cd)) AND date:[2001-06-01 TO 2003-12-31]', False),
          ('mag', 'mediatype:software AND NOT collection:coverdiscs AND (title:"PC Gamer" OR title:"PC Zone" OR title:"PC Format" OR title:"GameStar" OR title:"PC Action" OR title:"Computer Bild" OR title:"Micromania" OR title:"PC Games")', True)]
    for tag, q, need_year in qs:
        for d in search(q):
            t = '%s %s %s' % (d['identifier'], d.get('title', ''), d.get('date', ''))
            if need_year and not YR.search(t):
                continue
            if d['identifier'] not in seen:
                seen.add(d['identifier']); corpus.append({'id': d['identifier'], 'title': d.get('title', ''), 'date': d.get('date', ''), 'g': tag})
    json.dump(corpus, open(CORPUS, 'w', encoding='utf-8'), ensure_ascii=False)
    from collections import Counter
    print('added', len(corpus) - n0, Counter(c['g'] for c in corpus[n0:]))


def save(state, path=None):
    path = path or STATE
    tmp = path + '.tmp'
    json.dump(state, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False)
    for i in range(20):  # Windows: the other worker may hold the file open for a moment
        try:
            os.replace(tmp, path); return
        except PermissionError:
            time.sleep(0.5)
    os.replace(tmp, path)


def load_other(path):
    try:
        return json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    except Exception:
        return {}


def listing(base):
    """[(name, date, size)] of one image or archive as the site lists it. The site's listing of a 7z file breaks off at the first large
    member, so a 7z file is asked for its own header instead (found 2026-12-24: whole series of cover discs had passed as archives without a disc)."""
    if base.lower().endswith('.7z'):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import ia_7z_members
        try:
            return [(n, d, s) for n, s, d in ia_7z_members.open_archive(base).members]
        except Exception:        # encrypted or damaged header: take what the site shows
            pass
    return [(n, ts, int(sz) if sz else 0) for n, ts, sz in ROW.findall(get(base + '/', to=180).decode('utf-8', 'replace'))]


def packed(fname, rows):
    """Disc images inside an archive: this sweep sees their names only, ia_packed_disc_read.py opens them."""
    return [n for n, _, sz in rows if sz > 12e6 and re.search(r'\.(iso|bin|img|mdf|nrg|cdi)$', n, re.I)][:40] if re.search(r'\.(zip|rar|7z)$', fname, re.I) else []


def probe(item):
    meta = json.loads(get('https://archive.org/metadata/' + urllib.parse.quote(item['id'])))
    files = [f for f in meta.get('files', []) if EXT.search(f.get('name', '')) and f.get('source') != 'derivative']
    files.sort(key=lambda f: -int(f.get('size', 0) or 0))
    res = {'files': [], 'hits': [], 'big': []}
    if not files:
        res['status'] = 'noimage'; return res
    if len(files) > 4:          # `rest` reads these; an item with this key is not finished
        res['left_out'] = [f['name'] for f in files[4:]]
    for f in files[:4]:
        u = 'https://archive.org/download/%s/%s' % (urllib.parse.quote(item['id']), urllib.parse.quote(f['name']))
        rec = {'name': f['name'][-80:]}
        try:
            rows = listing(u)
        except Exception as e:
            rec['err'] = str(e)[:60]; res['files'].append(rec); time.sleep(1); continue
        if not rows:  # IA's extractor failed (200 with an empty table) -> left for `zero` / iso_tree_walk
            rec['err'] = 'empty-listing'; res['files'].append(rec); time.sleep(1); continue
        rec['n'] = len(rows)
        yrs = sorted({ts[:4] for _, ts, _ in rows if ts[:4].isdigit()})
        rec['yrs'] = (yrs[0], yrs[-1]) if yrs else None
        if packed(f['name'], rows):
            rec['packed'] = packed(f['name'], rows)
        for name, ts, sz in rows:
            if PAT.search(name):
                res['hits'].append([f['name'][-60:], name, ts, sz])
            if sz >= 200_000_000 and BIGEXT.search(name):
                res['big'].append([f['name'][-60:], name, ts, sz])
        res['files'].append(rec)
        time.sleep(1)
    ok = any('n' in r for r in res['files'])
    res['status'] = ('HIT' if res['hits'] else 'listed') if ok else 'fail'
    return res


def run(limit):
    corpus = json.load(open(CORPUS, encoding='utf-8'))
    state = json.load(open(STATE, encoding='utf-8')) if os.path.exists(STATE) else {}
    todo = [c for c in corpus if c['id'] not in state or (state[c['id']].get('status') == 'fail' and state[c['id']].get('tries', 0) < 3)]
    print('corpus', len(corpus), 'done', len(state), 'todo', len(todo), flush=True)
    for k, c in enumerate(todo[:limit] if limit else todo, 1):
        sb = load_other(os.path.join(D, 'state_b.json'))
        if c['id'] in sb and sb[c['id']].get('status') != 'fail':
            print('MET worker B at', c['id'], flush=True)
            return
        try:
            r = probe(c)
        except Exception as e:
            r = {'status': 'fail', 'err': str(e)[:80]}
        r['tries'] = state.get(c['id'], {}).get('tries', 0) + 1
        r['g'] = c['g']
        state[c['id']] = r
        save(state)
        flag = ''
        if r.get('hits'):
            flag = ' *** HIT ' + json.dumps(r['hits'][:3], ensure_ascii=False)
        cand = [b for b in r.get('big', []) if 340_000_000 <= b[3] <= 372_000_000 or b[2][:7] in ('2001-09', '2001-10')]
        if cand:
            flag += ' ** SIZE/DATE ' + json.dumps(cand[:3], ensure_ascii=False)
        print('[%d/%d] %s %s %s%s' % (k, len(todo), c['g'], c['id'][:45], r['status'], flag), flush=True)
        time.sleep(1)


def runrev():
    """Second worker: walk the corpus from the end, own state file p19/state_b.json; stop where worker A's state begins."""
    sb_path = os.path.join(D, 'state_b.json')
    corpus = json.load(open(CORPUS, encoding='utf-8'))
    sb = json.load(open(sb_path, encoding='utf-8')) if os.path.exists(sb_path) else {}
    for k, c in enumerate(reversed(corpus), 1):
        if c['id'] in sb and sb[c['id']].get('status') != 'fail':
            continue
        sa = load_other(STATE)
        if c['id'] in sa:
            print('MET worker A at', c['id'], flush=True)
            return
        try:
            r = probe(c)
        except Exception as e:
            r = {'status': 'fail', 'err': str(e)[:80]}
        r['tries'] = sb.get(c['id'], {}).get('tries', 0) + 1
        r['g'] = c['g']
        sb[c['id']] = r
        save(sb, sb_path)
        flag = ''
        if r.get('hits'):
            flag = ' *** HIT ' + json.dumps(r['hits'][:3], ensure_ascii=False)
        cand = [b for b in r.get('big', []) if 340_000_000 <= b[3] <= 372_000_000 or b[2][:7] in ('2001-09', '2001-10')]
        if cand:
            flag += ' ** SIZE/DATE ' + json.dumps(cand[:3], ensure_ascii=False)
        print('[B %d/%d] %s %s %s%s' % (k, len(corpus), c['g'], c['id'][:45], r['status'], flag), flush=True)
        time.sleep(1)


def merged_state():
    """Worker A's state, overlaid with worker B's and with iso_tree_walk.py's raw/gz walks where those succeeded."""
    st = load_other(STATE)
    for name in ('state_b.json', 'state_raw.json', 'state_gz.json'):
        for i, v in load_other(os.path.join(D, name)).items():
            if i not in st or st[i].get('status') in ('fail', 'noimage') and v.get('status') not in ('fail', None):
                v.setdefault('g', st.get(i, {}).get('g'))
                st[i] = v
    return st


def scan_file(iid, fname, force_raw=False):
    """Read one disc image or archive: IA's server-side listing, or a full ISO9660/Joliet walk for raw images.
    IA answers 200 with an empty table when its extractor fails (e.g. a raw 2352-byte image named .iso) —
    an empty listing therefore falls back to the walk too."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import iso_tree_walk as tw
    rec = {'name': fname[-80:]}; hits = []; big = []
    base = 'https://archive.org/download/%s/%s' % (urllib.parse.quote(iid), urllib.parse.quote(fname))
    rows = None
    if not force_raw and re.search(r'\.(iso|zip|7z|rar)$', fname, re.I):
        try:
            rows = listing(base)
            if packed(fname, rows):
                rec['packed'] = packed(fname, rows)
            if not rows:
                rows = None; rec['err'] = 'empty-listing'
        except Exception as e:
            rec['err'] = str(e)[:60]
    if rows is None and re.search(r'\.(iso|bin|img|mdf|nrg)$', fname, re.I):
        try:
            t, err = tw.tree(base)
            if t is None:
                rec['err'] = err
            else:
                rows = t['entries']; rec.pop('err', None); rec['walk'] = True
        except Exception as e:
            rec['err'] = str(e)[:60]
    if rows is not None:
        rec['n'] = len(rows)
        for n, ts, sz in rows:
            if PAT.search(n):
                hits.append([fname[-60:], n, ts, sz])
            if sz >= 200_000_000 and BIGEXT.search(n):
                big.append([fname[-60:], n, ts, sz])
    return rec, hits, big


def rest(k, n):
    """Second pass for items the first pass capped (it read only the 3-4 largest images per item): read every other image.
    Split across n workers (k = 0..n-1), state output/ia_listing/state_rest_<k>.json."""
    st = merged_state()
    cand = sorted(i for i, v in st.items() if len(v.get('files', [])) >= 3)
    mine = [i for j, i in enumerate(cand) if j % n == k]
    path = os.path.join(D, 'state_rest_%d.json' % k)
    done = load_other(path)
    print('capped items', len(cand), 'this worker', len(mine), 'done', len(done), flush=True)
    for c, iid in enumerate(mine, 1):
        if iid in done and done[iid].get('status') != 'fail':
            continue
        probed = {r.get('name') for r in st[iid].get('files', [])}
        res = {'files': [], 'hits': [], 'big': [], 'g': st[iid].get('g')}
        try:
            meta = json.loads(get('https://archive.org/metadata/' + urllib.parse.quote(iid)))
            files = [f['name'] for f in meta.get('files', []) if EXT.search(f.get('name', '')) and f.get('source') != 'derivative']
            todo = [f for f in files if f[-80:] not in probed]
            res['total'] = len(files)
            for f in todo:
                rec, h, b = scan_file(iid, f)
                res['files'].append(rec); res['hits'] += h; res['big'] += b
                time.sleep(1)
            ok = all('n' in r for r in res['files'])
            res['status'] = 'HIT' if res['hits'] else ('complete' if ok else 'partial')
        except Exception as e:
            res['status'] = 'fail'; res['err'] = str(e)[:80]
        done[iid] = res
        save(done, path)
        cand_big = [b for b in res['big'] if 340_000_000 <= b[3] <= 372_000_000 or str(b[2])[:7] in ('2001-09', '2001-10')]
        flag = (' *** HIT ' + json.dumps(res['hits'][:3], ensure_ascii=False)) if res['hits'] else ''
        if cand_big:
            flag += ' ** SIZE/DATE ' + json.dumps(cand_big[:3], ensure_ascii=False)
        print('[rest%d %d/%d] %s +%d files %s%s' % (k, c, len(mine), iid[:45], len(res['files']), res['status'], flag), flush=True)
        time.sleep(1)


def zero(extra_states=()):
    """Re-read every file whose IA listing came back empty (n == 0) with the direct ISO9660/Joliet walk.
    State output/ia_listing/state_zero.json, keyed '<item>|<file>'."""
    names = ['state.json', 'state_b.json', 'state_rest_0.json', 'state_rest_1.json']
    todo = []
    for p in [os.path.join(D, n) for n in names] + list(extra_states):
        for iid, v in load_other(p).items():
            for r in v.get('files', []):
                if r.get('n') == 0 or r.get('err') == 'empty-listing':
                    todo.append((iid, r['name'], v.get('g')))
    todo = list(dict.fromkeys(todo))
    path = os.path.join(D, 'state_zero.json'); done = load_other(path)
    print('empty listings', len(todo), 'done', len(done), flush=True)
    for k, (iid, name, g) in enumerate(todo, 1):
        key = iid + '|' + name
        if key in done and 'n' in done[key]['rec']:
            continue
        try:
            meta = json.loads(get('https://archive.org/metadata/' + urllib.parse.quote(iid)))
            full = [f['name'] for f in meta.get('files', []) if f['name'][-80:] == name]
            rec, h, b = scan_file(iid, full[0] if full else name, force_raw=True)
        except Exception as e:
            rec, h, b = {'name': name, 'err': str(e)[:60]}, [], []
        done[key] = {'rec': rec, 'hits': h, 'big': b, 'g': g}
        save(done, path)
        cand = [x for x in b if 340_000_000 <= x[3] <= 372_000_000 or str(x[2])[:7] in ('2001-09', '2001-10')]
        flag = (' *** HIT ' + json.dumps(h[:3], ensure_ascii=False)) if h else ''
        if cand:
            flag += ' ** SIZE/DATE ' + json.dumps(cand[:3], ensure_ascii=False)
        print('[zero %d/%d] %s | %s n=%s err=%s%s' % (k, len(todo), iid[:40], name[-40:], rec.get('n'), rec.get('err'), flag), flush=True)
        time.sleep(1)


OUT_OF_SCOPE = re.compile(r'mac(addict|format|world|home|life|_|-)|\bpcm-|pc-master|gamecube|xbox|ps2|psp|psx|socom|sced|slus|dengeki|'
                          r'peach|pickles|dvjp|dpnp|dolls|future-music', re.I)


def unread_files(extra_states=()):
    """Every disc image no pass has read yet: the first pass marked an item 'listed' as soon as ANY file listed
    (often a tiny `_dic-files.zip` beside an unlistable .bin), so its main image was never walked."""
    read, unread = set(), {}

    def take(iid, recs):
        for r in recs:
            k = (iid, r.get('name'))
            if r.get('n'):
                read.add(k); unread.pop(k, None)
            elif k not in read:
                unread[k] = r.get('err')
    for name in ('state.json', 'state_b.json', 'state_raw.json', 'state_rest_0.json', 'state_rest_1.json'):
        for iid, v in load_other(os.path.join(D, name)).items():
            take(iid, v.get('files', []))
    for p in [os.path.join(D, 'state_zero.json')] + sorted(
            os.path.join(D, f) for f in os.listdir(D) if f.startswith('state_unread_')):
        for key, v in load_other(p).items():
            take(key.split('|')[0], [v['rec']])
    for p in extra_states:
        for iid, v in load_other(p).items():
            take(iid, v.get('files', []))
    return sorted(k for k in unread if re.search(r'\.(bin|img|mdf|nrg|iso)$', str(k[1]), re.I)
                  and not OUT_OF_SCOPE.search(k[0] + ' ' + str(k[1])))


def unread(k, n, extra_states=()):
    todo = [x for j, x in enumerate(unread_files(extra_states)) if j % n == k]
    path = os.path.join(D, 'state_unread_%d.json' % k); done = load_other(path)
    print('unread disc images for this worker', len(todo), flush=True)
    meta_cache = {}
    for c, (iid, name) in enumerate(todo, 1):
        key = iid + '|' + name
        if key in done and done[key]['rec'].get('n'):
            continue
        try:
            if iid not in meta_cache:
                meta_cache.clear()
                meta_cache[iid] = json.loads(get('https://archive.org/metadata/' + urllib.parse.quote(iid)))
            full = [f['name'] for f in meta_cache[iid].get('files', []) if f['name'][-80:] == name]
            rec, h, b = scan_file(iid, full[0] if full else name, force_raw=True)
        except Exception as e:
            rec, h, b = {'name': name, 'err': str(e)[:60]}, [], []
        done[key] = {'rec': rec, 'hits': h, 'big': b}
        save(done, path)
        cand = [x for x in b if 340_000_000 <= x[3] <= 372_000_000 or str(x[2])[:7] in ('2001-09', '2001-10')]
        flag = (' *** HIT ' + json.dumps(h[:3], ensure_ascii=False)) if h else ''
        if cand:
            flag += ' ** SIZE/DATE ' + json.dumps(cand[:3], ensure_ascii=False)
        print('[unread%d %d/%d] %s | %s n=%s err=%s%s' % (k, c, len(todo), iid[:40], name[-40:], rec.get('n'), rec.get('err'), flag), flush=True)
        time.sleep(1)


def report():
    from collections import Counter
    state = json.load(open(STATE, encoding='utf-8'))
    sb_path = os.path.join(D, 'state_b.json')
    if os.path.exists(sb_path):
        for i, v in json.load(open(sb_path, encoding='utf-8')).items():
            if i not in state or state[i].get('status') == 'fail':
                state[i] = v
    for extra in ('state_raw.json', 'state_gz.json'):  # written by iso_tree_walk.py
        p = os.path.join(D, extra)
        if os.path.exists(p):
            for i, v in json.load(open(p, encoding='utf-8')).items():
                if v.get('status') != 'fail' or state.get(i, {}).get('status') == 'fail':
                    v.setdefault('g', state.get(i, {}).get('g'))
                    state[i] = v
    print(Counter((v.get('g'), v.get('status')) for v in state.values()))
    for i, v in state.items():
        if v.get('hits'):
            print('HIT', i, v['hits'][:6])
    for i, v in state.items():
        for b in v.get('big', []):
            if 340_000_000 <= b[3] <= 372_000_000 or b[2][:7] in ('2001-09', '2001-10'):
                print('BIG', i, b)
    inside = sum(len(r.get('packed') or []) for v in state.values() for r in v.get('files', []) if isinstance(r, dict))
    if inside:
        print('disc images inside archives, seen by name only: %d -> open them with ia_packed_disc_read.py' % inside)
    # second passes: remaining images of capped items, and files whose IA listing came back empty
    for name in ('state_rest_0.json', 'state_rest_1.json', 'state_zero.json'):
        extra = load_other(os.path.join(D, name))
        bad = 0
        for key, v in extra.items():
            for h in v.get('hits', []):
                print('HIT[%s]' % name, key, h)
            for b in v.get('big', []):
                if 340_000_000 <= b[3] <= 372_000_000 or str(b[2])[:7] in ('2001-09', '2001-10'):
                    print('BIG[%s]' % name, key, b)
            recs = v.get('files', []) or ([v['rec']] if 'rec' in v else [])
            bad += sum(1 for r in recs if not r.get('n'))
        if extra:
            print(name, 'entries', len(extra), 'files without a listing', bad)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'report'
    if cmd == 'build':
        build()
    elif cmd == 'build2':
        build2()
    elif cmd == 'run':
        run(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    elif cmd == 'runrev':
        runrev()
    elif cmd == 'zero':
        zero(sys.argv[2:])
    elif cmd == 'unread':  # unread <k> <n> [extra state files]
        unread(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:])
    elif cmd == 'rest':
        rest(int(sys.argv[2]) if len(sys.argv) > 2 else 0, int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    else:
        report()
