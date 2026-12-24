#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ia_coverdisc_triage.py — RESUMABLE ISO path-table triage of Internet Archive
coverdisc items (the "phase 2 full corpus" long run).

Why: probing ~300 disc images takes hours; any network hiccup or session cut
must not lose progress. This tool checkpoints to a JSON state file after EVERY
item (atomic tmp+rename write), so a rerun of the same command resumes exactly
where it stopped. Items that failed transiently are retried on the next run
(up to --max-attempts). Interrupting with Ctrl-C is safe at any moment.

What it does per item: fetch IA metadata -> pick up to --per-item raw disc
images (.iso/.bin/.img/.mdf/.nrg, largest first) -> HTTP-Range read the first
--mb megabytes -> parse the ISO9660 path table + root dir (via iso_dir_probe)
-> grep every directory/file name for the batch signatures.

Usage:
    python tools/ia_coverdisc_triage.py                 # start / resume
    python tools/ia_coverdisc_triage.py --report        # summary from state, no network
    python tools/ia_coverdisc_triage.py --include-pl    # also probe Polish-mag discs
                                                        # (excluded by default per the
                                                        # owner's 2026-08-05 call)

State file: tools/output/coverdisc_state.json (git-ignored via tools/output/).
Stdlib only. See research/leads.md ("European coverdisc sweep").
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_dir_probe as probe  # noqa: E402

QUERY = ('(coverdisc OR covercd OR "bonus-cd" OR "cover cd") '
         'AND mediatype:software AND date:[2001-09-01 TO 2002-06-30]')
PAT = re.compile(r"DISPEL|DROIYAN|MIRROR ?WAR|MIRRORWAR|WANG_|SETUP_ENG|E2SOFT|EXCALIBUG|SAM_DEMO", re.I)
POLISH = re.compile(r"cd-?action|komputer [sś]wiat|pc world komputer|cyber ?mycha|[sś]wiat gier|click!", re.I)
IMG_EXT = re.compile(r"\.(iso|bin|img|mdf|nrg)$", re.I)
UA = {"User-Agent": "dispel-preservation/ia-coverdisc-triage (contact: repo owner)"}


def fetch(url, tries=2, to=60):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=to).read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(8)


def load_state(path):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {"query": QUERY, "items": [], "created": time.strftime("%Y-%m-%d %H:%M:%S")}


def save_state(path, state):
    state["updated"] = time.strftime("%Y-%m-%d %H:%M:%S")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)  # atomic on the same filesystem


def build_corpus(state, query=None):
    """Enumerate the corpus. `query` overrides the module default so the caller can sweep
    IA's actual `coverdiscs` collection instead of the historical keyword sample."""
    query = query or state.get("query") or QUERY
    state["query"] = query
    ids = {it["id"] for it in state["items"]}
    page, added = 1, 0
    while True:
        url = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(query) +
               "&fl%5B%5D=identifier&fl%5B%5D=title&sort%5B%5D=identifier+asc&rows=100&page=" + str(page) + "&output=json")  # without an order the pages overlap and lose items
        docs = json.loads(fetch(url)).get("response", {}).get("docs", [])
        if not docs:
            break
        for d in docs:
            if d["identifier"] not in ids:
                state["items"].append({"id": d["identifier"], "title": str(d.get("title", "")),
                                       "status": "pending", "attempts": 0, "files": []})
                ids.add(d["identifier"]); added += 1
        page += 1
        time.sleep(1.0)
    return added


