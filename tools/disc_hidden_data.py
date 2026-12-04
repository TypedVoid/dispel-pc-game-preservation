"""What is on a disc image that its file system does not show? Local images, read-only.

For each image the script walks ISO9660 (and Joliet), marks every sector that a file, a directory, a
path table or a volume descriptor uses, and then reports
  (1) non-zero sectors inside the volume that nothing references - hidden or deleted data, earlier sessions;
  (2) non-zero file slack - the unused tail of a file's last sector;
  (3) what lies beyond the volume - audio tracks, extra data sectors;
  (4) identification strings anywhere in the raw image (edit KEYS for another hunt).
Plain 2048-byte images and raw 2352 / 2336 / 2448-byte images (Mode 1 and Mode 2) are read; container
formats such as MDX are not.

    python disc_hidden_data.py <image> [<image> ...]
"""
import mmap, os, re, struct, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SYNC = b'\x00' + b'\xff' * 10 + b'\x00'
ZERO = bytes(2048)
SIGS = [(b'MZ', 'exe'), (b'RIFF', 'riff'), (b'BM', 'bmp?'), (b'PK\x03\x04', 'zip'), (b'Rar!', 'rar'), (b'MSCF', 'cab'), (b'ISc(', 'is-cab'),
        (b'\x89PNG', 'png'), (b'GIF8', 'gif'), (b'\xff\xd8\xff', 'jpg'), (b'ID3', 'mp3'), (b'OggS', 'ogg'), (b'%PDF', 'pdf'), (b'{\\rtf', 'rtf')]
KEYS = re.compile(rb'Dispel_Eng|demo000\d\d|DEMO VERSION|Demo Version|demo version|there is a room at|Goddess of Fortune|D:\\e2\\|d:\\e2\\|E2Soft\\|english\\dispel|Acclaim|ACCLAIM|\xb5\xa5\xb8\xf0\xb9\xf6\xc1\xaf|\xc3\xbc\xc7\xe8\xc6\xc7')


def geometry(f, size):
    f.seek(0); b = f.read(16)
    if b[:12] == SYNC:
        return 2352, (16 if b[15] == 1 else 24)
    for ss, off in ((2048, 0), (2352, 16), (2352, 24), (2336, 8), (2448, 16)):
        f.seek(16 * ss + off); c = f.read(6)
        if c[1:6] == b'CD001':
            return ss, off
    return None, None


class Img:
    def __init__(self, path):
        self.f = open(path, 'rb'); self.size = os.path.getsize(path)
        self.ss, self.off = geometry(self.f, self.size)
        self.n = self.size // self.ss if self.ss else 0

    def sec(self, lba, count=1):
        out = bytearray()
        for i in range(count):
            self.f.seek((lba + i) * self.ss + self.off); out += self.f.read(2048)
        return bytes(out)


