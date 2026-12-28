#!/usr/bin/env python3
"""
wayback_grab.py — download everything about Dispel that IS recoverable from the
Internet Archive, and write a checksum manifest.

Zero dependencies (stdlib only). It downloads:
  * the confirmed Dispel retail patches (1.31 / 1.41 / 1.42),
  * the official product mini-sites (Korean e2soft.com + Abalon's own abalonet.com),
  * (with --images) every archived image of the game's pages, from both names of E2Soft's server.

For each file it records filename, byte size, MD5 and SHA-1 in output/manifest.csv,
so the recovered set is verifiable and de-duplicated. Binaries are NOT committed to
git (see .gitignore) — keep them in off-repo storage and commit only the manifest.

Usage:
    python wayback_grab.py                 # patches + html pages
    python wayback_grab.py --images        # also enumerate & fetch all art
    python wayback_grab.py --list          # just show what would be fetched
    python wayback_grab.py --out mydir     # custom output directory
"""
import argparse
import csv
import hashlib
import json
import os
import sys
import time
import urllib.request

UA = "dispel-preservation-project/1.0 (lost-media research)"
WB = "https://web.archive.org/web"

# (label, timestamp, original_url)  — confirmed-good captures
CURATED = [
    # --- Retail patches (real binaries, status 200) ---
    ("patch_1.31", "20010307165003", "http://www.e2soft.com/dispel/dispatch/Patch131.exe"),
    ("patch_1.41", "20010426145017", "http://www.e2soft.com/patch/dispel/Patch141.exe"),
    ("patch_1.42", "20011218113822", "http://www.e2soft.com/patch/dispel/Patch142.exe"),
    ("patch_1.41_abalonet", "20010419153851", "http://www.abalonet.com/Patch141.exe"),
    ("patch_1.42_abalonet", "20010703114117", "http://www.abalonet.com/Patch142.exe"),
    # --- Official Korean product site (e2soft.com) ---
    ("kr_index", "20001018131030", "http://www.e2soft.com/dispel/html/index.htm"),
    ("kr_feature", "20000621103757", "http://www.e2soft.com/dispel/html/feature.htm"),
    ("kr_prologue", "20001027202540", "http://www.e2soft.com/dispel/html/prologue.htm"),
    ("kr_scenario", "20001218035600", "http://www.e2soft.com/dispel/html/scenario.htm"),
    ("kr_scenario2", "20010309214134", "http://www.e2soft.com/dispel/html/scenario2.htm"),
    ("kr_scenario3", "20010311191838", "http://www.e2soft.com/dispel/html/scenario3.htm"),
    ("kr_characters", "20001218001800", "http://www.e2soft.com/dispel/html/characters.htm"),
    ("kr_screenshot", "20001218045600", "http://www.e2soft.com/dispel/html/screenshot.htm"),
    ("kr_system", "20001218060600", "http://www.e2soft.com/dispel/html/system.htm"),
    # --- Abalon's own site (abalonet.com) ---
    ("ab_features", "20010127131700", "http://www.abalonet.com/dispel/di_features.htm"),
    ("ab_story1", "20010127140600", "http://www.abalonet.com/dispel/di_story1.htm"),
    ("ab_story2", "20010127143000", "http://www.abalonet.com/dispel/di_story2.htm"),
    ("ab_story3", "20010127145700", "http://www.abalonet.com/dispel/di_story3.htm"),
    ("ab_faq", "20010308090848", "http://www.abalonet.com/dispel/di_faq.htm"),
    ("ab_multi", "20010127184200", "http://www.abalonet.com/dispel_multi/dispel_multi.htm"),
]

