#!/usr/bin/env python3
"""
Where on the finished game's maps was a screenshot taken, and what was different there?

Early screenshots of Dispel may come from a test build. This script draws the maps of a
finished copy (read-only: Map/<name>.map, .gtl, .btl), looks for a picture on them and
puts the same place of the finished game beside it. The picture is cut into windows and
each window is looked for on its own; the place on which several of them agree is the
answer. So it is found even if part of the scenery was changed later, and the windows
that do not agree show where.

  find   <game folder> <picture> [...]   place of each picture; --out DIR writes the two
                                         side by side; --maps REGEX limits the maps
  draw   <game folder> <map> <x> <y>     the view with the hero on cell x, y; --out FILE

A picture must show the whole screen (640 x 480, or that made smaller). Pictures of the
game in a window, with its title bar, are recognised by trying that shape too.
How sure is it? One or two agreeing windows mean nothing. Compare the first place with
the second, and look whether the hero stands on a whole cell (x and y near whole numbers).

Needs numpy and OpenCV (pip install numpy opencv-python). Works on local files only.

Examples:
  python map_shot_find.py find "D:/Games/Dispel" sohu_003.jpg --maps "map[123]" --out out
  python map_shot_find.py draw "D:/Games/Dispel" map3 371 94 --out yam.png
"""
import argparse, glob, os, re, struct, sys, time

try:
    import numpy as np, cv2
except ImportError:
    sys.exit('needs numpy and OpenCV: pip install numpy opencv-python')

# rows of the 64 x 32 diamond of a tile: first column, number of pixels
ROWS = [(30 - 2 * i, 2 + 4 * i) if i < 16 else (2 * (i - 16), 62 - 4 * (i - 16)) for i in range(32)]
TY = np.concatenate([np.full(n, r) for r, (x, n) in enumerate(ROWS)])
TX = np.concatenate([np.arange(x, x + n) for x, n in ROWS])
# the picture on the screen: name, width and height of what is shown, place of the game's 640 x 480 in it
SHAPES = [('full screen', 640, 480, 0, 0), ('in a window', 646, 505, 3, 22)]
HERO = (320, 226)                  # where the hero's cell lies on the screen


