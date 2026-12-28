#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""iso_tree_walk.py — full ISO9660/Joliet tree walk over HTTP Range for raw disc images IA cannot list (.bin/.mdf/.img/.nrg,
PowerISO "DAA" images, which people upload with the name .iso, and UltraISO's packed .isz).

Reads the first --mb MB, detects sector geometry (2048/2352/2448/2336/2340/2368, data offset up to 1 MB),
prefers the Joliet tree (long names), walks every directory (extents outside the buffer fetched by Range,
capped), and greps every path + flags big exe/zip by size/date like p19_ia_listing.py.

  python iso_tree_walk.py run          # walk every item ia_listing_triage.py left as 'fail' -> output/ia_listing/state_raw.json
  python iso_tree_walk.py one <url>    # print the tree of one image (http(s) URL of a .bin/.mdf/.img/.nrg/.iso)
  python iso_tree_walk.py gz <url>     # same for a compressed .iso.gz / .iso.xz, streaming only its start
A raw image that begins with music (a game with CD audio, a CD Extra) is searched for its data track (added 2026-12-27).
Stdlib only. Extends iso_dir_probe.py (path table only) to every file name, with Joliet long names.
"""
import bz2, json, os, re, struct, sys, time, urllib.parse, urllib.request, zlib
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'dispel-preservation/raw-tree-probe (lost-media research; 1 req/s)'}
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output', 'ia_listing'); os.makedirs(D, exist_ok=True)
RAW = os.path.join(D, 'state_raw.json')
# A disc without Joliet keeps its names in the local 8-bit code page, and walk() reads them as Latin-1: 디스펠 is then µð½ºÆç.
LOCAL = (('디스펠', 'cp949'), ('콜로세움', 'cp949'), ('이투소프트', 'cp949'), ('드로이얀', 'cp949'), ('거울전쟁', 'cp949'), ('神鬼', 'gb18030'), ('封魔', 'gb18030'),
         ('神鬼', 'big5'), ('封魔', 'big5'), ('Чернокнижник', 'cp1251'), ('Чернокнижник', 'cp866'))
PAT = re.compile(r'DISPEL|DROIYAN|MIRROR ?WAR|MIRRORWAR|E2 ?SOFT|E2_SOFT|ABALON(?!E)|EXCALIBUG|디스펠|드로이얀|거울전쟁|이투소프트|神鬼|封魔|'
                 + '|'.join(re.escape(w.encode(cp).decode('latin-1')) for w, cp in LOCAL), re.I)
BIGEXT = re.compile(r'\.(exe|zip|rar|7z|cab|bin)$', re.I)
RAWEXT = re.compile(r'\.(bin|mdf|img|nrg|iso)$', re.I)
MB = 16


_HOSTS = {}


def storage_url(url):
    """archive.org/download/<item>/<file> sometimes answers 500 to Range requests while the item's storage host
    (from the metadata API: d1 + dir) serves them fine."""
    m = re.match(r'https://archive\.org/download/([^/]+)/(.+)$', url)
    if not m:
        return None
    if m.group(1) not in _HOSTS:
        meta = json.loads(urllib.request.urlopen(urllib.request.Request(
            'https://archive.org/metadata/' + m.group(1), headers=UA), timeout=60).read())
        _HOSTS[m.group(1)] = (meta.get('d1') or meta.get('server'), meta.get('dir'))
    host, d = _HOSTS[m.group(1)]
    return 'https://%s%s/%s' % (host, d, m.group(2)) if host and d else None


def rng(url, start, n):
    for i in range(3):
        req = urllib.request.Request(url, headers=dict(UA, Range='bytes=%d-%d' % (start, start + n - 1)))
        try:
            return urllib.request.urlopen(req, timeout=90).read(n)
        except urllib.error.HTTPError as e:
            alt = storage_url(url) if e.code == 500 else None
            if alt:
                url = alt; continue
            if i == 2:
                raise
            time.sleep(8)
        except Exception:
            if i == 2:
                raise
            time.sleep(8)


def geometry(buf):
    """Return (sector_size, base, hdr): user data of logical sector k starts at base + k*sector_size + hdr."""
    for m in re.finditer(b'CD001', buf):
        vd = m.start()
        for ss, hdrs in ((2048, (0,)), (2352, (16, 24)), (2448, (16, 24)), (2336, (8, 0)), (2340, (4, 12)), (2368, (16, 24))):
            for hdr in hdrs:
                base = vd - 16 * ss - hdr
                if not (0 <= base <= 1_100_000):
                    continue
                nxt = base + 17 * ss + hdr
                if nxt + 6 <= len(buf) and buf[nxt + 1:nxt + 6] == b'CD001':
                    return ss, base, hdr
    return None


def data_track(url):
    """(sector size, base, hdr, first sector) of the data track in a raw image that begins with music, or None. Sectors carry their own address."""
    def at(start, n):
        return rng(url, start, n)

    def syncs(b):
        return [m.start() for m in re.finditer(re.escape(b'\0' + b'\xff' * 10 + b'\0'), b)]
    with urllib.request.urlopen(urllib.request.Request(url, headers=dict(UA, Range='bytes=0-0')), timeout=90) as r:
        size, url = int(r.headers.get('Content-Range', '/0').rsplit('/', 1)[-1]), r.geturl()
    step, hit = max(size // 48, 1 << 20), None
    for start in range(0, size - 40000, step):
        found = syncs(at(start, 32768))
        if found:
            hit = start + found[0]; break
    if hit is None:
        return None
    ss = min([b - a for a, b in zip(found, found[1:])] or [2352])
    if ss not in (2352, 2448):
        return None
    base, lo = hit % ss, max(0, hit - step) // ss
    hi = (hit - base) // ss
    while hi - lo > 1:                                   # music before, data after: halve the distance
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if syncs(at(base + mid * ss, 16)) == [0] else (mid, hi)
    head = at(base + hi * ss, 16)
    m, s, f = ((x >> 4) * 10 + (x & 15) for x in head[12:15])
    first = (m * 60 + s) * 75 + f - 150
    return ss, base + (hi - first) * ss, 24 if head[15] == 2 else 16, first


class Daa:
    """PowerISO image (magic "DAA", usually uploaded with the name .iso): the disc is cut into chunks packed with raw
    deflate, and a table of their packed sizes stands before the data - so any part can be read by Range requests."""

    def __init__(self, url, head):
        so, ver, do, _, _, self.chunk, self.iso, _ = struct.unpack('<6I2Q', head[16:56])
        if ver != 0x100:
            raise ValueError('daa-version-%x' % ver)
        t = head[so:do] if len(head) >= do else rng(url, so, do - so)
        self.url, self.pos, p = url, [], do
        for i in range(0, len(t) - 2, 3):
            n = t[i] << 16 | t[i + 2] << 8 | t[i + 1]  # yes: high, low, middle byte
            self.pos.append((p, n)); p += n

    def read(self, start, n):
        a, b = start // self.chunk, min((start + n - 1) // self.chunk, len(self.pos) - 1)
        if a > b:
            return b''
        p0 = self.pos[a][0]
        raw = rng(self.url, p0, sum(self.pos[b]) - p0)
        out = b''.join(zlib.decompress(raw[p - p0:p - p0 + k], -15) for p, k in self.pos[a:b + 1])
        return out[start - a * self.chunk:][:n]


class Isz:
    """UltraISO image (magic "IsZ!"): chunks packed with zlib or bzip2, stored as they are, or left out because they are all
    zero. The table of their sizes and kinds is masked with the inverted magic."""

    def __init__(self, url, head):
        _, _, _, _, _, _, locked, _, count, self.chunk, w, _, po, _, do, _ = struct.unpack('<4s2BIHIBQ2I2B3IB', head[:48])
        if locked or not po or not 2 <= w <= 4:
            raise ValueError('isz-locked-or-unknown')
        t = head[po:po + count * w] if len(head) >= po + count * w else rng(url, po, count * w)
        key = bytes(255 - c for c in b'IsZ!')
        t = bytes(c ^ key[i & 3] for i, c in enumerate(t))
        self.url, self.pos, p = url, [], do
        for i in range(0, len(t) - w + 1, w):
            v = int.from_bytes(t[i:i + w], 'little'); kind, n = v >> (8 * w - 2), v & ((1 << (8 * w - 2)) - 1)
            self.pos.append((p, n, kind)); p += n if kind else 0

    def read(self, start, n):
        a, b = start // self.chunk, min((start + n - 1) // self.chunk, len(self.pos) - 1)
        if a > b:
            return b''
        p0, (pe, ne, ke) = self.pos[a][0], self.pos[b]
        raw, out = (rng(self.url, p0, pe + (ne if ke else 0) - p0) if pe + (ne if ke else 0) > p0 else b''), []
        for p, k, kind in self.pos[a:b + 1]:
            d = raw[p - p0:p - p0 + k]
            out.append(bytes(k) if kind == 0 else d if kind == 1 else zlib.decompress(d) if kind == 2 else bz2.decompress(b'BZh' + d[3:]))
        return b''.join(out)[start - a * self.chunk:][:n]


def fetch(url, start, n):
    return url.read(start, n) if isinstance(url, (Daa, Isz)) else rng(url, start, n)


class Disc:
    def __init__(self, url, buf, ss, base, hdr):
        self.url, self.buf, self.ss, self.base, self.hdr, self.extra = url, buf, ss, base, hdr, 0
        self.segs = []  # (start, bytes) ranges prefetched from the path table
        self.lost = []  # directories that lie beyond the end of the image

    def _seg(self, start, end):
        for s0, data in self.segs:
            if s0 <= start and end <= s0 + len(data):
                return data[start - s0:end - s0]
        return None

    def read(self, lba, nbytes):
        nsec = max(1, (nbytes + 2047) // 2048)
        start = self.base + lba * self.ss
        end = start + nsec * self.ss
        seg = None if end <= len(self.buf) else self._seg(start, end)
        if end <= len(self.buf):
            raw = self.buf[start:end]
        elif seg is not None:
            raw = seg
        else:
            if self.extra >= 400:
                raise RuntimeError('extra-cap')
            self.extra += 1
            raw = fetch(self.url, start, nsec * self.ss)
            time.sleep(0.3)
        if self.ss == 2048:
            return raw[:nbytes]
        out = b''.join(raw[i * self.ss + self.hdr:i * self.ss + self.hdr + 2048] for i in range(nsec))
        return out[:nbytes]


def walk(disc, root_rec, joliet, limit=60000):
    out = []; stack = [('', root_rec)]; seen = set()
    while stack and len(out) < limit:
        path, rec = stack.pop()
        lba = int.from_bytes(rec[2:6], 'little'); size = int.from_bytes(rec[10:14], 'little')
        if lba in seen or size > 4_000_000:
            continue
        seen.add(lba)
        try:
            data = disc.read(lba, size)
        except OSError as e:
            if '416' not in str(e):
                raise
            disc.lost.append(path)  # this directory lies beyond the end of a cut-off image: name it, read the others
            continue
        j = 0
        while j < len(data):
            L = data[j]
            if L == 0:
                j = ((j // 2048) + 1) * 2048; continue
            r = data[j:j + L]
            if len(r) < 34:
                break
            nl = r[32]; nm = r[33:33 + nl]
            flags = r[25]
            if nm not in (b'\x00', b'\x01'):
                name = nm.decode('utf-16-be', 'replace') if joliet else nm.decode('latin-1', 'replace')
                name = name.split(';')[0]
                y, mo, dd, hh, mi = r[18], r[19], r[20], r[21], r[22]
                ts = '%04d-%02d-%02d %02d:%02d' % (1900 + y, mo, dd, hh, mi) if mo else ''
                full = path + '/' + name if path else name
                if flags & 2:
                    stack.append((full, r))
                    out.append((full + '/', ts, 0))
                else:
                    out.append((full, ts, int.from_bytes(r[10:14], 'little')))
            j += L
    return out


def prefetch(disc, vd, sectors_per_dir=4, gap=256 * 1024, max_seg=4 << 20, budget=48 << 20):
    """DVDs scatter directories over gigabytes: read the path table (every directory's LBA) and fetch the
    directory sectors in a few merged Range requests instead of one request per directory."""
    size = int.from_bytes(vd[132:136], 'little'); lba = int.from_bytes(vd[140:144], 'little')
    if not size or size > 8_000_000:
        return 0
    pt = disc.read(lba, size)
    lbas, i = [], 0
    while i + 8 <= len(pt):
        ln = pt[i]
        if ln == 0:
            break
        lbas.append(int.from_bytes(pt[i + 2:i + 6], 'little'))
        i += 8 + ln + (ln & 1)
    spans = sorted((disc.base + x * disc.ss, disc.base + (x + sectors_per_dir) * disc.ss) for x in set(lbas))
    spans = [s for s in spans if s[1] > len(disc.buf)]
    merged = []
    for a, b in spans:
        if merged and a - merged[-1][1] <= gap and b - merged[-1][0] <= max_seg:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    used = 0
    for a, b in merged:
        if used + (b - a) > budget:
            break
        disc.segs.append((a, fetch(disc.url, a, b - a))); used += b - a
        time.sleep(0.2)
    return len(merged)


def tree(url):
    buf = rng(url, 0, MB * 1024 * 1024)
    if len(buf) < 65536:  # short read (connection dropped): one retry
        time.sleep(5); buf = rng(url, 0, MB * 1024 * 1024)
    if buf[:4] in (b'DAA\0', b'IsZ!'):
        try:
            url = (Daa if buf[:3] == b'DAA' else Isz)(url, buf); buf = url.read(0, int(MB * 1024 * 1024))
        except (ValueError, OSError, zlib.error) as e:
            return None, str(e)
    g, first = geometry(buf), 0
    if not g and isinstance(url, str) and RAWEXT.search(url):
        *g, first = data_track(url) or (None,)
    if not g:
        return None, 'no-iso9660'
    disc = Disc(url, buf, *g)
    pvd = root = None; jol = None
    for k in range(first + 16 - 2 * bool(first), first + 40):
        vd = disc.read(k, 2048)
        if vd[1:6] != b'CD001':
            if first and pvd is None and k < first + 20:
                continue                                 # the track's own start may lie a sector or two off
            break
        if vd[0] == 1 and pvd is None:
            pvd = vd
        elif vd[0] == 2 and vd[88:91] in (b'%/@', b'%/C', b'%/E'):
            jol = vd
        elif vd[0] == 255:
            break
    if pvd is None and jol is None:
        return None, 'no-pvd'
    entries, err, use, lost = [], None, None, []
    for vd in (jol, pvd):  # long names first; an image cut off at the end may have lost that tree and still hold the one with DOS names
        if vd is None or (entries and not lost):
            continue
        disc.extra, disc.lost = 0, []
        try:
            prefetch(disc, vd)
        except Exception:
            pass  # the walk still fetches what it misses, one directory at a time
        try:
            found = walk(disc, vd[156:190], joliet=vd is jol)
        except (RuntimeError, OSError) as e:
            err = str(e) or type(e).__name__; continue
        if len(found) > len(entries):
            entries, use, lost = found, vd, disc.lost
    if not entries and err:
        return None, err
    return {'geom': g, 'joliet': use is jol, 'extra': disc.extra, 'entries': entries, 'lost': lost}, None


def gz_tree(url, limit=48 * 1024 * 1024):
    """Decompress the first `limit` bytes of a .iso.gz/.iso.xz and walk what lies inside (directories beyond are counted)."""
    import lzma, zlib
    resp = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120)
    dec = zlib.decompressobj(16 + zlib.MAX_WBITS) if url.endswith('.gz') else lzma.LZMADecompressor()
    out = bytearray()
    while len(out) < limit:
        chunk = resp.read(256 * 1024)
        if not chunk:
            break
        out += dec.decompress(chunk)
    resp.close()
    buf = bytes(out[:limit]); g = geometry(buf)
    if not g:
        return None, 'no-iso9660'

    class BufDisc(Disc):
        def read(self, lba, nbytes):
            if self.base + lba * self.ss + nbytes > len(self.buf):
                self.extra += 1
                return b''
            return Disc.read(self, lba, nbytes)
    disc = BufDisc(url, buf, *g)
    pvd = jol = None
    for k in range(16, 40):
        vd = disc.read(k, 2048)
        if vd[1:6] != b'CD001':
            break
        if vd[0] == 1 and pvd is None:
            pvd = vd
        elif vd[0] == 2 and vd[88:91] in (b'%/@', b'%/C', b'%/E'):
            jol = vd
    use = jol or pvd
    if use is None:
        return None, 'no-pvd'
    return {'geom': g, 'joliet': use is jol, 'extra': disc.extra, 'entries': walk(disc, use[156:190], joliet=use is jol)}, None


def run():
    st = {}
    for p in [os.path.join(D, 'state.json'), os.path.join(D, 'state_b.json')]:
        if os.path.exists(p):
            for i, v in json.load(open(p, encoding='utf-8')).items():
                if i not in st or st[i].get('status') == 'fail':
                    st[i] = v
    raw = json.load(open(RAW, encoding='utf-8')) if os.path.exists(RAW) else {}
    todo = [i for i, v in st.items() if v.get('status') == 'fail' and i not in raw]
    print('fail items', sum(1 for v in st.values() if v.get('status') == 'fail'), 'todo', len(todo), flush=True)
    for k, iid in enumerate(todo, 1):
        res = {'files': [], 'hits': [], 'big': [], 'g': st[iid].get('g')}
        try:
            meta = json.loads(urllib.request.urlopen(urllib.request.Request('https://archive.org/metadata/' + urllib.parse.quote(iid), headers=UA), timeout=60).read())
            files = [f for f in meta.get('files', []) if RAWEXT.search(f.get('name', '')) and f.get('source') != 'derivative']
            files.sort(key=lambda f: -int(f.get('size', 0) or 0))
            if len(files) > 3:          # the largest three show what kind of item it is; say what is left unread
                res['left_out'] = [f['name'] for f in files[3:]]
                print('  ! %s: %d of %d images left out' % (iid[:45], len(files) - 3, len(files)), flush=True)
            for f in files[:3]:
                url = 'https://archive.org/download/%s/%s' % (urllib.parse.quote(iid), urllib.parse.quote(f['name']))
                rec = {'name': f['name'][-80:]}
                try:
                    t, err = tree(url)
                except Exception as e:
                    t, err = None, str(e)[:60]
                if t is None:
                    rec['err'] = err
                else:
                    rec.update(n=len(t['entries']), joliet=t['joliet'], extra=t['extra'], geom=t['geom'])
                    for name, ts, sz in t['entries']:
                        if PAT.search(name):
                            res['hits'].append([f['name'][-60:], name, ts, sz])
                        if sz >= 200_000_000 and BIGEXT.search(name):
                            res['big'].append([f['name'][-60:], name, ts, sz])
                res['files'].append(rec)
                time.sleep(1)
            ok = any('n' in r for r in res['files'])
            res['status'] = ('HIT' if res['hits'] else 'walked') if ok else ('noimage' if not files else 'fail')
        except Exception as e:
            res['status'] = 'fail'; res['err'] = str(e)[:80]
        raw[iid] = res
        tmp = RAW + '.tmp'; json.dump(raw, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False); os.replace(tmp, RAW)
        flag = (' *** HIT ' + json.dumps(res['hits'][:3], ensure_ascii=False)) if res['hits'] else ''
        cand = [b for b in res['big'] if 340_000_000 <= b[3] <= 372_000_000 or b[2][:7] in ('2001-09', '2001-10')]
        if cand:
            flag += ' ** SIZE/DATE ' + json.dumps(cand[:3], ensure_ascii=False)
        print('[R %d/%d] %s %s %s %s%s' % (k, len(todo), res['g'], iid[:45], res['status'],
              [(r.get('n'), r.get('joliet'), r.get('err')) for r in res['files']], flag), flush=True)
        time.sleep(1)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] in ('one', 'gz'):
        t, err = (tree if sys.argv[1] == 'one' else gz_tree)(sys.argv[2])
        if t is None:
            print('ERR', err)
        else:
            print(t['geom'], 'joliet', t['joliet'], 'extra', t['extra'], 'entries', len(t['entries']))
            for e in t['entries'][:40]:
                print('  ', e)
    else:
        run()