def probe_item(item, mb, per_item):
    meta = json.loads(fetch("https://archive.org/metadata/" + urllib.parse.quote(item["id"])))
    files = meta.get("files", [])
    imgs = [f for f in files if IMG_EXT.search(f.get("name", ""))]
    if not imgs:
        packed = any(re.search(r"\.(7z|zip|rar)$", f.get("name", ""), re.I) for f in files)
        item["status"] = "packed" if packed else "noimage"
        return
    imgs.sort(key=lambda f: -int(f.get("size", 0) or 0))
    item["files"] = []
    worst = "clean"
    for f in imgs[:per_item]:
        name = f["name"]
        url = ("https://archive.org/download/" + urllib.parse.quote(item["id"]) + "/" +
               urllib.parse.quote(name))
        rec = {"name": name}
        try:
            buf = probe.fetch_head(url, mb * 1024 * 1024)
            info = probe.parse_iso(buf)
        except Exception as e:
            rec["error"] = type(e).__name__
            item["files"].append(rec)
            worst = "fail"
            continue
        if not info:
            rec["error"] = "no-iso9660"
            worst = "unreadable" if worst == "clean" else worst
            item["files"].append(rec)
            continue
        strs = list(info["dirs"]) + [e.strip() for e in info["root"]]
        hits = sorted({s for s in strs if PAT.search(s)})
        rec["names"] = len(strs)
        rec["hits"] = hits
        item["files"].append(rec)
        if hits:
            worst = "HIT"
            break
        time.sleep(1.0)
    if worst != "fail" or any("hits" in r for r in item["files"]):
        item["status"] = worst if worst != "fail" else "fail"
    else:
        item["status"] = "fail"


def report(state):
    from collections import Counter
    c = Counter(it["status"] for it in state["items"])
    print("corpus:", len(state["items"]), dict(c))
    for it in state["items"]:
        if it["status"] == "HIT":
            print("HIT!!!", it["id"], "|", it["title"][:60])
            for r in it["files"]:
                if r.get("hits"):
                    print("      ", r["name"], "->", r["hits"][:10])
    fails = [it["id"] for it in state["items"] if it["status"] == "fail"]
    if fails:
        print("retryable fails:", len(fails))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                    "output", "coverdisc_state.json"))
    ap.add_argument("--mb", type=int, default=14)
    ap.add_argument("--per-item", type=int, default=3)
    ap.add_argument("--max-attempts", type=int, default=3)
    ap.add_argument("--max-items", type=int, default=0, help="stop after N processed this run (0 = all)")
    ap.add_argument("--include-pl", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--query", default=None,
                    help="override the corpus query, e.g. "
                         "'collection:coverdiscs AND date:[2001-09-01 TO 2002-06-30]'")
    args = ap.parse_args()

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    os.makedirs(os.path.dirname(args.state), exist_ok=True)
    state = load_state(args.state)

    if args.report:
        report(state)
        return 0

    if not state["items"]:
        print("building corpus list...", flush=True)
        added = build_corpus(state, args.query)
        save_state(args.state, state)
        print("corpus items:", len(state["items"]), f"(+{added})", flush=True)

    todo = []
    for it in state["items"]:
        if it["status"] in ("pending",) or (it["status"] == "fail" and it["attempts"] < args.max_attempts):
            if not args.include_pl and POLISH.search(it["title"]):
                it["status"] = "skipped-pl"
                continue
            todo.append(it)
    save_state(args.state, state)
    print(f"to process this run: {len(todo)}", flush=True)

    done = 0
    try:
        for it in todo:
            it["attempts"] += 1
            try:
                probe_item(it, args.mb, args.per_item)
            except Exception as e:
                it["status"] = "fail"
                it.setdefault("files", []).append({"error": type(e).__name__})
            save_state(args.state, state)   # checkpoint after EVERY item
            done += 1
            tag = it["status"]
            hits = [h for r in it.get("files", []) for h in r.get("hits", [])]
            print(f"[{done}/{len(todo)}] {it['id'][:44]:44} {tag}" +
                  (f"  !!! {hits[:6]}" if hits else ""), flush=True)
            if args.max_items and done >= args.max_items:
                print("--max-items reached; state saved.", flush=True)
                break
            time.sleep(1.0)
    except KeyboardInterrupt:
        save_state(args.state, state)
        print("\ninterrupted — state saved; rerun the same command to resume.", flush=True)
        return 130
    report(state)
    return 0


if __name__ == "__main__":
    sys.exit(main())
