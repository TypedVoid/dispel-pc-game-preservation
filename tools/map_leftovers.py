#!/usr/bin/env python3
"""
Scenery that lies in the map files of a finished game and is shown nowhere.

A map of Dispel has a bank of ground tiles (Map/<name>.gtl), a bank of upright pieces
(.btl) and a list of objects with their pictures (inside .map). When the makers changed
a place, the old pieces often stayed in the banks. This script counts them, draws the
objects that were never placed, and puts the old ground pictures and walls together again.

  count    <game folder>         used and unused pieces of every map (--maps REGEX), and
                                 how many of them no map of the whole game uses
  objects  <game folder> <map>   sheet of the object pictures that stand nowhere on the map
                                 (--all: every object, with the number of times it is placed)
  ground   <game folder> <map>   sheets of the ground pictures the map does not use
                                 (--check: is the picture on the finished map after all,
                                 under other tile numbers? from 0.9 on it is)
                                 (--game: only what no map of the whole game uses)
  walls    <game folder> <map>   the same for the upright pieces: walls, houses, trees, rocks
                                 (--check: does any part of it stand on the finished map?
                                 from 0.9 on it does; less proves nothing, since things
                                 and walls in front hide much of what is there)
  piece    <game folder> <map> <tile>   one ground picture in full size, the one with this tile
                                 (--wall: one picture of upright pieces, the one with this piece)

How the ground pictures are found again: the editor cut a picture row by row and numbered
the tiles in that order, but left out tiles it had already stored. So the rows have
different lengths, and only the edges of the tiles tell what belongs under what. Upright
things were cut column by column, from the top down. How well two true neighbours agree
is learnt from the finished map itself. The result is a help for the eye and not a proof:
parts may be missing, and two pictures may hang together.

Needs numpy and OpenCV (pip install numpy opencv-python). Works on local files only.

Examples:
  python map_leftovers.py count "C:/Games/Dispel" --maps "map[123]"
  python map_leftovers.py objects "C:/Games/Dispel" map3 --out yam_objects.png
  python map_leftovers.py ground "C:/Games/Dispel" map2 --out shereg_ --check
  python map_leftovers.py piece "C:/Games/Dispel" map2 15488 --out pyramid.png
  python map_leftovers.py walls "C:/Games/Dispel" dun06 --out ice_
"""
import argparse, collections, glob, hashlib, os, re, struct, sys

try:
    import numpy as np, cv2
except ImportError:
    sys.exit('needs numpy and OpenCV: pip install numpy opencv-python')
import map_shot_find as M

REACH, LONGEST, SHIFT = 96, 48, 8      # tiles between two rows, tiles in a row, steps a row may begin to the left or right
NEW, STEP = 2.2, 0.9                   # what it costs to begin a new picture, and to shift a row by one
TALL, SLIDE = 14, 5                    # upright pieces in a column, pieces a column may begin higher or lower than the one before


# ---- what is stored, what is used ----------------------------------------------------------

def used_tiles(m):
    """Numbers of the ground tiles and of the upright pieces that the map shows."""
    ground = set(np.unique(m.ground).tolist())
    upright = set(np.unique(m.top).tolist())
    for item in m.items:
        if item[3] == 'wall':
            upright |= {int(n) for n in item[4][0]}
    return ground, upright


def used_in_game(folder, m):
    """Which ground tiles and upright pieces of this map does any map of the game show? (compared by their pixels)"""
    shown = set(), set()
    for f in sorted(glob.glob(os.path.join(glob.escape(folder), 'Map', '*.map'))):
        try:
            other = M.Map(folder, os.path.basename(f)[:-4])
        except Exception as e:
            print(os.path.basename(f), 'cannot be read:', e, file=sys.stderr)
            continue
        for s, bank, used in zip(shown, (other.gtl, other.btl), used_tiles(other)):
            s.update(hashlib.md5(bank[i].tobytes()).digest() for i in used if i < len(bank))
    return tuple({i for i in range(len(bank)) if hashlib.md5(bank[i].tobytes()).digest() in s} for s, bank in zip(shown, (m.gtl, m.btl)))


