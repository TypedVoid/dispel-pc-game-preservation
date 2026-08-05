#!/usr/bin/env python3
"""
wayback_cdx.py — query the Internet Archive Wayback CDX API and list captures.

Zero dependencies (Python 3 standard library only).

The CDX API is the fastest way to enumerate everything the Wayback Machine has
for a host or path, including files that never appear in the normal calendar UI.

Examples
--------
# Everything on e2soft.com whose (canonical) URL mentions "dispel":
python wayback_cdx.py e2soft.com --match domain --filter "urlkey:.*dispel.*"

# All files under a path, only binaries, only successful (200) captures:
python wayback_cdx.py e2soft.com/kr/download --match prefix --ext exe,zip,rar --status 200

# Save full results and print replay (download) URLs:
python wayback_cdx.py e2soft.com/dispel/img --match prefix --replay --out dispel_img.tsv

Docs: https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

CDX = "http://web.archive.org/cdx/search/cdx"
UA = "dispel-preservation-project/1.0 (+https://github.com/ ; lost-media research)"


def fetch(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def build_url(args):
    params = {
        "url": args.target,
        "output": "json",
        "matchType": args.match,
        "fl": "original,timestamp,mimetype,statuscode,length",
        "limit": str(args.limit),
    }
    if not args.no_collapse:
        params["collapse"] = "urlkey"
    if args.filter:
        # allow multiple --filter
        # urllib doesn't do repeated keys via dict, so build manually below
        pass
    q = urllib.parse.urlencode(params)
    for f in args.filter or []:
        q += "&filter=" + urllib.parse.quote(f, safe=":.*()[]|^$?=")
    return CDX + "?" + q


def replay_url(original, timestamp, raw=True):
    tag = "id_" if raw else ""
    return f"https://web.archive.org/web/{timestamp}{tag}/{original}"


def main():
    ap = argparse.ArgumentParser(description="Query the Wayback CDX API.")
    ap.add_argument("target", help="domain or URL/path, e.g. e2soft.com or e2soft.com/kr/download")
    ap.add_argument("--match", choices=["exact", "prefix", "host", "domain"], default="prefix")
    ap.add_argument("--filter", action="append",
                    help='CDX filter, repeatable. e.g. "urlkey:.*dispel.*" or "statuscode:200"')
    ap.add_argument("--status", help="keep only this HTTP status (client-side), e.g. 200")
    ap.add_argument("--ext", help="comma list of extensions to keep, e.g. exe,zip,rar,avi")
    ap.add_argument("--limit", type=int, default=5000)
    ap.add_argument("--no-collapse", action="store_true", help="do not collapse duplicate urlkeys")
    ap.add_argument("--replay", action="store_true", help="print a raw replay (download) URL per row")
    ap.add_argument("--out", help="also write tab-separated results to this file")
    args = ap.parse_args()

    url = build_url(args)
    print(f"# CDX query: {url}\n", file=sys.stderr)
    try:
        data = json.loads(fetch(url) or "[]")
    except Exception as e:
        sys.exit(f"CDX request failed: {e}")

    if not data:
        print("No captures found.", file=sys.stderr)
        return
    rows = data[1:]  # drop header

    exts = [e.lower().lstrip(".") for e in args.ext.split(",")] if args.ext else None
    out_lines = []
    kept = 0
    for original, timestamp, mimetype, status, length in rows:
        if args.status and status != args.status:
            continue
        if exts and not any(original.lower().split("?")[0].endswith("." + e) for e in exts):
            continue
        kept += 1
        line = f"{status}\t{length:>10}\t{timestamp}\t{original}"
        print(line)
        if args.replay:
            print("        ->", replay_url(original, timestamp))
        out_lines.append(line)

    print(f"\n# {kept} rows (of {len(rows)} captures)", file=sys.stderr)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write("status\tlength\ttimestamp\toriginal\n")
            fh.write("\n".join(out_lines) + "\n")
        print(f"# wrote {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
