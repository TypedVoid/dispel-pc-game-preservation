#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""udf_name_scan.py — UDF-only disc images on IA (no ISO9660 volume): read file names and sizes from the UDF
structures over HTTP ranges.
Scans the first --mb MB for File Identifier Descriptors (tag 257) and File Entries (261/266); names matched against the
shared pattern, files of 300-420 MB listed. Names whose File Entry lies outside the buffer are reported without size.
  python udf_name_scan.py <item> <file> [mb]
Stdlib only. Found necessary 2026-11-25: iso_tree_walk.py reads ISO9660/Joliet only, and some uploads are UDF-only."""
import json, os, re, struct, sys, urllib.parse
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ia_listing_triage as T
import iso_tree_walk as tw
PAT = re.compile(T.PAT.pattern + r'|CHERNOKN|DEMO0001[2-7]|D[I1]SPEL', re.I)


def tag_ok(b, off):
    if off + 16 > len(b):
        return False
    s = (sum(b[off:off + 4]) + sum(b[off + 5:off + 16])) & 0xFF
    return s == b[off + 4]


def scan(iid, fname, mb=32):
    url = 'https://archive.org/download/%s/%s' % (urllib.parse.quote(iid), urllib.parse.quote(fname))
    buf = b''
    step = 16 * 1024 * 1024
    while len(buf) < mb * 1024 * 1024:
        part = tw.rng(url, len(buf), step)
        if not part:
            break
        buf += part
        if len(part) < step:
            break
    bs = 2048
    # partition start (Partition Descriptor, tag 5) and logical block size
    pstart = None
    for sec in range(16, min(len(buf) // bs, 4096)):
        off = sec * bs
        tid, ver = struct.unpack_from('<HH', buf, off)
        if tid == 5 and ver in (2, 3) and tag_ok(buf, off):
            pstart = struct.unpack_from('<I', buf, off + 188)[0]
            break
    names = []
    off = 0
    n = len(buf)
    while off + 40 <= n:
        if buf[off] == 0x01 and buf[off + 1] == 0x01 and buf[off + 2] in (2, 3) and buf[off + 3] == 0 and tag_ok(buf, off):
            ch = buf[off + 18]; lfi = buf[off + 19]
            lbn = struct.unpack_from('<I', buf, off + 24)[0]
            liu = struct.unpack_from('<H', buf, off + 36)[0]
            st = off + 38 + liu
            if lfi and st + lfi <= n and liu < 512:
                raw = buf[st:st + lfi]
                try:
                    name = raw[1:].decode('utf-16-be') if raw[0] == 16 else raw[1:].decode('latin-1')
                except Exception:
                    name = raw[1:].decode('latin-1', 'replace')
                names.append((name, bool(ch & 2), lbn))
            off += max(4, (38 + liu + lfi + 3) & ~3)
        else:
            off += 4
    out = []
    for name, isdir, lbn in names:
        size = None
        if pstart is not None and not isdir:
            fo = (pstart + lbn) * bs
            if fo + 64 <= n:
                tid = struct.unpack_from('<H', buf, fo)[0]
                if tid in (261, 266) and tag_ok(buf, fo):
                    size = struct.unpack_from('<Q', buf, fo + 56)[0]
        out.append((name, isdir, size))
    return {'bytes': len(buf), 'pstart': pstart, 'entries': out}


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] in ('-h', '--help'):
        print(__doc__); sys.exit(0 if len(sys.argv) > 1 else 1)
    iid, fname = sys.argv[1], sys.argv[2]
    mb = int(sys.argv[3]) if len(sys.argv) > 3 else 32
    r = scan(iid, fname, mb)
    ents = r['entries']
    files = [e for e in ents if not e[1]]
    nosize = [e for e in files if e[2] is None]
    print('%s | %s | read %d MB | partition start %s | names %d (dirs %d, files %d, files without size %d)' % (
        iid, fname, r['bytes'] // 1048576, r['pstart'], len(ents), len(ents) - len(files), len(files), len(nosize)))
    for name, isdir, size in ents:
        if PAT.search(name):
            print('  HIT', name, 'dir' if isdir else size)
    for name, isdir, size in files:
        if size and 300_000_000 <= size <= 420_000_000:
            print('  BIG', name, size)
    print('  sample dirs:', [e[0] for e in ents if e[1]][:40])
