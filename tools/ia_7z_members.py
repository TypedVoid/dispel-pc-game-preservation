#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ia_7z_members.py — the complete member list of a 7z file on the Internet Archive, read over HTTP without downloading the file.

The site's own listing of a 7z file (.../download/<item>/<file>.7z/) often breaks off at the first large member: of "log, disc image,
scans" it shows the log alone, and a sweep over listings then files the archive as one without a disc. The archive's own header names
everything. It lies at the end of the file and takes three small range requests.

  python ia_7z_members.py <item>                 every 7z file of the item
  python ia_7z_members.py <item> <file.7z>       one of them

Also a module: open_archive(url) -> Archive with .members [(name, size, date)] and .open(name), a stream that unpacks one member from its
start on, in memory. ia_packed_disc_read.py uses it to read the directory of a disc image. A member that stands behind others in a solid
block can only be reached by unpacking those first (Archive.before(name) says how many bytes that is).
Not supported: encrypted headers, split files (.7z.001), PPMd and BCJ2.
Stdlib only. Written 2026-12-24 after the site's listings turned out to hide discs from our sweeps (IA-PACKED-2612)."""
import bz2, json, lzma, re, struct, sys, time, urllib.parse, urllib.request, zlib

UA = {'User-Agent': 'dispel-preservation/1.0 (lost-media research)'}
MB = 1 << 20
AES, X86, COPY = '06f10701', ('03030103', '04'), '00'


class NotReadable(OSError):
    pass


def fetch(url, start, length):
    """(bytes, address after redirects) of one range of a remote file."""
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=dict(UA, Range='bytes=%d-%d' % (start, start + length - 1))), timeout=60) as r:
                if r.status != 206 and start:
                    raise NotReadable('the server ignores ranges')
                return r.read(length), r.url
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 404, 416) or attempt == 3:
                raise
        except OSError:
            if attempt == 3:
                raise
        time.sleep(2 + 3 * attempt)


