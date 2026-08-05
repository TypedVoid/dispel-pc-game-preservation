#!/usr/bin/env python3
"""
iso_dir_probe.py — list the directory tree of a CD/DVD image WITHOUT downloading it.

Why: magazine cover-disc dumps on the Internet Archive are stored as raw disc
images (.iso/.bin/.img/.mdf), often hundreds of MB each. To triage whether a disc
holds a given game's demo you only need its ISO9660 *directory*, which lives in the
first few MB. This tool fetches just that via an HTTP Range request, auto-detects
the sector geometry (2048 / 2352 / 2448-byte sectors — magazine discs use all
three), parses the ISO9660 path table + root directory, and prints every folder
and top-level file. ~12 MB per disc instead of ~650 MB.

Used in this project to triage the PCGM / GamePia cover-disc corpus for the lost
Dispel English demo (see ../research/coverdisc-corpus.md).

Usage:
    python iso_dir_probe.py <url>
    python iso_dir_probe.py --ia <identifier> <path-inside-item>
    python iso_dir_probe.py --ia GAMEPIA_cd_dump "No.72/CD3/게임피아10월호.bin"
    python iso_dir_probe.py <url> --grep DISPEL --grep DEMO --mb 16

Exit status is 0 if parsed, 2 if no ISO9660 filesystem was found in the fetched
range. No third-party dependencies (stdlib only).
"""
import argparse
import sys
import urllib.parse
import urllib.request

UA = "dispel-preservation/1.0 (+https://github.com/)"


def fetch_head(url, nbytes):
    req = urllib.request.Request(url, headers={"User-Agent": UA,
                                               "Range": "bytes=0-%d" % (nbytes - 1)})
    return urllib.request.urlopen(req, timeout=60).read(nbytes)


def detect_geometry(buf):
    """Return (sector_size, data_offset) by locating the first 'CD001' magic
    (the ISO9660 volume descriptor at logical sector 16)."""
    o = buf.find(b"CD001")
    if o < 0:
        return None
    vd = o - 1  # volume descriptor starts one byte before 'CD001'
    for sector in (2048, 2352, 2448, 2336, 2340, 2368):
        data_off = vd - 16 * sector
        if 0 <= data_off <= 400:
            return sector, data_off
    return None


def logical_sector(buf, sector_size, data_off, lba, n=2048):
    off = lba * sector_size + data_off
    return buf[off:off + n]


def parse_iso(buf):
    geo = detect_geometry(buf)
    if not geo:
        return None
    sector_size, data_off = geo
    pvd = logical_sector(buf, sector_size, data_off, 16)
    pt_size = int.from_bytes(pvd[132:136], "little")
    pt_lba = int.from_bytes(pvd[140:144], "little")
    need = max(1, (pt_size + 2047) // 2048)
    pt = b"".join(logical_sector(buf, sector_size, data_off, pt_lba + i)
                  for i in range(need))[:pt_size]

    dirs, i = [], 0
    while i + 8 <= len(pt):
        ln = pt[i]
        if ln == 0:
            break
        name = pt[i + 8:i + 8 + ln].decode("latin-1", "replace")
        if name != "\x00":
            dirs.append(name)
        i += 8 + ln + (ln & 1)

    root = pvd[156:190]
    r_lba = int.from_bytes(root[2:6], "little")
    r_sz = int.from_bytes(root[10:14], "little")
    rd = b"".join(logical_sector(buf, sector_size, data_off, r_lba + i)
                  for i in range(max(1, (r_sz + 2047) // 2048)))[:r_sz]
    entries, j = [], 0
    while j < len(rd):
        L = rd[j]
        if L == 0:
            j = ((j // 2048) + 1) * 2048
            if j >= len(rd):
                break
            continue
        nl = rd[j + 32]
        nm = rd[j + 33:j + 33 + nl].decode("latin-1", "replace")
        flags = rd[j + 25]
        if nm not in ("\x00", "\x01"):
            entries.append(("[D] " if flags & 2 else "    ") + nm.split(";")[0])
        j += L
    return {"geometry": geo, "dirs": dirs, "root": entries}


def main():
    ap = argparse.ArgumentParser(description="List a disc image's directory via HTTP Range.")
    ap.add_argument("target", help="full URL, or (with --ia) the item identifier")
    ap.add_argument("path", nargs="?", help="path inside the archive.org item (with --ia)")
    ap.add_argument("--ia", action="store_true", help="treat target as an archive.org identifier")
    ap.add_argument("--mb", type=int, default=12, help="how many MB to fetch (default 12)")
    ap.add_argument("--grep", action="append", default=[], help="keyword(s) to flag (repeatable)")
    args = ap.parse_args()

    if args.ia:
        if not args.path:
            ap.error("--ia requires both an identifier and a path")
        url = "https://archive.org/download/%s/%s" % (args.target, urllib.parse.quote(args.path))
    else:
        url = args.target

    try:
        buf = fetch_head(url, args.mb * 1024 * 1024)
    except Exception as e:  # noqa: BLE001
        print("fetch error: %s: %s" % (type(e).__name__, e), file=sys.stderr)
        return 2

    info = parse_iso(buf)
    print("URL:", url)
    if not info:
        print("  no ISO9660 (CD001) filesystem in the first %d MB" % args.mb)
        return 2
    s, d = info["geometry"]
    print("  sector=%d dataoffset=%d" % (s, d))
    print("  DIRS (%d): %s" % (len(info["dirs"]), ", ".join(info["dirs"])))
    print("  ROOT:")
    for e in info["root"]:
        print("    " + e)
    keywords = [k.upper() for k in args.grep] or ["DISPEL", "DEMO"]
    blob = (" ".join(info["dirs"]) + " " + " ".join(info["root"])).upper()
    hits = [k for k in keywords if k in blob]
    print("  KEYWORD HITS: " + (", ".join(hits) if hits else "none"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