def walk(img, root_lba, root_len, used, files, joliet):
    stack = [(root_lba, root_len, '')]; seen = set()
    while stack:
        lba, ln, path = stack.pop()
        if (lba, ln) in seen or lba <= 0 or lba >= img.n:
            continue
        seen.add((lba, ln))
        nsec = (ln + 2047) // 2048
        for s in range(lba, min(lba + nsec, img.n)):
            used[s] = 2
        data = img.sec(lba, nsec); i = 0
        while i < len(data):
            L = data[i]
            if L == 0:
                i = (i // 2048 + 1) * 2048; continue
            rec = data[i:i + L]; i += L
            if len(rec) < 34:
                continue
            ext = struct.unpack_from('<I', rec, 2)[0]; sz = struct.unpack_from('<I', rec, 10)[0]
            flags = rec[25]; nl = rec[32]; nm = rec[33:33 + nl]
            if nm in (b'\x00', b'\x01'):
                continue
            try:
                name = nm.decode('utf-16-be') if joliet else nm.decode('latin-1')
            except Exception:
                name = repr(nm)
            name = name.split(';')[0]
            if flags & 2:
                stack.append((ext, sz, path + name + '/'))
            else:
                files.append((path + name, ext, sz))
                for s in range(ext, min(ext + (sz + 2047) // 2048, img.n)):
                    if used[s] == 0:
                        used[s] = 1


def strings(b, minlen=6):
    return [m.group(0).decode('latin-1') for m in re.finditer(rb'[\x20-\x7e]{%d,}' % minlen, b)]


def run(path):
    print('=' * 100); print(path)
    img = Img(path)
    print('size %d B | sector %s | user-data offset %s | sectors %d' % (img.size, img.ss, img.off, img.n))
    if not img.ss:
        print('  no ISO9660 volume recognised'); return
    pvd = img.sec(16)
    vss = struct.unpack_from('<I', pvd, 80)[0]
    volid = pvd[40:72].decode('latin-1').strip(); created = pvd[813:830].decode('latin-1')
    app = pvd[574:702].decode('latin-1').strip(); prep = pvd[446:574].decode('latin-1').strip(); pub = pvd[318:446].decode('latin-1').strip()
    print('volume "%s" | volume sectors %d (%.1f MB) | created %s | publisher "%s" | preparer "%s" | application "%s"' % (volid, vss, vss * 2048 / 1e6, created, pub, prep, app[:60]))
    limit = min(vss, img.n)
    used = bytearray(img.n)
    for s in range(0, 16):
        used[s] = 3
    files = []
    d = 16
    while d < min(64, img.n):
        vd = img.sec(d); used[d] = 3
        t = vd[0]
        if vd[1:6] != b'CD001' or t == 255:
            break
        if t in (1, 2):
            joliet = t == 2 and vd[88:91] in (b'%/@', b'%/C', b'%/E')
            rl = struct.unpack_from('<I', vd, 158)[0]; rs = struct.unpack_from('<I', vd, 166)[0]
            pts = struct.unpack_from('<I', vd, 132)[0]
            for loc in (struct.unpack_from('<I', vd, 140)[0], struct.unpack_from('<I', vd, 144)[0], struct.unpack_from('>I', vd, 148)[0], struct.unpack_from('>I', vd, 152)[0]):
                if 0 < loc < img.n:
                    for s in range(loc, min(loc + (pts + 2047) // 2048, img.n)):
                        used[s] = 3
            fl = []
            walk(img, rl, rs, used, fl, joliet)
            print('  descriptor %d type %d%s: %d files' % (d, t, ' (Joliet)' if joliet else '', len(fl)))
            if len(fl) > len(files):
                files = fl
        d += 1
    # (1) unreferenced non-zero sectors inside the volume
    runs = []; cur = None; nz = 0; unref = 0
    CH = 512
    for base in range(0, limit, CH):
        cnt = min(CH, limit - base)
        img.f.seek(base * img.ss); raw = img.f.read(cnt * img.ss)
        for k in range(cnt):
            s = base + k
            if used[s]:
                if cur: runs.append(cur); cur = None
                continue
            unref += 1
            u = raw[k * img.ss + img.off:k * img.ss + img.off + 2048]
            if u != ZERO and u.strip(b'\x00'):
                nz += 1
                if cur and cur[0] + cur[1] == s:
                    cur[1] += 1
                else:
                    if cur: runs.append(cur)
                    cur = [s, 1, u[:48]]
            else:
                if cur: runs.append(cur); cur = None
    if cur: runs.append(cur)
    print('  (1) inside the volume: %d sectors referenced by nothing, of which non-zero: %d, in %d runs' % (unref, nz, len(runs)))
    for s, n, head in runs[:40]:
        sig = next((nm for sg, nm in SIGS if head.startswith(sg)), '')
        blk = img.sec(s, min(n, 8))
        st = strings(blk)[:6]
        print('      LBA %d +%d  %s %s | %s' % (s, n, head[:16].hex(), sig, ' | '.join(x[:50] for x in st)))
    if len(runs) > 40:
        print('      ... %d more runs' % (len(runs) - 40))
    # (2) file slack
    slack = 0; samples = []
    for name, ext, sz in files:
        r = sz % 2048
        if r and ext + sz // 2048 < img.n:
            tail = img.sec(ext + sz // 2048)[r:]
            if tail.strip(b'\x00'):
                slack += 1
                if len(samples) < 25:
                    samples.append((name, sz, len(tail), tail[:24].hex(), ' | '.join(x[:40] for x in strings(tail)[:4])))
    print('  (2) file slack: %d of %d files have non-zero bytes after their end' % (slack, len(files)))
    for smp in samples:
        print('      %s (%d B) tail %d B: %s | %s' % smp)
    # (3) beyond the volume
    extra = img.n - vss
    if extra > 0:
        datasec = 0; nonzero = 0; first_data = None
        for s in range(vss, img.n, 1 if extra < 4000 else max(1, extra // 4000)):
            img.f.seek(s * img.ss); b = img.f.read(img.ss)
            if img.ss >= 2352 and b[:12] == SYNC:
                datasec += 1
                if b[img.off:img.off + 2048].strip(b'\x00'):
                    nonzero += 1
                    if first_data is None: first_data = s
            elif img.ss == 2048 and b.strip(b'\x00'):
                nonzero += 1
                if first_data is None: first_data = s
        print('  (3) beyond the volume: %d sectors (%.1f MB raw); sampled: data-sync sectors %d, non-zero data sectors %d, first at %s' % (extra, extra * img.ss / 1e6, datasec, nonzero, first_data))
    else:
        print('  (3) the image ends with the volume (%d sectors short of it)' % (-extra) if extra < 0 else '  (3) the image ends exactly with the volume')
    # (4) identification strings over the whole image
    mm = mmap.mmap(img.f.fileno(), 0, access=mmap.ACCESS_READ)
    hits = {}
    for m in KEYS.finditer(mm):
        k = m.group(0)
        hits.setdefault(k, []).append(m.start())
    for k, pos in hits.items():
        owners = []
        for p in pos[:6]:
            lba = p // img.ss
            own = next((nm for nm, ext, sz in files if ext <= lba < ext + max(1, (sz + 2047) // 2048)), None)
            ctx = bytes(mm[max(0, p - 40):p + 90])
            owners.append('LBA %d in %s: %s' % (lba, own or '<no file>', re.sub(rb'[^\x20-\x7e]', b'.', ctx).decode('latin-1')))
        print('  (4) %r x%d' % (k, len(pos)))
        for o in owners:
            print('        ' + o)
    if not hits:
        print('  (4) no identification string anywhere in the image')
    mm.close()


for p in sys.argv[1:]:
    try:
        run(p)
    except Exception as e:
        import traceback; traceback.print_exc()