def objects_of(m):
    """Frames of every stored object, and how often each one is placed."""
    p = 16 + 8 * max(m.i32(12) - 1, 0)
    p += 4 + 2 * m.i32(p)
    kinds, placed = [], collections.Counter()
    n = m.i32(p); p += 4
    for _ in range(n):
        frames, p = m.sprite(p)
        kinds.append(frames)
    n = m.i32(p); p += 4
    for _ in range(n):
        k = m.i32(p)
        p += 4 + 24 * sum(len(f) for f in kinds[k])
        placed[k] += 1
    return kinds, placed


def object_picture(m, frames, back=(70, 40, 70)):
    """First frame with pixels in it, on a plain ground."""
    for animation in frames:
        for head, at in animation:
            w, h = head[8], head[9]
            if w > 0 and h > 0 and w * h == head[10]:
                v = np.frombuffer(m.d, '<u2', w * h, at).reshape(h, w)
                c = M.rgb(v)
                c[v == 0] = back
                return c


def count(a):
    names = [os.path.basename(f)[:-4] for f in sorted(glob.glob(os.path.join(glob.escape(a.folder), 'Map', '*.map')))]
    names = [n for n in names if re.fullmatch(a.maps, n)]
    stored, shown = {'g': {}, 'b': {}}, {'g': set(), 'b': set()}
    print('%-8s %-24s %-24s %s' % ('map', 'ground: unused / stored', 'upright: unused / stored', 'objects: never placed / stored'))
    for n in names:
        try:
            m = M.Map(a.folder, n)
        except Exception as e:
            print(n, 'cannot be read:', e, file=sys.stderr)
            continue
        line = []
        for key, bank, used in zip('gb', (m.gtl, m.btl), used_tiles(m)):
            full = [i for i in range(len(bank)) if bank[i].any()]
            line.append('%6d / %-6d' % (sum(i not in used for i in full), len(full)))
            for i in full:
                h = hashlib.md5(bank[i].tobytes()).digest()
                stored[key][h] = n
                if i in used:
                    shown[key].add(h)
        kinds, placed = objects_of(m)
        print('%-8s %-24s %-24s %4d / %d' % (n, line[0], line[1], len(kinds) - len(placed), len(kinds)))
    for key, what in (('g', 'ground tiles'), ('b', 'upright pieces')):
        print('%s: %d different ones, %d of them on none of these maps' % (what, len(stored[key]), len(stored[key].keys() - shown[key])))


def sheet(pictures, width, out):
    """Pictures with captions, row by row; one file for every 1,500 lines."""
    files, S, x, y, high = [], np.full((1500, width, 3), 25, np.uint8), 0, 0, 0
    def close(S, last):
        name = out if last and not files else '%s_%d%s' % (os.path.splitext(out)[0], len(files) + 1, os.path.splitext(out)[1] or '.png')
        M.save(name, S); files.append(name); print(name, '%d x %d' % (S.shape[1], S.shape[0]))
    for text, c in pictures:
        h, w = c.shape[:2]
        wide = max(w, 8 * len(text)) + 6
        if x + wide > width:
            x, y, high = 0, y + high, 0
        if y + h + 16 > len(S):
            close(S, False)
            S, x, y, high = np.full_like(S, 25), 0, 0, 0
        S[y:y + h, x:x + w] = c
        cv2.putText(S, text, (x, y + h + 12), cv2.FONT_HERSHEY_PLAIN, .8, (0, 255, 255), 1)
        x, high = x + wide, max(high, h + 16)
    close(S[:y + high + 2], True)


def fit(c, scale, w, h):
    f = min(scale, w / c.shape[1], h / c.shape[0])
    return c if f == 1 else cv2.resize(c, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)


def objects(a):
    m = M.Map(a.folder, a.map)
    kinds, placed = objects_of(m)
    out = []
    for k, frames in enumerate(kinds):
        c = object_picture(m, frames)
        if c is not None and (a.all or k not in placed):
            out.append(('%d  %dx%d%s' % (k, c.shape[1], c.shape[0], '  x%d' % placed[k] if k in placed else ''), fit(c, 1, 300, 300)))
    print('%s: %d objects stored, %d of them never placed' % (a.map, len(kinds), len(kinds) - len(placed)))
    sheet(out, 1400, a.out or a.map + '_objects.png')


