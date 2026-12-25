#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""udf_tree_walk.py - file list of a disc image that carries UDF, over HTTP Range, without downloading the image.

iso_tree_walk.py reads ISO 9660 and Joliet. Some discs, DVDs above all, have only UDF, or an ISO 9660 part that holds
nothing but a note ("This disc contains a UDF file system"); such a disc looks unreadable, or read and empty.

  python udf_tree_walk.py <url>          # print the tree (http(s) address of an .iso/.mdf/.img/.nrg image)
  python udf_tree_walk.py <url> --sum    # only the count, the total size and the largest files

Understands UDF 1.02 to 2.60 on closed media: plain and sparable partitions and the metadata partition of 2.50;
sectors of 2048 bytes, or of 2352/2448 with their headers. Packet-written discs with a virtual allocation table are named as such, not read.
Stdlib only."""
import http.client, struct, sys, time, urllib.parse
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'dispel-preservation/udf-tree-probe (lost-media research; 1 req/s)'}
CHUNK = 256 * 1024
_CONN = {}


def rng(url, start, n):
    """One Range request over a connection that is kept open; follows redirects."""
    p = urllib.parse.urlsplit(url)
    for k in range(4):
        try:
            c = _CONN.get(p.netloc)
            if c is None:
                c = _CONN[p.netloc] = http.client.HTTPSConnection(p.netloc, timeout=20 + 10 * k)
            c.request('GET', p.path + ('?' + p.query if p.query else ''), headers=dict(UA, Range='bytes=%d-%d' % (start, start + n - 1)))
            r = c.getresponse()
            if r.status in (301, 302, 307, 308):
                r.read()
                return rng(urllib.parse.urljoin(url, r.getheader('Location')), start, n)
            if r.status == 206:
                return r.read()
            r.read()
            if r.status in (401, 403, 404, 416):
                raise OSError('HTTP %d' % r.status)
            raise ConnectionError('HTTP %d' % r.status)
        except (OSError, http.client.HTTPException) as e:
            if 'HTTP 4' in str(e) or k == 3:
                raise
        c = _CONN.pop(p.netloc, None)
        if c:
            c.close()
        time.sleep(2 + 3 * k)


class Image:
    """Logical sectors of 2048 bytes out of an image, read in pieces of 256 KB and kept."""

    def __init__(self, url, fetch=rng, keep=160):
        self.url, self.fetch, self.keep, self.have, self.requests = url, fetch, keep, {}, 0
        head = self.raw(0, 16 * 2448 + 6 * 2448)
        self.ss, self.hdr = 2048, 0
        if head[:12] == b'\x00' + b'\xff' * 10 + b'\x00':
            self.ss = 2448 if head[2448:2460] == head[:12] and head[2352:2364] != head[:12] else 2352
            self.hdr = 24 if head[15] == 2 else 16

    def raw(self, start, n):
        out = b''
        for k in range(start // CHUNK, (start + n - 1) // CHUNK + 1):
            if k not in self.have:
                if len(self.have) >= self.keep:
                    self.have.pop(next(iter(self.have)))
                self.have[k] = self.fetch(self.url, k * CHUNK, CHUNK)
                self.requests += 1
                time.sleep(.05)
            out += self.have[k]
        a = start - start // CHUNK * CHUNK
        return out[a:a + n]

    def read(self, sector, n):
        if self.ss == 2048:
            return self.raw(sector * 2048, n)
        k = (n + 2047) // 2048
        b = self.raw(sector * self.ss, k * self.ss)
        return b''.join(b[i * self.ss + self.hdr:i * self.ss + self.hdr + 2048] for i in range(k))[:n]


def _tag(b):
    return struct.unpack_from('<H', b)[0] if len(b) >= 16 else 0


def _name(b):
    if not b:
        return ''
    return b[1:].decode('utf-16-be', 'replace') if b[0] == 16 else b[1:].decode('latin-1')


def _stamp(b):
    _, y, mo, d, h, mi = struct.unpack_from('<Hh4B', b)
    return '%04d-%02d-%02d %02d:%02d' % (y, mo, d, h, mi) if mo else ''


class Volume:
    def __init__(self, img):
        self.img = img
        a = img.read(256, 512)
        if _tag(a) != 2:
            raise ValueError('no UDF anchor at sector 256')
        length, loc = struct.unpack_from('<2I', a, 16)
        start, lvd = {}, None
        for k in range(min(length // 2048, 64)):
            d = img.read(loc + k, 2048); t = _tag(d)
            if t == 5:
                start[struct.unpack_from('<H', d, 22)[0]] = struct.unpack_from('<I', d, 188)[0]
            elif t == 6:
                lvd = d
            elif t in (0, 8):
                break
        if lvd is None or not start:
            raise ValueError('UDF volume descriptors incomplete')
        self.bs = struct.unpack_from('<I', lvd, 212)[0]
        if self.bs != 2048:
            raise ValueError('UDF block size %d' % self.bs)
        self.label = _name(lvd[84:84 + 128][:lvd[84 + 127]])
        self.maps = []; p = 440
        for _ in range(struct.unpack_from('<I', lvd, 268)[0]):
            kind, ln = lvd[p], lvd[p + 1]
            if kind == 1:
                self.maps.append(('plain', start[struct.unpack_from('<H', lvd, p + 4)[0]]))
            else:
                ident = lvd[p + 5:p + 28].rstrip(b'\0').decode('latin-1'); base = start[struct.unpack_from('<H', lvd, p + 38)[0]]
                if 'Metadata' in ident:
                    self.maps.append(('meta', base, struct.unpack_from('<I', lvd, p + 40)[0], struct.unpack_from('<I', lvd, p + 44)[0]))
                elif 'Sparable' in ident:
                    self.maps.append(('plain', base))
                else:
                    raise ValueError('UDF partition of kind "%s"' % ident)
            p += ln
        self.meta = {}
        for i, m in enumerate(self.maps):
            if m[0] == 'meta':
                for loc in m[2:4]:                                      # the metadata file, then its mirror
                    fe = self.img.read(m[1] + loc, 2048)
                    if _tag(fe) in (261, 266):
                        self.meta[i] = [(m[1] + b, n) for _, b, n in self.extents(fe, None)]; break
                else:
                    raise ValueError('UDF metadata file not found')
        self.fsd = struct.unpack_from('<IIH', lvd, 248)

    def sector(self, part, block):
        m = self.maps[part]
        if m[0] == 'plain':
            return m[1] + block
        for s, n in self.meta[part]:
            k = (n + 2047) // 2048
            if block < k:
                return s + block
            block -= k
        raise ValueError('block outside the metadata file')

    def extents(self, fe, part):
        """(partition, block, bytes) of a file entry's data; data kept inside the entry itself come as bytes."""
        ext = _tag(fe) == 266; ea, ad = struct.unpack_from('<2I', fe, 208 if ext else 168); p = (216 if ext else 176) + ea
        how = struct.unpack_from('<H', fe, 34)[0] & 7; out = []
        if how == 3:
            return fe[p:p + ad]
        while True:
            end = min(p + ad, len(fe)); more = None
            while p + (16 if how == 1 else 8) <= end:
                n, b = struct.unpack_from('<2I', fe, p); q = struct.unpack_from('<H', fe, p + 8)[0] if how == 1 else part; p += 16 if how == 1 else 8
                kind, n = n >> 30, n & 0x3fffffff
                if not n:
                    break
                if kind == 3:                                           # the list goes on in another block
                    more = (q, b); break
                if kind == 0:
                    out.append((q, b, n))
            if not more or len(out) > 20000:
                return out
            fe = self.img.read(self.sector(*more) if more[0] is not None else more[1], 2048); ad = struct.unpack_from('<I', fe, 20)[0]; p = 24

    def content(self, fe, part, size):
        x = self.extents(fe, part)
        if isinstance(x, bytes):
            return x[:size]
        return b''.join(self.img.read(self.sector(q, b), n) for q, b, n in x)[:size]

    def entry(self, icb):
        n, block, part = icb
        return self.img.read(self.sector(part, block), 2048), part

    def walk(self, limit=80000):
        f = self.img.read(self.sector(self.fsd[2], self.fsd[1]), 2048)
        if _tag(f) != 256:
            raise ValueError('no UDF file set')
        out, seen, stack = [], set(), [('', struct.unpack_from('<IIH', f, 400))]
        while stack and len(out) < limit:
            path, icb = stack.pop()
            if icb[1:] in seen:
                continue
            seen.add(icb[1:]); fe, part = self.entry(icb)
            if _tag(fe) not in (261, 266):
                continue
            data = self.content(fe, part, struct.unpack_from('<Q', fe, 56)[0]); p = 0
            while p + 38 <= len(data):
                if _tag(data[p:p + 16]) != 257:
                    break
                flags, ln = data[p + 18], data[p + 19]; child = struct.unpack_from('<IIH', data, p + 20); iu = struct.unpack_from('<H', data, p + 36)[0]
                name = _name(data[p + 38 + iu:p + 38 + iu + ln]); p += (38 + iu + ln + 3) // 4 * 4
                if flags & 0x0c:                                        # deleted, or the way up
                    continue
                full = path + '/' + name if path else name
                e, _ = self.entry(child); t = _tag(e)
                when = _stamp(e[92:104] if t == 266 else e[84:96]) if t in (261, 266) else ''
                if flags & 2:
                    stack.append((full, child)); out.append((full + '/', when, 0))
                else:
                    out.append((full, when, struct.unpack_from('<Q', e, 56)[0] if t in (261, 266) else 0))
        return out


def tree(url, fetch=rng):
    """Same answer as iso_tree_walk.tree(): ({'entries': [(path, date, size)]}, None) or (None, reason)."""
    try:
        img = Image(url, fetch); v = Volume(img); e = v.walk()
        return {'entries': e, 'label': v.label, 'requests': img.requests}, None
    except (ValueError, struct.error, KeyError, IndexError) as x:
        return None, str(x)[:100] or type(x).__name__


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    t, err = tree(sys.argv[1])
    if t is None:
        sys.exit('not read: ' + err)
    E = t['entries']
    print('label %r, %d entries, %d bytes in files, %d requests' % (t['label'], len(E), sum(x[2] for x in E), t['requests']))
    for name, when, size in (sorted(E, key=lambda x: -x[2])[:25] if '--sum' in sys.argv else E):
        print('%-16s %12d  %s' % (when, size, name))