# Image trees to enumerate with --images: (label, address prefix).
# E2Soft's server answered under two names, and the Internet Archive kept different pictures of
# each of them: the screen of the English demo is saved only under "ns." (found 2026-12-25).
IMG_PREFIXES = [
    ("img", "e2soft.com/dispel/img"),
    ("img_ns", "ns.e2soft.com/dispel/img"),
    ("img_kr", "e2soft.com/kr/games/dispel/image"),
    ("img_en", "e2soft.com/e2/english/dispel"),
    ("img_abalonet", "abalonet.com/dispel/img"),
]
CDX = "http://web.archive.org/cdx/search/cdx"


def get(url, timeout=120):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def raw_replay(timestamp, original):
    return f"{WB}/{timestamp}id_/{original}"


def safe_name(label, original):
    base = original.split("?")[0].rstrip("/").split("/")[-1] or "index.html"
    return f"{label}__{base}"


def enumerate_images():
    """The first real copy of every picture.

    Status 200 is not enough: many later copies are empty HTML pages that the server sent with
    status 200, so only answers of an image type count. The question must not use
    collapse=urlkey, which would show the first copy only, good or bad.
    """
    out = []
    for label, pref in IMG_PREFIXES:
        url = (f"{CDX}?url={pref}&matchType=prefix&output=json&filter=statuscode:200"
               f"&filter=mimetype:image/.*&fl=original,timestamp&limit=5000")
        try:
            data = json.loads(get(url, 60).decode("utf-8", "replace").strip() or "[]")
        except Exception as e:
            print(f"  ! CDX failed for {pref}: {e}", file=sys.stderr)
            continue
        seen = set()
        for original, timestamp in data[1:]:
            path = original.split("://", 1)[-1].split("/", 1)[-1].split("?")[0].lower()
            if path not in seen:
                seen.add(path)
                out.append((label, timestamp, original))
    return out


def main():
    ap = argparse.ArgumentParser(description="Grab recoverable Dispel assets from the Wayback Machine.")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "output"))
    ap.add_argument("--images", action="store_true", help="also fetch every archived picture of the game's pages")
    ap.add_argument("--list", action="store_true", help="list targets and exit")
    ap.add_argument("--sleep", type=float, default=0.5, help="delay between downloads (be polite)")
    args = ap.parse_args()

    targets = list(CURATED)
    if args.images:
        print("# enumerating archived images via CDX ...", file=sys.stderr)
        targets += enumerate_images()

    if args.list:
        for label, ts, orig in targets:
            print(f"{label:24} {ts}  {orig}")
        print(f"\n# {len(targets)} target(s)", file=sys.stderr)
        return

    os.makedirs(args.out, exist_ok=True)
    manifest_path = os.path.join(args.out, "manifest.csv")
    have = set()
    if os.path.exists(manifest_path):
        with open(manifest_path, encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                have.add(row["source_url"])

    new_rows, ok, fail = [], 0, 0
    for label, ts, orig in targets:
        src = raw_replay(ts, orig)
        if src in have:
            continue
        fname = safe_name(label, orig)
        dest = os.path.join(args.out, fname)
        try:
            blob = get(src)
            with open(dest, "wb") as fh:
                fh.write(blob)
            md5 = hashlib.md5(blob).hexdigest()
            sha1 = hashlib.sha1(blob).hexdigest()
            new_rows.append({
                "filename": fname, "bytes": len(blob), "md5": md5, "sha1": sha1,
                "source_url": src, "original": orig, "timestamp": ts,
            })
            ok += 1
            print(f"OK  {len(blob):>10}  {fname}")
        except Exception as e:
            fail += 1
            print(f"ERR {orig}: {e}", file=sys.stderr)
        time.sleep(args.sleep)

    write_header = not os.path.exists(manifest_path)
    with open(manifest_path, "a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["filename", "bytes", "md5", "sha1",
                                           "source_url", "original", "timestamp"])
        if write_header:
            w.writeheader()
        for r in new_rows:
            w.writerow(r)

    print(f"\n# downloaded {ok}, failed {fail}, skipped {len(have)}. Manifest: {manifest_path}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