# ---- the ground pictures, put together again -------------------------------------------------

def sides(bank):
    """The four sides of every diamond, 16 pixels each: upper right, lower left, lower right, upper left."""
    first = np.concatenate([[0], np.cumsum([n for _, n in M.ROWS])])
    y = np.arange(16)
    return bank[:, first[y + 1] - 1], bank[:, first[16 + y]], bank[:, first[17 + y] - 1], bank[:, first[y]]


def edges(bank):
    """The same in three colours."""
    return [M.rgb(s).astype(np.int16) for s in sides(bank)]


def weights(true, false):
    """How much more often a difference like this comes from true neighbours than from chance (logarithm)."""
    bins = np.arange(-3, 4.01, .25)
    t, f = (np.histogram(np.clip(v, -2.99, 3.99), bins)[0] + .5 for v in (true, false))
    r = np.log(t / t.sum()) - np.log(f / f.sum())
    r = np.maximum.accumulate(np.convolve(np.pad(r, 1, 'edge'), [.25, .5, .25], 'valid'))
    return lambda z: r[np.clip(((np.clip(z, -2.99, 3.99) + 3) / .25).astype(int), 0, len(r) - 1)]


def seams(m):
    """X[i]: does tile i+1 continue tile i to the right? Y[w, i]: does tile i+w lie under tile i?"""
    bank, N = m.gtl, len(m.gtl)
    ur, ll, lr, ul = edges(bank)
    rng, i = np.random.default_rng(1), np.arange(N)
    far = [s * int(o) for o in rng.integers(100, 600, 24) for s in (1, -1)]                # what a wrong neighbour looks like
    differ = lambda p, q: np.abs(p - q).mean((1, 2))
    def judge(side, other):
        r = np.stack([differ(side, other[(i + o) % N]) for o in far])
        middle, spread = r.mean(0), r.std(0) + 1
        return lambda p, q: (middle[p] - differ(side[p], other[q])) / spread[p]
    right, under = judge(ur, ll), judge(lr, ul)
    g = m.ground.astype(int)
    p, q = g[:, :-1].ravel(), g[:, 1:].ravel()
    k = (p > 0) & (q > 0) & (np.abs(p - q) == 1)
    p2, q2 = g[:-1].ravel(), g[1:].ravel()
    k2 = (p2 > 0) & (q2 > 0) & (q2 - p2 > 1) & (q2 - p2 < REACH)
    if k.sum() < 200 or k2.sum() < 200:
        sys.exit('%s: too few tiles in use to learn from' % m.name)
    a = rng.integers(0, N, 20000)
    b = (a + rng.integers(2, REACH, 20000)) % N
    x, y = weights(right(p[k], q[k]), right(a, b)), weights(under(p2[k2], q2[k2]), under(a, b))
    X, Y = np.full(N, -9.0), np.zeros((REACH, N), np.float32)
    X[:-1] = x(right(i[:-1], i[1:]))
    for w in range(1, REACH):
        Y[w, :N - w] = y(under(i[:N - w], i[w:]))
    return X, Y