def rgb(v):
    """16-bit pixels (5-6-5) to B, G, R."""
    v = v.astype(np.uint16)
    return np.stack([(v & 31) * 255 // 31, (v >> 5 & 63).astype(np.uint32) * 255 // 63, (v >> 11 & 31) * 255 // 31], -1).astype(np.uint8)


class Map:
    """One map: ground tiles, placed objects, wall columns, roofs."""

    def __init__(self, folder, name):
        base = os.path.join(folder, 'Map', name)
        d = self.d = open(base + '.map', 'rb').read()
        self.name = name
        bx, by, _, ng = struct.unpack_from('<4i', d, 0)
        self.tx, self.ty = bx * 10, by * 15
        g = self.g = self.tx + self.ty - 1
        self.w, self.h = self.tx * 64, self.ty * 32
        p = 16 + 8 * max(ng - 1, 0)
        nb = self.i32(p); p += 4
        self.roof = np.frombuffer(d, np.uint8, 2 * nb, p).reshape(-1, 2); p += 2 * nb      # colour-keyed, shown
        n = self.i32(p); p += 4
        kinds = []
        for _ in range(n):
            frames, p = self.sprite(p); kinds.append(frames)
        n = self.i32(p); p += 4
        self.items = []                                       # bottom, draw x, draw y, kind of thing, data
        for _ in range(n):
            k = self.i32(p); p += 4
            first = None
            for frames in kinds[k]:
                for f in frames:
                    r = struct.unpack_from('<6i', d, p); p += 24
                    if first is None:
                        first = (r, f)
            if first:
                r, (head, at) = first
                if head[8] * head[9] == head[10]:
                    self.items.append((r[3], r[4], r[5], 'object', (head[8], head[9], at)))
        n = self.i32(p); p += 4
        for _ in range(n):
            anims, p = self.sprite(p)
            head, at = next(f[0] for f in anims if f)
            rows = head[9]
            flags = struct.unpack_from('<%di' % (2 * rows), d, p); p += 8 * rows
            self.items.append((head[3], head[4], head[5], 'wall', (np.frombuffer(d, '<u2', rows, at), flags)))
        self.items.sort(key=lambda e: e[0])
        cells = g * g
        end = len(d) - 12 * cells
        if end != p:
            raise ValueError('%s: read to %d, the cells begin at %d' % (name, p, end))
        self.ground = (np.frombuffer(d, '<u4', cells, end + 4 * cells).reshape(g, g) >> 10) & 0x7fff
        self.top = np.frombuffer(d, '<u4', cells, end + 8 * cells).reshape(g, g) & 0x7fff
        tiles = lambda ext: np.fromfile(base + ext, '<u2', os.path.getsize(base + ext) // 2048 * 1024).reshape(-1, 1024)
        self.gtl, self.btl = tiles('.gtl'), tiles('.btl')
        self.tones = {False: {}, True: {}}                    # tiles already turned into grey or colour

    def i32(self, p):
        return struct.unpack_from('<i', self.d, p)[0]

    def sprite(self, p):
        """Groups > animations > frames; returns the frames of every animation, and the place behind them."""
        d, out = self.d, []
        groups = self.i32(p); p += 4
        for _ in range(groups):
            anims = self.i32(p + 264); p += 268
            for _ in range(anims):
                kind, count, _ = struct.unpack_from('<3i', d, p); p += 12
                frames = []
                for _ in range(count):
                    head = struct.unpack_from('<11i', d, p); p += 44
                    frames.append((head, p)); p += (3 if kind == 1 else 2) * head[10]
                out.append(frames)
        return out, p

    def cell_to_world(self, x, y):
        a = x - (self.ty - 1)
        return (a + y) * 32, (y - a) * 16

    def world_to_cell(self, wx, wy):
        u, v = (wx - 32) / 32, (wy - 16) / 16
        return (u - v) / 2 + self.ty - 1, (u + v) / 2

    def draw(self, x0=0, y0=0, w=None, h=None, colour=False):
        """A part of the map as the game shows it, without people, monsters, light and the player's panels."""
        w, h = w or self.w, h or self.h
        m = np.zeros((h + 64, w + 128, 3) if colour else (h + 64, w + 128), np.uint8)      # a margin of one tile
        known = self.tones[colour]

        def tile(which, n, x, y, keyed):
            bank = self.gtl if which == 'g' else self.btl
            if n >= len(bank) or not (-64 < x < w and -32 < y < h):
                return
            if (which, n) not in known:
                c = rgb(bank[n])
                known[which, n] = c if colour else cv2.cvtColor(c[None], cv2.COLOR_BGR2GRAY)[0]
            c = known[which, n]
            yy, xx = TY + y + 32, TX + x + 64
            if keyed:
                k = bank[n] != 0
                m[yy[k], xx[k]] = c[k]
            else:
                m[yy, xx] = c

        ys, xs = np.mgrid[0:self.g, 0:self.g]
        a = xs - (self.ty - 1)
        wx, wy = (a + ys) * 32 - x0, (ys - a) * 16 - y0
        seen = (wx > -64) & (wx < w) & (wy > -32) & (wy < h) & (wx + x0 >= -32) & (wx + x0 < self.w) & (wy + y0 >= -16) & (wy + y0 < self.h)
        cells = np.argwhere(seen)
        for y, x in cells:
            tile('g', int(self.ground[y, x]), int(wx[y, x]), int(wy[y, x]), False)
        for bottom, x, y, kind, data in self.items:
            x, y = x - x0, y - y0
            if kind == 'wall':
                if -64 < x < w and y < h and bottom - y0 > 0:
                    for r, n in enumerate(data[0]):
                        if n and data[1][2 * r + 1]:
                            tile('b', int(n), x, y + 32 * r, data[1][2 * r] == 1)
                continue
            iw, ih, at = data
            l, t, r, b = max(x, -64), max(y, -32), min(x + iw, w + 64), min(y + ih, h + 32)
            if r <= l or b <= t:
                continue
            v = np.frombuffer(self.d, '<u2', iw * ih, at).reshape(ih, iw)[t - y:b - y, l - x:r - x]
            c = rgb(v) if colour else cv2.cvtColor(rgb(v), cv2.COLOR_BGR2GRAY)
            k = v != 0
            m[t + 32:b + 32, l + 64:r + 64][k] = c[k]
        for y, x in cells:
            n = int(self.top[y, x])
            if n and n < len(self.roof) and self.roof[n][1]:
                tile('b', n, int(wx[y, x]), int(wy[y, x]), self.roof[n][0] != 0)
        return m[32:32 + h, 64:64 + w]

    def half(self):
        """The whole map in grey at half size, drawn strip by strip to save memory."""
        out = np.zeros((self.h // 2, self.w // 2), np.uint8)
        for y in range(0, self.h, 1024):
            n = min(1024, self.h - y)
            out[y // 2:(y + n) // 2] = cv2.resize(self.draw(0, y, self.w, n), (self.w // 2, n // 2), interpolation=cv2.INTER_AREA)
        return out


def load(path):
    p = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_COLOR)
    if p is None:
        sys.exit('cannot read ' + path)
    return p


def save(path, picture):
    ext = os.path.splitext(path)[1].lower() or '.png'
    ok, data = cv2.imencode(ext, picture, [cv2.IMWRITE_JPEG_QUALITY, 92] if ext in ('.jpg', '.jpeg') else [])
    data.tofile(path)


def places(picture, half, shape, keep=6):
    """Votes of the picture's windows for places on one map: [(sum, windows, x, y)] in game pixels."""
    _, sw, sh, ox, oy = shape
    w, h = 200, 150
    q = cv2.GaussianBlur(cv2.resize(cv2.cvtColor(picture, cv2.COLOR_BGR2GRAY), (w, h), interpolation=cv2.INTER_AREA), (3, 3), 0)
    fx, fy = w / sw, h / sh
    s = cv2.GaussianBlur(cv2.resize(half, None, fx=2 * fx, fy=2 * fy, interpolation=cv2.INTER_AREA), (3, 3), 0)
    votes, ww, wh = [], 52, 30
    if s.shape[0] < wh or s.shape[1] < ww:
        return []
    for y in (12, 28, 44, 60):                                # what lies lower belongs to the player's panel
        for x in (2, 38, 74, 110, 146):
            part = q[y:y + wh, x:x + ww]
            if part.std() < 4:
                continue
            r = np.nan_to_num(cv2.matchTemplate(s, part, cv2.TM_CCOEFF_NORMED), nan=0, posinf=0, neginf=0)
            for _ in range(keep):
                _, v, _, (px, py) = cv2.minMaxLoc(r)
                votes.append((px - x, py - y, v, (x, y)))
                r[max(0, py - 5):py + 6, max(0, px - 5):px + 6] = -1
    out = []
    for x, y, _, _ in votes:
        best = {}
        for x2, y2, v2, k in votes:
            if abs(x2 - x) <= 2 and abs(y2 - y) <= 2 and v2 > best.get(k, 0):
                best[k] = v2
        out.append((sum(best.values()), len(best), round(x / fx) + ox, round(y / fy) + oy))
    out.sort(reverse=True)
    keepers = []
    for e in out:
        if all(abs(e[2] - k[2]) > 20 or abs(e[3] - k[3]) > 20 for k in keepers):
            keepers.append(e)
    return keepers[:3]


def refine(picture, m, shape, x, y):
    """Exact place near x, y, and how well each part of the picture agrees there (rows of numbers)."""
    _, sw, sh, ox, oy = shape
    q = cv2.resize(picture, (sw, sh), interpolation=cv2.INTER_CUBIC)[oy:oy + 480, ox:ox + 640]
    soft = max(1, round(640 / picture.shape[1])) * 2 + 1      # make the map as coarse as the picture
    blur = lambda a: cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (soft, soft), 0)
    q = blur(q)
    n = 28
    s = blur(m.draw(x - n, y - n, 640 + 2 * n, 480 + 2 * n, True))
    total = np.zeros((2 * n + 1, 2 * n + 1))
    tiles = [(a, b) for b in range(24, 360, 48) for a in range(0, 640, 80)]
    part = {}
    for a, b in tiles:
        r = np.nan_to_num(cv2.matchTemplate(s[b:b + 48 + 2 * n, a:a + 80 + 2 * n], q[b:b + 48, a:a + 80], cv2.TM_CCOEFF_NORMED))
        part[a, b] = r
        total += np.clip(r, 0.3, 1)
    dy, dx = np.unravel_index(int(total.argmax()), total.shape)
    grid = [' '.join('%4.2f' % max(0, part[a, b][dy, dx]) for a in range(0, 640, 80)) for b in range(24, 360, 48)]
    return float(total.max()), x - n + int(dx), y - n + int(dy), grid


def find(a):
    names = [os.path.basename(f)[:-4] for f in sorted(glob.glob(os.path.join(glob.escape(a.folder), 'Map', '*.map')))]
    names = [n for n in names if re.fullmatch(a.maps, n)]
    pictures = [(f, load(f)) for f in a.picture]
    found = {f: [] for f, _ in pictures}
    for n in names:
        t = time.time()
        try:
            m = Map(a.folder, n)
            half = m.half()
        except Exception as e:
            print(n, 'cannot be read:', e, file=sys.stderr)
            continue
        for f, p in pictures:
            for shape in SHAPES:
                got = places(p, half, shape)
                found[f] += [(s, k, n, x, y, shape) for s, k, x, y in got]
                if got and got[0][1] >= 10:                   # found: the other shape need not be tried
                    break
        print('%s searched, %.0f s' % (n, time.time() - t), file=sys.stderr, flush=True)
    for f, p in pictures:
        print('\n' + os.path.basename(f), '%d x %d' % (p.shape[1], p.shape[0]))
        best = []
        for e in sorted(found[f], key=lambda e: -e[0]):
            if all(e[2] != b[2] or abs(e[3] - b[3]) > 40 or abs(e[4] - b[4]) > 40 for b in best):
                best.append(e)
        for i, (s, k, n, x, y, shape) in enumerate(best[:a.show]):
            m = Map(a.folder, n)
            (_, x, y, grid), shape = max(((refine(p, m, c, x, y), c) for c in SHAPES), key=lambda r: r[0][0])
            cx, cy = m.world_to_cell(x + HERO[0], y + HERO[1])
            print('  %d. %s, hero on cell %.1f, %.1f (view from %d, %d): %d windows agree, sum %.1f; %s' % (i + 1, n, cx, cy, x, y, k, s, shape[0]))
            if i == 0:
                print('     how well each part of the screen agrees (1.00 = the same):')
                for g in grid:
                    print('       ' + g)
                if a.out:
                    os.makedirs(a.out, exist_ok=True)
                    q = cv2.resize(p, shape[1:3], interpolation=cv2.INTER_CUBIC)[shape[4]:shape[4] + 480, shape[3]:shape[3] + 640]
                    c = np.clip(m.draw(x, y, 640, 480, True).astype(np.float32) * a.light, 0, 255).astype(np.uint8)
                    o = os.path.join(a.out, os.path.splitext(os.path.basename(f))[0] + '_vs_' + n + '.png')
                    save(o, np.hstack([q, np.full((480, 6, 3), 255, np.uint8), c]))
                    print('     ' + o)


def draw(a):
    m = Map(a.folder, a.map)
    w, h = (int(v) for v in a.size.split('x'))
    x, y = m.cell_to_world(a.x, a.y)
    c = m.draw(x + 32 - w // 2, y + 16 - h // 2 + (14 if (w, h) == (640, 480) else 0), w, h, True)
    save(a.out, np.clip(c.astype(np.float32) * a.light, 0, 255).astype(np.uint8))
    print(a.out)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='what', required=True)
    p = sub.add_parser('find', help='where was this screenshot taken?')
    p.add_argument('folder', help='folder of the finished game, the one with Map in it')
    p.add_argument('picture', nargs='+')
    p.add_argument('--maps', default='.*', help='only maps whose whole name fits this pattern, e.g. "map[123]" (outdoors) or "dun.*"')
    p.add_argument('--show', type=int, default=3, help='how many places to print')
    p.add_argument('--out', help='folder for the pictures side by side')
    p.add_argument('--light', type=float, default=1.4, help='brighten the finished map in the output')
    p.set_defaults(run=find)
    p = sub.add_parser('draw', help='draw one place')
    p.add_argument('folder'); p.add_argument('map'); p.add_argument('x', type=int); p.add_argument('y', type=int)
    p.add_argument('--size', default='640x480'); p.add_argument('--out', default='map.png'); p.add_argument('--light', type=float, default=1.0)
    p.set_defaults(run=draw)
    args = ap.parse_args()
    args.run(args)
