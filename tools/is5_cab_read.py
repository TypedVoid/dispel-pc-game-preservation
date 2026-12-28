"""What does an InstallShield 5 disc install - and which of those files does the game never name?

The Korean and Polish Dispel discs keep the game in DATA1S\\DATA1.CAB (sprites in 5-6-5 colour) and
DATA2F\\DATA1.CAB (5-5-5 colour), so a scan of the disc shows nothing. This script reads the cabinet straight
from a local disc image (ISO, raw 2352-byte BIN / MDF / IMG, and MDX when its data are stored uncompressed),
read-only, and can
  (1) list every file with its folder and size;
  (2) list the "orphans": files whose name occurs neither in Dispel.exe nor in any data table. Names that the
      program builds at run time (maps, numbered armour, faces) show up here too - judge the groups, not the lines;
  (3) extract files, and turn .spr sprites into PNG (needs Pillow);
  (4) write a manifest: path, size, MD5 and the date the cabinet keeps for every file. The date is that of the
      file on the maker's machine, so it tells what already existed when an earlier build was made.

    python is5_cab_read.py <image>                                   # summary per cabinet
    python is5_cab_read.py <image> --list "menu"                     # files whose folder or name matches
    python is5_cab_read.py <image> --orphans
    python is5_cab_read.py <image> --extract "^Menu/M" --out <dir> --png
    python is5_cab_read.py <image> --manifest <file.tsv>
"""
import argparse, hashlib, os, re, struct, sys, zlib
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
GEOMETRIES = ((2048, 0), (2352, 16), (2352, 24), (2448, 16), (2448, 24))
NOT_TABLES = ('.spr', '.snf', '.map', '.gtl', '.btl', '.avi', '.bmp', '.img')