def rows(X, Y):
    """Best cutting of the bank into rows: [(first tile, length, shift against the row above or None)]."""
    N, L, O = len(X), LONGEST, SHIFT
    PX = np.concatenate([[0], np.cumsum(X)])
    PY = np.concatenate([np.zeros((REACH, 1), np.float32), np.cumsum(Y, 1, dtype=np.float32)], 1).ravel()
    value = np.full((N + 1, L + 1), -1e9, np.float32)
    above, shift = np.zeros((N + 1, L + 1), np.int16), np.full((N + 1, L + 1), 99, np.int16)
    before, o, now = [v.ravel() for v in np.meshgrid(np.arange(1, L + 1), np.arange(-O, O + 1), np.arange(1, L + 1), indexing='ij')]
    w = before - o                                              # difference between the numbers of two tiles, one under the other
    lo, hi = np.maximum(0, o), np.minimum(before, o + now)      # the part of the upper row that has something under it
    good = (w >= 1) & (w < REACH) & (hi > lo)
    at_lo, at_hi = np.where(good, w * (N + 1) - before + lo, 0), np.where(good, w * (N + 1) - before + hi, 0)
    price = np.where(good, .9 + STEP * np.abs(o) + .15 * np.abs(before - now), 1e9).astype(np.float32)
    row_len, row_shift = np.repeat(np.arange(1, L + 1), 2 * O + 1), np.tile(np.arange(-O, O + 1), L)
    n = np.arange(1, min(L, N) + 1)
    value[0, n] = PX[n - 1]
    for s in range(1, N):
        k = min(L, s)
        old = np.full(L, -1e9, np.float32)
        old[:k] = value[s - np.arange(1, k + 1), np.arange(1, k + 1)]
        j_new = int(np.argmax(old)); fresh = old[j_new] - NEW
        score = PY[np.minimum(at_hi + s, len(PY) - 1)] - PY[np.minimum(at_lo + s, len(PY) - 1)] - price + old[before - 1]
        score = score.reshape(-1, L)
        j = np.argmax(score, 0)
        best = score[j, np.arange(L)] - 1
        k = min(L, N - s)
        joined = best[:k] > fresh
        value[s, 1:k + 1] = np.where(joined, best[:k], fresh) + PX[s:s + k] - PX[s]
        above[s, 1:k + 1] = np.where(joined, row_len[j[:k]], j_new + 1)
        shift[s, 1:k + 1] = np.where(joined, row_shift[j[:k]], 99)
    length = int(n[np.argmax(value[N - n, n])])
    s, out = N - length, []
    while True:
        out.append((s, length, int(shift[s, length]) if s and shift[s, length] != 99 else None))
        if not s:
            return out[::-1]
        length = int(above[s, length]); s -= length


def pictures(m):
    """(picture, column, row) of every ground tile; a picture is named after one of its rows."""
    X, Y = seams(m)
    R, N = rows(X, Y), len(X)
    part, place, cells, now = [], [], {}, 0
    for i, (s, n, o) in enumerate(R):
        now, x, y = (i, 0, 0) if o is None else (now, x + o, y + 1)
        part.append(now); place.append((x, y))
        cells.setdefault(now, set()).update((x + q, y) for q in range(n))
    # parts that were torn by a gap: count together all that speaks for one place of the one beside the other
    vote = collections.Counter()
    for i, (s, n, _) in enumerate(R):
        for j in range(i + 1, len(R)):
            t, k, _ = R[j]
            if t - s >= REACH:
                break
            if part[i] == part[j]:
                continue
            for o in range(1 - k, n):
                w, lo, hi = t - o - s, max(0, o), min(n, o + k)
                if 1 <= w < REACH:
                    v = float(Y[w, s + lo:s + hi].sum())
                    if v > 3:
                        vote[part[i], part[j], place[i][0] + o - place[j][0], place[i][1] + 1 - place[j][1]] += v
    home = {p: (p, 0, 0) for p in cells}
    def root(p):
        q, x, y = home[p]
        if q != p:
            q, x2, y2 = root(q)
            home[p] = q, x + x2, y + y2
        return home[p]
    for (p, q, dx, dy), v in sorted(vote.items(), key=lambda e: -e[1]):
        if v < 5:
            break
        (p, px, py), (q, qx, qy) = root(p), root(q)
        x, y = px + dx - qx, py + dy - qy
        if p == q:
            continue
        if len(cells[p]) < len(cells[q]):
            p, q, x, y = q, p, -x, -y
        moved = {(c + x, r + y) for c, r in cells[q]}
        if not moved & cells[p]:
            cells[p] |= moved; del cells[q]; home[q] = p, x, y
    pic, col, row = (np.zeros(N, int) for _ in range(3))
    for i, (s, n, _) in enumerate(R):
        p, x, y = root(part[i])
        pic[s:s + n], col[s:s + n], row[s:s + n] = p, place[i][0] + x + np.arange(n), place[i][1] + y
    return pic, col, row


