#!/usr/bin/env python3
"""
filename_probe.py — check whether candidate download URLs actually exist.

Zero dependencies (stdlib only). Issues HTTP HEAD (falls back to a tiny GET)
requests, follows redirects, and reports status + size + final URL. Use it to:

  * test guesses for the demo's real path on mirrors,
  * check whether a Wayback replay URL serves a real file,
  * validate a list of candidate part-links from a forum post.

Two ways to use it:

1) A file with one URL per line:
     python filename_probe.py --urls candidates.txt

2) A base URL + a list of filenames to try against it:
     python filename_probe.py --base http://ftp.example.org/games/ \
         --names Dispel_Eng_Demo.exe demo00013_dispel.exe Dispel_Eng_Demo.rar

Tip: generate name permutations with --permute to expand a stem into common
lost-media variants (parts, cases, extensions).
"""
import argparse
import sys
import urllib.request
import urllib.error

UA = "dispel-preservation-project/1.0 (lost-media research)"

BASE_STEMS = [
    "Dispel_Eng_Demo", "Dispel_Eng_D", "DispelEngDemo", "dispel_eng_demo",
    "demo00013", "demo00013_dispel", "Dispel_Demo", "DispelDemo", "dispel",
]
EXTS = [".exe", ".zip", ".rar", ".7z", ".cab", ".iso", ".bin", ".001", ".part1.rar"]
PART_SUFFIXES = ["", ".001", ".002", ".r00", ".r01", ".part1.rar", ".part2.rar", ".z01"]


def permute(stems):
    """Expand each stem into common lost-media filename variants."""
    seen, final = set(), []
    for s in stems:
        variants = [s + e for e in EXTS] + [s + p for p in PART_SUFFIXES[1:]]
        for n in variants:
            if n not in seen:
                seen.add(n)
                final.append(n)
    return final


class HeadRequest(urllib.request.Request):
    def get_method(self):
        return "HEAD"


def probe(url, timeout=30):
    try:
        req = HeadRequest(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return (r.status, r.headers.get("Content-Length", "?"),
                    r.headers.get("Content-Type", "?"), r.geturl())
    except urllib.error.HTTPError as e:
        # some servers reject HEAD; retry a ranged GET of 1 byte
        if e.code in (403, 405, 501):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA, "Range": "bytes=0-0"})
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    return (r.status, r.headers.get("Content-Range", r.headers.get("Content-Length", "?")),
                            r.headers.get("Content-Type", "?"), r.geturl())
            except Exception as e2:
                return ("ERR", str(e2), "", url)
        return (e.code, "-", "", url)
    except Exception as e:
        return ("ERR", str(e), "", url)


def main():
    ap = argparse.ArgumentParser(description="Probe candidate download URLs (HEAD).")
    ap.add_argument("--urls", help="file with one URL per line")
    ap.add_argument("--base", help="base URL to join filenames onto")
    ap.add_argument("--names", nargs="*", help="filenames to try against --base")
    ap.add_argument("--permute", action="store_true",
                    help="expand the built-in Dispel stems into common variants")
    ap.add_argument("--timeout", type=int, default=30)
    args = ap.parse_args()

    targets = []
    if args.urls:
        with open(args.urls, encoding="utf-8") as fh:
            targets += [l.strip() for l in fh if l.strip() and not l.startswith("#")]
    if args.base:
        names = list(args.names or [])
        if args.permute or not names:
            names += permute(BASE_STEMS)
        base = args.base if args.base.endswith("/") else args.base + "/"
        targets += [base + n for n in names]

    if not targets:
        ap.error("nothing to probe: pass --urls FILE and/or --base URL [--names ...] [--permute]")

    print(f"# probing {len(targets)} URL(s)\n", file=sys.stderr)
    hits = 0
    for url in targets:
        status, size, ctype, final = probe(url, args.timeout)
        ok = isinstance(status, int) and 200 <= status < 400
        mark = "HIT " if ok else "    "
        if ok:
            hits += 1
        print(f"{mark}{str(status):>4}  size={size:>12}  {url}")
        if final and final != url:
            print(f"            -> {final}  ({ctype})")
    print(f"\n# {hits} promising response(s)", file=sys.stderr)


if __name__ == "__main__":
    main()