class Reader:
    """The 7z header's number formats."""
    def __init__(self, data):
        self.data, self.at = data, 0

    def byte(self):
        self.at += 1
        return self.data[self.at - 1]

    def take(self, n):
        if self.at + n > len(self.data):
            raise NotReadable('broken header')
        self.at += n
        return self.data[self.at - n:self.at]

    def number(self):
        first, mask, value = self.byte(), 0x80, 0
        for k in range(8):
            if not first & mask:
                return value | (first & (mask - 1)) << 8 * k
            value |= self.byte() << 8 * k
            mask >>= 1
        return value

    def bits(self, n):
        data = self.take((n + 7) // 8)
        return [bool(data[k // 8] & 0x80 >> k % 8) for k in range(n)]

    def bits_or_all(self, n):
        return [True] * n if self.byte() else self.bits(n)


class Folder:
    """One block of packed data: its coders, how they are chained, and the sizes they unpack to."""
    def __init__(self, r):
        self.coders, inputs, self.outputs, self.sizes, self.checked = [], 0, 0, [], False
        for _ in range(r.number()):
            flags = r.byte()
            coder, i, o = r.take(flags & 15).hex(), 1, 1
            if flags & 16:
                i, o = r.number(), r.number()
            self.coders.append((coder, r.take(r.number()) if flags & 32 else b''))
            inputs, self.outputs = inputs + i, self.outputs + o
        self.bound = [(r.number(), r.number()) for _ in range(self.outputs - 1)]
        self.packed = inputs - len(self.bound)
        if self.packed > 1:
            for _ in range(self.packed):
                r.number()

    @property
    def size(self):
        inner = {o for _, o in self.bound}
        return next(s for k, s in reversed(list(enumerate(self.sizes))) if k not in inner)

    def decoder(self):
        """A function that turns the next piece of packed data into unpacked data."""
        main = [c for c in self.coders if c[0] not in X86]
        if len(main) != 1:
            raise NotReadable('packed with ' + '+'.join(c for c, _ in self.coders))
        (coder, p), chain = main[0], [{'id': lzma.FILTER_X86}] if len(self.coders) > 1 else []
        if coder == COPY:
            return lambda data: data
        if coder == '030101':
            chain.append({'id': lzma.FILTER_LZMA1, 'dict_size': max(struct.unpack('<I', p[1:5])[0], 4096), 'lc': p[0] % 9, 'lp': p[0] // 9 % 5, 'pb': p[0] // 45})
        elif coder == '21':
            chain.append({'id': lzma.FILTER_LZMA2, 'dict_size': (2 | p[0] & 1) << p[0] // 2 + 11})
        elif coder == '040108':
            return zlib.decompressobj(-15).decompress
        elif coder == '040202':
            return bz2.BZ2Decompressor().decompress
        else:
            raise NotReadable('encrypted' if coder == AES else 'packed with ' + coder)
        return lzma.LZMADecompressor(lzma.FORMAT_RAW, filters=chain).decompress


class Streams:
    """Where the blocks lie in the file and which member sizes they hold."""
    def __init__(self, r=None):
        self.start, self.packed, self.folders, self.counts, self.sizes = 0, [], [], [], []
        section, split = r.byte() if r else 0, False
        while section:
            if section == 6:
                self.start, n = r.number(), r.number()
                while (k := r.byte()):
                    if k == 9:
                        self.packed = [r.number() for _ in range(n)]
                    else:
                        r.take(4 * sum(r.bits_or_all(n)))
            elif section == 7:
                r.byte()
                n = r.number()
                r.byte()
                self.folders = [Folder(r) for _ in range(n)]
                while (k := r.byte()):
                    if k == 12:
                        for f in self.folders:
                            f.sizes = [r.number() for _ in range(f.outputs)]
                    else:
                        flags = r.bits_or_all(n)
                        r.take(4 * sum(flags))
                        for f, flag in zip(self.folders, flags):
                            f.checked = flag
            elif section == 8:
                self.counts, split, k = [1] * len(self.folders), True, r.byte()
                if k == 13:
                    self.counts, k = [r.number() for _ in self.folders], r.byte()
                for f, n in zip(self.folders, self.counts):
                    if n:
                        part = [r.number() for _ in range(n - 1)] if k == 9 else []
                        self.sizes += part + [f.size - sum(part)]
                if k == 9:
                    k = r.byte()
                while k:
                    r.take(4 * sum(r.bits_or_all(sum(n for f, n in zip(self.folders, self.counts) if n != 1 or not f.checked))))
                    k = r.byte()
            else:
                raise NotReadable('unknown part %d in the header' % section)
            section = r.byte()
        if not split:
            self.counts, self.sizes = [1] * len(self.folders), [f.size for f in self.folders]


class Archive:
    def __init__(self, url):
        head, self.url = fetch(url, 0, 32)
        if head[:6] != b"7z\xbc\xaf'\x1c":
            raise NotReadable('not a 7z file')
        offset, length = struct.unpack('<QQ', head[12:28])
        self.size, self.streams, self.members, self._real, self._index = 32 + offset + length, Streams(), [], [], None
        r = Reader(fetch(self.url, 32 + offset, length)[0] if length else b'\0')
        kind = r.byte()
        while kind == 0x17:                                    # the header itself is packed
            s = Streams(r)
            f = s.folders[0]
            r = Reader(f.decoder()(fetch(self.url, 32 + s.start, s.packed[0])[0])[:f.size])
            kind = r.byte()
        while kind and r.at < len(r.data) and (part := r.byte()):
            if part == 2:
                while r.number():
                    r.take(r.number())
            elif part == 3:
                Streams(r)
            elif part == 4:
                self.streams = Streams(r)
            elif part == 5:
                self._files(r)
            else:
                raise NotReadable('unknown part %d in the header' % part)

    def _files(self, r):
        n = r.number()
        names, empty, dates = [''] * n, [False] * n, [''] * n
        while (k := r.number()):
            data = r.take(r.number())
            if k == 17:
                names = data[1:].decode('utf-16-le', 'replace').split('\0')[:n]
            elif k == 14:
                empty = Reader(data).bits(n)
            elif k == 20:
                t = Reader(data)
                known = t.bits_or_all(n)
                t.byte()
                for i in range(n):
                    if known[i]:
                        dates[i] = time.strftime('%Y-%m-%d', time.gmtime(max(0, struct.unpack('<Q', t.take(8))[0] // 10**7 - 11644473600)))
        sizes = iter(self.streams.sizes)
        self.members = [(name, next(sizes, 0), date) for name, none, date in zip(names, empty, dates) if not none]

    def _place(self, name):
        """(block, bytes ahead of the member inside the block, its size)"""
        if self._index is None:                                # made once: some archives hold a hundred thousand members
            self._index, k = {}, 0
            for block, n in enumerate(self.streams.counts):
                ahead = 0
                for member, size in zip(self.members[k:k + n], self.streams.sizes[k:k + n]):
                    self._index.setdefault(member[0], (block, ahead, size))
                    ahead += size
                k += n
        if name not in self._index:
            raise NotReadable('no such member')
        return self._index[name]

    def before(self, name):
        return self._place(name)[1]

    def open(self, name, step=2 * MB):
        return Member(self, *self._place(name), step)


class Member:
    """A read-only stream over one member, unpacked in memory from its start on; read(n) gives up to n bytes and b'' at the end."""
    def __init__(self, archive, block, ahead, size, step):
        s = archive.streams
        first = sum(f.packed for f in s.folders[:block])
        self.url, self.at, self.left = archive.url, 32 + s.start + sum(s.packed[:first]), s.packed[first]
        self.unpack, self.skip, self.rest, self.step, self.have, self.fetched = s.folders[block].decoder(), ahead, size, step, b'', 0

    def read(self, n):
        while not self.have and self.left and self.rest:
            data = fetch(self.url, self.at, min(self.step, self.left))[0]
            self.at, self.left, self.fetched = self.at + len(data), self.left - len(data), self.fetched + len(data)
            out = self.unpack(data)
            self.have, self.skip = out[self.skip:], max(0, self.skip - len(out))
        out, self.have = self.have[:min(n, self.rest)], self.have[n:]
        self.rest -= len(out)
        return out

    def close(self):
        self.have = b''


def open_archive(url):
    return Archive(url)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        return print(__doc__)
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    item, names = sys.argv[1], sys.argv[2:]
    if not names:
        with urllib.request.urlopen(urllib.request.Request('https://archive.org/metadata/' + urllib.parse.quote(item), headers=UA), timeout=60) as r:
            names = [f['name'] for f in json.load(r).get('files', []) if re.search(r'\.7z$', f['name'], re.I)]
    for name in names:
        try:
            a = open_archive('https://archive.org/download/%s/%s' % (urllib.parse.quote(item), urllib.parse.quote(name)))
        except (OSError, lzma.LZMAError, IndexError, struct.error) as e:
            print('%s: not readable (%s)' % (name, e))
            continue
        print('%s: %.0f MB, %d members' % (name, a.size / 1e6, len(a.members)))
        for member, size, date in a.members:
            print('  %-10s %12d  %s' % (date, size, member))


if __name__ == '__main__':
    main()