class Img:
    """ISO9660 inside a plain or raw image; `base` is found by itself for containers with a header (MDX)."""
    def __init__(self, path):
        self.f = open(path, 'rb')
        head = self.f.read(8 << 20); at = head.find(b'\x01CD001')
        while at >= 0:
            for size, off in GEOMETRIES:
                base = at - off - 16 * size
                if base < 0:
                    continue
                self.base, self.size, self.off = base, size, off
                if self.sector(16)[1:6] == b'CD001' and self.sector(17)[1:6] == b'CD001':
                    return
            at = head.find(b'\x01CD001', at + 1)
        raise SystemExit('no ISO9660 volume found in %s' % path)

    def sector(self, lba):
        self.f.seek(self.base + lba * self.size + self.off); return self.f.read(2048)

    def read(self, lba, start, length):
        first = start // 2048; last = (start + length + 2047) // 2048
        return b''.join(self.sector(lba + i) for i in range(first, last))[start % 2048:start % 2048 + length]

    def files(self, lba=None, size=None, path=''):
        if lba is None:
            root = self.sector(16)[156:190]; lba, size = struct.unpack_from('<I', root, 2)[0], struct.unpack_from('<I', root, 10)[0]
        data = self.read(lba, 0, size); i = 0
        while i < len(data):
            n = data[i]
            if not n:
                i = (i // 2048 + 1) * 2048; continue
            rec = data[i:i + n]; i += n; name = rec[33:33 + rec[32]]
            if name in (b'\0', b'\1'):
                continue
            ext, length = struct.unpack_from('<I', rec, 2)[0], struct.unpack_from('<I', rec, 10)[0]
            full = path + name.decode('latin1').split(';')[0]
            if rec[25] & 2:
                yield from self.files(ext, length, full + '/')
            else:
                yield full, ext, length


class Cab:
    """InstallShield 5 cabinet with its header in front of the data (no separate .hdr)."""
    def __init__(self, img, lba, size):
        self.img, self.lba, self.size = img, lba, size
        head = self.read(0, min(size, 4 << 20)); assert head[:4] == b'ISc(', 'not an InstallShield cabinet'
        self.head = head; desc = struct.unpack_from('<I', head, 12)[0]
        table = desc + struct.unpack_from('<I', head, desc + 12)[0]
        dirs, count = struct.unpack_from('<I', head, desc + 28)[0], struct.unpack_from('<I', head, desc + 40)[0]
        offsets = struct.unpack_from('<%dI' % (dirs + count), head, table)
        folders = [self.text(table + o) for o in offsets[:dirs]]; self.files = []; self.dates = []
        for o in offsets[dirs:]:
            name, folder, flags, full, packed = struct.unpack_from('<IIHII', head, table + o)
            start = struct.unpack_from('<I', head, table + o + 38)[0]; name = self.text(table + name)
            if name and folder < dirs:
                self.files.append(((folders[folder].replace('\\', '/') + '/' + name).lstrip('/'), flags, full, packed, start))
                day, clock = struct.unpack_from('<H2xH', head, table + o + 22)
                self.dates.append('%04d-%02d-%02d %02d:%02d' % ((day >> 9) + 1980, day >> 5 & 15, day & 31, clock >> 11, clock >> 5 & 63))

    def read(self, start, length):
        return self.img.read(self.lba, start, min(length, self.size - start))

    def text(self, at):
        end = self.head.find(b'\0', at)
        return self.head[at:end].decode('cp949', 'replace') if 0 < at < end else ''

    def get(self, entry):
        path, flags, full, packed, start = entry; data = self.read(start, packed)
        if not flags & 4:
            return data[:full]
        out = bytearray(); i = 0
        while i + 2 <= len(data) and len(out) < full:
            n = struct.unpack_from('<H', data, i)[0]; out += zlib.decompressobj(-15).decompress(data[i + 2:i + 2 + n]); i += 2 + n
        return bytes(out)


def sprite(data, sixteen):
    """Frames of a .spr file as Pillow images."""
    from PIL import Image
    count = struct.unpack_from('<I', data, 276)[0]; at = 284; frames = []
    while at + 44 < len(data) and len(frames) < count:
        w, h, pixels = struct.unpack_from('<3I', data, at + 32)
        if not (0 < w <= 640 and 0 < h <= 480 and w * h == pixels):
            at += 4; continue
        raw = struct.unpack_from('<%dH' % pixels, data, at + 44); im = Image.new('RGB', (w, h))
        im.putdata([(p >> 11 << 3, (p >> 5 & 63) << 2, (p & 31) << 3) if sixteen else ((p >> 10 & 31) << 3, (p >> 5 & 31) << 3, (p & 31) << 3) for p in raw])
        frames.append(im); at += 44 + 2 * pixels
    return frames


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('image'); ap.add_argument('--list', metavar='REGEX'); ap.add_argument('--orphans', action='store_true')
    ap.add_argument('--extract', metavar='REGEX'); ap.add_argument('--out', default='cab_files'); ap.add_argument('--png', action='store_true')
    ap.add_argument('--manifest', metavar='TSV', help='write path, size, date and MD5 of every file (some minutes)')
    ap.add_argument('--colour', choices=('555', '565'), help='pixel format for --png (default: 565 for DATA1S, 555 for DATA2F)')
    a = ap.parse_args(); img = Img(a.image); rows = []
    for path, lba, size in img.files():
        if not path.upper().endswith('/DATA1.CAB'):
            continue
        cab = Cab(img, lba, size); print('\n== %s: %d files, %d bytes unpacked' % (path, len(cab.files), sum(f[2] for f in cab.files)))
        if a.list:
            for f in cab.files:
                if re.search(a.list, f[0], re.I):
                    print('%10d  %s' % (f[2], f[0]))
        if a.orphans:
            tables = [f for f in cab.files if not f[0].lower().endswith(NOT_TABLES)]
            text = b'\n'.join(cab.get(f).lower() for f in tables); groups = {}
            for f in cab.files:
                folder, _, name = f[0].rpartition('/'); g = groups.setdefault(folder, [0, []]); g[0] += 1
                if name.lower().encode('cp949', 'replace') not in text:
                    g[1].append(name)
            print('searched %d tables and programs, %d bytes' % (len(tables), len(text)))
            for folder in sorted(groups):
                if groups[folder][1]:
                    print('[%s] %d of %d: %s' % (folder or 'root', len(groups[folder][1]), groups[folder][0], ', '.join(groups[folder][1])))
        if a.extract:
            sixteen = a.colour == '565' if a.colour else '1S' in path.upper()
            for f in cab.files:
                if re.search(a.extract, f[0], re.I):
                    data = cab.get(f); assert len(data) == f[2], f[0]
                    target = os.path.join(a.out, path.split('/')[0], *f[0].split('/')); os.makedirs(os.path.dirname(target), exist_ok=True)
                    open(target, 'wb').write(data)
                    if a.png and target.lower().endswith('.spr'):
                        for n, im in enumerate(sprite(data, sixteen)):
                            im.save('%s_%d.png' % (target[:-4], n))
                    print('extracted', target)
        if a.manifest:
            for f, date in zip(cab.files, cab.dates):
                data = cab.get(f); assert len(data) == f[2], f[0]
                rows.append((path.split('/')[0], f[0], str(f[2]), date, hashlib.md5(data).hexdigest()))
    if a.manifest:
        with open(a.manifest, 'w', encoding='utf-8', newline='\n') as out:
            out.write('cabinet\tpath\tsize\tdate\tmd5\n' + ''.join('\t'.join(r) + '\n' for r in rows))
        print('\n%d files written to %s' % (len(rows), a.manifest))


if __name__ == '__main__':
    main()
