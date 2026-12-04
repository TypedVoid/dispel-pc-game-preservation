#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ia_extract_folder.py — extract (or only hash) the files of one folder from a disc image on the Internet Archive
over HTTP ranges.
Works on plain ISO (2048) and raw images (2352 etc.): walks the ISO9660/Joliet tree with extents, then streams each
file's sectors. Nothing but the wanted files' sectors (and the first 16 MB with the directories) is read.
  python ia_extract_folder.py <item> <image file> <folder prefix> <out dir | -> [manifest.tsv]
  out dir '-' = hash only, store nothing.
Example (IDG's Dispel show on PC World Komputer 5A/2001):
  python ia_extract_folder.py pcwk-5a01 "PC World Komputer 5A-2001 (83).bin" "UWAGA! Nadchodzi!/" out/ manifest.tsv
Stdlib only; uses iso_tree_walk.py for geometry and Range reads. Treat extracted files as untrusted data."""
import hashlib, json, os, sys, time, urllib.parse, zlib
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_tree_walk as tw


def open_disc(url):
    buf = tw.rng(url, 0, tw.MB * 1024 * 1024)
    g = tw.geometry(buf)
    if not g:
        raise RuntimeError('no-iso9660')
    disc = tw.Disc(url, buf, *g)
    pvd = jol = None
    for k in range(16, 40):
        vd = disc.read(k, 2048)
        if vd[1:6] != b'CD001':
            break
        if vd[0] == 1 and pvd is None:
            pvd = vd
        elif vd[0] == 2 and vd[88:91] in (b'%/@', b'%/C', b'%/E'):
            jol = vd
        elif vd[0] == 255:
            break
    use = jol or pvd
    return disc, use, use is jol, pvd


def walk_ext(disc, root_rec, joliet):
    out = {}; stack = [('', root_rec)]; seen = set()
    while stack:
        path, rec = stack.pop()
        lba = int.from_bytes(rec[2:6], 'little'); size = int.from_bytes(rec[10:14], 'little')
        if lba in seen or size > 4_000_000:
            continue
        seen.add(lba)
        data = disc.read(lba, size)
        j = 0
        while j < len(data):
            L = data[j]
            if L == 0:
                j = ((j // 2048) + 1) * 2048; continue
            r = data[j:j + L]
            if len(r) < 34:
                break
            nl = r[32]; nm = r[33:33 + nl]; flags = r[25]
            if nm not in (b'\x00', b'\x01'):
                name = (nm.decode('utf-16-be', 'replace') if joliet else nm.decode('latin-1', 'replace')).split(';')[0]
                y, mo, dd, hh, mi, ss_, tz = r[18], r[19], r[20], r[21], r[22], r[23], int.from_bytes(r[24:25], 'little', signed=True)
                ts = '%04d-%02d-%02d %02d:%02d:%02d' % (1900 + y, mo, dd, hh, mi, ss_) if mo else ''
                full = path + '/' + name if path else name
                if flags & 2:
                    stack.append((full, r))
                else:
                    out[full] = (int.from_bytes(r[2:6], 'little'), int.from_bytes(r[10:14], 'little'), ts, tz, r[1], flags)
            j += L
    return out


def stream(disc, lba, size, sink, chunk_sectors=1024):
    """Feed the file's bytes to sink(bytes) in order."""
    nsec = (size + 2047) // 2048
    done = 0; left = size
    while done < nsec:
        n = min(chunk_sectors, nsec - done)
        start = disc.base + (lba + done) * disc.ss
        raw = None
        for attempt in range(4):
            try:
                raw = tw.rng(disc.url, start, n * disc.ss)
                if raw is not None and len(raw) == n * disc.ss:
                    break
            except Exception as e:
                err = e
            time.sleep(6)
        if raw is None or len(raw) != n * disc.ss:
            raise IOError('short read at sector %d' % (lba + done))
        if disc.ss == 2048:
            data = raw
        else:
            data = b''.join(raw[i * disc.ss + disc.hdr:i * disc.ss + disc.hdr + 2048] for i in range(n))
        data = data[:left]
        sink(data)
        left -= len(data); done += n
        time.sleep(0.3)


if __name__ == '__main__':
    if len(sys.argv) < 5 or sys.argv[1] in ('-h', '--help'):
        print(__doc__); sys.exit(0 if len(sys.argv) > 1 else 1)
    iid, image, prefix, outdir = sys.argv[1:5]
    manifest = sys.argv[5] if len(sys.argv) > 5 else None
    url = 'https://archive.org/download/%s/%s' % (urllib.parse.quote(iid), urllib.parse.quote(image))
    disc, use, joliet, pvd = open_disc(url)
    vol = pvd[40:72].decode('latin-1').strip() if pvd else ''
    created = pvd[813:829].decode('latin-1') if pvd else ''
    files = walk_ext(disc, use[156:190], joliet)
    want = sorted(p for p in files if p.startswith(prefix))
    print('image geometry ss=%d base=%d hdr=%d joliet=%s volume=%r created=%s | files on disc %d | wanted %d' % (
        disc.ss, disc.base, disc.hdr, joliet, vol, created, len(files), len(want)), flush=True)
    rows = []
    for p in want:
        lba, size, ts, tz, xattr, flags = files[p]
        hs = [hashlib.md5(), hashlib.sha1(), hashlib.sha256()]
        crc = [0]
        fh = None
        if outdir != '-':
            dst = os.path.join(outdir, *p[len(prefix):].strip('/').split('/'))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            fh = open(dst, 'wb')

        def sink(b):
            for h in hs:
                h.update(b)
            crc[0] = zlib.crc32(b, crc[0])
            if fh:
                fh.write(b)
        stream(disc, lba, size, sink)
        if fh:
            fh.close()
        row = [p, str(size), ts, 'lba=%d' % lba, '%08x' % (crc[0] & 0xFFFFFFFF), hs[0].hexdigest(), hs[1].hexdigest(), hs[2].hexdigest()]
        rows.append(row)
        print('\t'.join(row[:5]) + '\t' + row[5], flush=True)
    if manifest:
        with open(manifest, 'w', encoding='utf-8', newline='\n') as f:
            f.write('# item=%s image=%s volume=%s created=%s geometry=%d/%d\n' % (iid, image, vol, created, disc.ss, disc.hdr))
            f.write('path\tsize\tdisc_mtime\textent\tcrc32\tmd5\tsha1\tsha256\n')
            for r in rows:
                f.write('\t'.join(r) + '\n')
    print('total bytes', sum(int(r[1]) for r in rows), 'files', len(rows), flush=True)