def drawn(m, tiles, col, row, back=(60, 20, 60)):
    """The tiles at their places, and a mask of what they cover."""
    x, y = (col[tiles] + row[tiles]) * 32, (row[tiles] - col[tiles]) * 16
    x, y = x - x.min(), y - y.min()
    c = np.full((int(y.max()) + 32, int(x.max()) + 64, 3), back, np.uint8)
    k = np.zeros(c.shape[:2], np.float32)
    for n, a, b in zip(tiles, x, y):
        c[M.TY + b, M.TX + a] = M.rgb(m.gtl[n]); k[M.TY + b, M.TX + a] = 1
    return c, k


def on_the_map(whole, c, k):
    """Best agreement of a picture with any place of the finished map (grey, a quarter of the size)."""
    def small(f, least, h, w):
        g = cv2.resize(cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(np.float32) * k, None, fx=1 / f, fy=1 / f, interpolation=cv2.INTER_AREA)
        return g[:h, :w], (cv2.resize(k, None, fx=1 / f, fy=1 / f, interpolation=cv2.INTER_AREA) > least).astype(np.float32)[:h, :w]
    def match(a, g, k):
        s = cv2.matchTemplate(a.astype(np.float32), g, cv2.TM_CCOEFF_NORMED, mask=k)
        s[~np.isfinite(s)] = 0
        return s
    quarter, eighth = whole
    (g4, k4), (g8, k8) = small(4, .98, 220, 260), small(8, .95, 110, 130)
    if k4.sum() < 60 or k8.sum() < 16:
        return None
    s, best = match(eighth, g8, k8), 0
    for _ in range(12):
        y, x = np.unravel_index(int(np.argmax(s)), s.shape)
        if s[y, x] < .2:
            break
        s[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = -1
        b, a = max(0, 2 * y - 5), max(0, 2 * x - 5)
        cut = quarter[b:b + g4.shape[0] + 11, a:a + g4.shape[1] + 11]
        if cut.shape[0] >= g4.shape[0] and cut.shape[1] >= g4.shape[1]:
            best = max(best, float(match(cut, g4, k4).max()))
    return best


def ground(a):
    m = M.Map(a.folder, a.map)
    pic, col, row = pictures(m)
    unused = np.ones(len(pic), bool)
    unused[[n for n in (used_in_game(a.folder, m) if a.game else used_tiles(m))[0] if n < len(pic)]] = False
    left = []
    for p in np.unique(pic):
        t = np.flatnonzero(pic == p)
        n = int(unused[t].sum())
        if n >= a.least and n >= a.share * len(t):
            left.append((int(t[0]), t, n))
    left.sort(key=lambda e: e[0])
    print('%s: %d of %d ground tiles unused; %d pictures with %d of them' % (a.map, unused.sum(), len(pic), len(left), sum(e[2] for e in left)))
    whole = None
    if a.check:
        q = cv2.resize(m.draw(), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
        whole = q, cv2.resize(q, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
    out = []
    for first, t, n in left:
        text = '%d  %d/%d' % (first, n, len(t))
        if whole:
            v = on_the_map(whole, *drawn(m, t[unused[t]], col, row))
            text += '  -' if v is None else '  %.2f' % v
        out.append((text, fit(drawn(m, t, col, row)[0], a.scale, 1800, 1400)))
    if out:
        sheet(out, 1900, (a.out or a.map + '_ground') + '.png')
        print('under each picture: its first tile, unused tiles / all tiles' + (', agreement with the best place on the finished map' if whole else ''))


# ---- the walls, put together again ------------------------------------------------------------

def wall_seams(m):
    """D[w, i]: does piece i+w stand to the right of piece i, half a piece lower? U[w, i]: half a piece higher?"""
    bank, N = m.btl, len(m.btl)
    seen = [s != 0 for s in sides(bank)]
    ur, ll, lr, ul = zip(edges(bank), seen)
    def differ(a, b, p, q):
        """Mean difference of two sides; where only one of them is transparent it counts as a wrong colour."""
        both, one = a[1][p] & b[1][q], a[1][p] ^ b[1][q]
        n = (both | one).sum(1)
        d = (np.abs(a[0][p] - b[0][q]).mean(2) * both + 60 * one).sum(1) / np.maximum(n, 1)
        return np.where(n >= 5, d, np.nan)
    rng, i = np.random.default_rng(1), np.arange(N)
    far = [s * int(o) for o in rng.integers(min(60, N // 4), max(100, min(600, N // 2)), 24) for s in (1, -1)]
    def judge(a, b):
        r = np.stack([differ(a, b, i, (i + o) % N) for o in far])
        n = np.maximum((~np.isnan(r)).sum(0), 1)
        middle = np.nansum(r, 0) / n
        spread = np.sqrt(np.nansum((r - middle) ** 2, 0) / n) + 3
        return lambda p, q: (middle[p] - differ(a, b, p, q)) / spread[p]
    lower, higher = judge(lr, ul), judge(ur, ll)
    at = {}
    for bottom, x, y, kind, data in m.items:
        if kind == 'wall':
            for k, n in enumerate(data[0]):
                at[x, y + 32 * k] = int(n), bottom
    D, U = np.zeros((TALL + SLIDE + 2, N), np.float32), np.zeros((TALL + SLIDE + 2, N), np.float32)
    p0, q0 = rng.integers(0, N, 20000), rng.integers(0, N, 20000)
    for table, score, dy in ((D, lower, 16), (U, higher, -16)):
        true = [(n, at[x + 32, y + dy][0]) for (x, y), (n, b) in at.items()
                if (x + 32, y + dy) in at and abs(at[x + 32, y + dy][1] - b) == 16]
        true = np.array([(p, q) for p, q in set(true) if 0 < p < N and 0 < q < N and p != q]).reshape(-1, 2)
        if len(true) < 60:
            sys.exit('%s: too few upright pieces in use to learn from' % m.name)
        z, z0 = score(true[:, 0], true[:, 1]), score(p0, q0)
        f = weights(z[~np.isnan(z)], z0[~np.isnan(z0)])
        for w in range(1, len(table)):
            z = score(i[:N - w], i[w:])
            table[w, :N - w] = np.where(np.isnan(z), 0, f(np.nan_to_num(z)))
    return D, U


def columns(D, U):
    """Best cutting of the bank into columns: [(first piece, length, how many pieces lower it begins or None)]."""
    N, L, O = D.shape[1], TALL, SLIDE
    total = lambda t: np.concatenate([np.zeros((len(t), 1), np.float32), np.cumsum(t, 1, dtype=np.float32)], 1).ravel()
    PD, PU = total(D), total(U)
    value = np.full((N + 1, L + 1), -1e9, np.float32)
    before_len, shift = np.zeros((N + 1, L + 1), np.int16), np.full((N + 1, L + 1), 99, np.int16)
    before, o, now = [v.ravel() for v in np.meshgrid(np.arange(1, L + 1), np.arange(-O, O + 1), np.arange(1, L + 1), indexing='ij')]
    def span(o):                                     # pieces of the column before that have a neighbour in the new one
        w, lo, hi = before - o, np.maximum(0, o), np.minimum(before, now + o)
        good = (w >= 1) & (w < len(D)) & (hi > lo)
        return good, np.where(good, w * (N + 1) - before + lo, 0), np.where(good, w * (N + 1) - before + hi, 0)
    (g1, a1, b1), (g2, a2, b2) = span(o), span(o + 1)
    price = np.where(g1 | g2, 1.2 + STEP * np.minimum(np.abs(o), np.abs(o + 1)) + .5 * np.abs(before - now), 1e9).astype(np.float32)
    row_len, row_shift = np.repeat(np.arange(1, L + 1), 2 * O + 1), np.tile(np.arange(-O, O + 1), L)
    n = np.arange(1, min(L, N) + 1)
    value[0, n] = 0
    for s in range(1, N):
        k = min(L, s)
        old = np.full(L, -1e9, np.float32)
        old[:k] = value[s - np.arange(1, k + 1), np.arange(1, k + 1)]
        j_new = int(np.argmax(old)); fresh = old[j_new] - NEW
        score = np.where(g1, PD[np.minimum(b1 + s, len(PD) - 1)] - PD[np.minimum(a1 + s, len(PD) - 1)], 0) \
            + np.where(g2, PU[np.minimum(b2 + s, len(PU) - 1)] - PU[np.minimum(a2 + s, len(PU) - 1)], 0) - price + old[before - 1]
        score = score.reshape(-1, L)
        j = np.argmax(score, 0)
        best = score[j, np.arange(L)]
        k = min(L, N - s)
        joined = best[:k] > fresh
        value[s, 1:k + 1] = np.where(joined, best[:k], fresh)
        before_len[s, 1:k + 1] = np.where(joined, row_len[j[:k]], j_new + 1)
        shift[s, 1:k + 1] = np.where(joined, row_shift[j[:k]], 99)
    length = int(n[np.argmax(value[N - n, n])])
    s, out = N - length, []
    while True:
        out.append((s, length, int(shift[s, length]) if s and shift[s, length] != 99 else None))
        if not s:
            return out[::-1]
        length = int(before_len[s, length]); s -= length


def wall_pictures(m):
    """(picture, column, height in half pieces) of every upright piece; a picture is named after one of its columns."""
    N = len(m.btl)
    pic, col, row = (np.zeros(N, int) for _ in range(3))
    now, x, y = 0, 0, 0
    for i, (s, n, o) in enumerate(columns(*wall_seams(m))):
        now, x, y = (i, 0, 0) if o is None else (now, x + 1, y + 2 * o + 1)
        pic[s:s + n], col[s:s + n], row[s:s + n] = now, x, y + 2 * np.arange(n)
    return pic, col, row


def drawn_wall(m, pieces, col, row, back=(60, 20, 60)):
    """The upright pieces at their places, and a mask of what they cover."""
    x, y = col[pieces] * 32, row[pieces] * 16
    x, y = x - x.min(), y - y.min()
    c = np.full((int(y.max()) + 32, int(x.max()) + 64, 3), back, np.uint8)
    k = np.zeros(c.shape[:2], np.float32)
    for n, a, b in zip(pieces, x, y):
        v = m.btl[n]; solid = v != 0
        c[M.TY[solid] + b, M.TX[solid] + a] = M.rgb(v[solid]); k[M.TY[solid] + b, M.TX[solid] + a] = 1
    return c, k


def three_views(m, f=4):
    """The map as the game shows it, without its roofs, and without roofs and things: each of them may hide a wall."""
    views = []
    for step in range(3):
        if step == 1:
            m.top = np.zeros_like(m.top)
        if step == 2:
            m.items = [e for e in m.items if e[3] == 'wall']
        views.append(cv2.resize(m.draw(), None, fx=1 / f, fy=1 / f, interpolation=cv2.INTER_AREA).astype(np.float32))
    return views


def best_window(views, c, k, w=112, h=96, f=4, most=6):
    """How well the best part of a wall, w x h pixels, agrees with any place on the map. A whole wall never agrees: something always stands in front of it."""
    g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(np.float32)
    parts = []
    for y in range(0, g.shape[0] - h + 1, 32):
        for x in range(0, g.shape[1] - w + 1, 32):
            s, t = g[y:y + h, x:x + w], k[y:y + h, x:x + w]
            if t.mean() >= .6:
                parts.append((float(s[t > 0].std() * t.mean()), x, y))
    best, taken = None, []
    for _, x, y in sorted(parts, reverse=True):
        if len(taken) == most:
            break
        if any(abs(x - u) < w * .7 and abs(y - v) < h * .7 for u, v in taken):
            continue
        s, t = g[y:y + h, x:x + w], k[y:y + h, x:x + w]
        s = cv2.resize(s * t, None, fx=1 / f, fy=1 / f, interpolation=cv2.INTER_AREA)
        t = (cv2.resize(t, None, fx=1 / f, fy=1 / f, interpolation=cv2.INTER_AREA) > .98).astype(np.float32)
        if t.sum() < 250:
            continue
        taken.append((x, y))
        for view in views:
            r = cv2.matchTemplate(view, s, cv2.TM_CCOEFF_NORMED, mask=t)
            r[~np.isfinite(r)] = 0
            best = max(best or 0, float(r.max()))
    return best


def walls(a):
    m = M.Map(a.folder, a.map)
    pic, col, row = wall_pictures(m)
    full = m.btl.any(1)
    unused = full.copy()
    unused[[n for n in (used_in_game(a.folder, m) if a.game else used_tiles(m))[1] if n < len(pic)]] = False
    left = []
    for p in np.unique(pic):
        t = np.flatnonzero((pic == p) & full)
        n = int(unused[t].sum())
        if n >= a.least and n >= a.share * len(t):
            left.append((int(t[0]), t, n))
    print('%s: %d of %d upright pieces unused; %d pictures with %d of them' % (a.map, unused.sum(), full.sum(), len(left), sum(e[2] for e in left)))
    views = three_views(m) if a.check else None
    out = []
    for first, t, n in left:
        text = '%d-%d  %d/%d' % (first, t[-1], n, len(t))
        if views:
            v = best_window(views, *drawn_wall(m, t[unused[t]], col, row))
            text += '  too small to tell' if v is None else '  %.2f%s' % (v, ' STANDS THERE' if v >= .9 else '')
            print('  ' + text, flush=True)
        out.append((text, fit(drawn_wall(m, t, col, row)[0], a.scale, 1800, 1400)))
    if out:
        sheet(out, 1900, (a.out or a.map + '_walls') + '.png')
        print('under each picture: its first and last piece, unused pieces / all pieces' + (', then how well its best part agrees with a place on the finished map' if views else ''))


def piece(a):
    m = M.Map(a.folder, a.map)
    bank = m.btl if a.wall else m.gtl
    if not 0 <= a.tile < len(bank):
        sys.exit('%s has pieces 0 to %d' % (a.map, len(bank) - 1))
    pic, col, row = (wall_pictures if a.wall else pictures)(m)
    t = np.flatnonzero(pic == pic[a.tile])
    c = (drawn_wall if a.wall else drawn)(m, t, col, row)[0]
    M.save(a.out or '%s_%d.png' % (a.map, a.tile), c)
    print('%d tiles, %d to %d, %d x %d pixels' % (len(t), t[0], t[-1], c.shape[1], c.shape[0]))


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='what', required=True)
    p = sub.add_parser('count', help='used and unused pieces of every map')
    p.add_argument('folder', help='folder of the finished game, the one with Map in it')
    p.add_argument('--maps', default='.*', help='only maps whose whole name fits this pattern')
    p.set_defaults(run=count)
    p = sub.add_parser('objects', help='object pictures that stand nowhere')
    p.add_argument('folder'); p.add_argument('map')
    p.add_argument('--all', action='store_true', help='the placed ones too')
    p.add_argument('--out', help='picture file')
    p.set_defaults(run=objects)
    p = sub.add_parser('ground', help='ground pictures the map does not use')
    p.add_argument('folder'); p.add_argument('map')
    p.add_argument('--least', type=int, default=12, help='smallest number of unused tiles in a picture')
    p.add_argument('--share', type=float, default=.6, help='smallest share of unused tiles in a picture')
    p.add_argument('--scale', type=float, default=.5)
    p.add_argument('--check', action='store_true', help='look for each picture on the finished map')
    p.add_argument('--game', action='store_true', help='unused means: on no map of the whole game')
    p.add_argument('--out', help='beginning of the file names')
    p.set_defaults(run=ground)
    p = sub.add_parser('walls', help='pictures of upright pieces the map does not use')
    p.add_argument('folder'); p.add_argument('map')
    p.add_argument('--least', type=int, default=12, help='smallest number of unused pieces in a picture')
    p.add_argument('--share', type=float, default=.6, help='smallest share of unused pieces in a picture')
    p.add_argument('--scale', type=float, default=.5)
    p.add_argument('--check', action='store_true', help='look for parts of each picture on the finished map (one to three minutes)')
    p.add_argument('--game', action='store_true', help='unused means: on no map of the whole game')
    p.add_argument('--out', help='beginning of the file names')
    p.set_defaults(run=walls)
    p = sub.add_parser('piece', help='one ground picture (or wall) in full size')
    p.add_argument('folder'); p.add_argument('map'); p.add_argument('tile', type=int)
    p.add_argument('--wall', action='store_true', help='a picture of upright pieces')
    p.add_argument('--out', help='picture file')
    p.set_defaults(run=piece)
    args = ap.parse_args()
    args.run(args)
