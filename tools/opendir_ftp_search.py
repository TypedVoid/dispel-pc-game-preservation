#!/usr/bin/env python3
"""
opendir_ftp_search.py — generate ready-to-open search URLs across the engines,
open-directory/FTP indexers, abandonware sites and communities that are most
likely to surface a Dispel demo/beta, and (optionally) query the Internet
Archive's search API programmatically.

Zero dependencies (stdlib only).

Why "generate URLs" instead of scraping? Google/Bing/Naver/DCInside block or
JS-render automated queries and forbid scraping. A curated set of dork URLs you
open in a real browser is both effective and within each site's terms. The one
API we CAN hit cleanly is archive.org (--archive), so we do that for real.

Usage:
    python opendir_ftp_search.py                 # print all search URLs
    python opendir_ftp_search.py --archive       # + live-query archive.org
    python opendir_ftp_search.py --kw Dispel_Eng_Demo demo00013
    python opendir_ftp_search.py --only opendir community
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

UA = "dispel-preservation-project/1.0 (lost-media research)"

DEFAULT_KEYWORDS = [
    "Dispel_Eng_Demo", "Dispel_Eng_D", "demo00013",
    "Dispel demo Abalon", "Dispel demo E2Soft",
    "디스펠 데모", "디스펠 체험판", "디스펠 다운로드",
    "Чернокнижник Dispel", "神鬼戰將 試玩",
]

def q(s):
    return urllib.parse.quote_plus(s)

def dork(template, kw):
    return template.replace("{q}", q(kw))

# category -> list of URL templates ({q} is replaced by each keyword)
CATEGORIES = {
    "engines": [
        "https://www.google.com/search?q={q}",
        "https://www.bing.com/search?q={q}",
        "https://yandex.com/search/?text={q}",
        "https://duckduckgo.com/?q={q}",
        "https://search.naver.com/search.naver?query={q}",
        "https://www.baidu.com/s?wd={q}",
    ],
    "opendir": [
        # open-directory / "index of" dorks
        'https://www.google.com/search?q=intitle%3A%22index+of%22+{q}',
        'https://www.google.com/search?q=intitle%3A%22index+of%22+dispel+(exe%7Crar%7Cbin%7Ciso)',
        'https://www.bing.com/search?q=intitle%3A%22index.of%22+{q}',
        # FTP / open-dir search engines
        "https://filepursuit.com/pursuit?q={q}&type=all",
        "https://www.filewatcher.com/_/?q={q}",
        "https://opendirectory.link/search?q={q}",
        "https://ftpsearch.tech/?q={q}",
    ],
    "abandonware": [
        "https://www.myabandonware.com/search/q/{q}",
        "https://www.old-games.ru/search/?text={q}",
        "https://archive.org/search?query={q}",
        "https://oldgamesdownload.com/?s={q}",
        "https://www.gamepressure.com/games/search.asp?SEARCH={q}",
    ],
    "polish": [
        "https://chomikuj.pl/action/SearchFiles/Results?FileName={q}",
        "https://www.google.com/search?q=site%3Achomikuj.pl+{q}",
        "https://www.google.com/search?q=site%3Apeb.pl+{q}",
        "https://www.google.com/search?q=site%3Awrzuta.pl+dispel",
    ],
    "torrents": [
        # metadata only — for identifying hashes/filenames, not endorsement
        "https://rutracker.org/forum/tracker.php?nm={q}",
        "https://www.old-games.ru/game/download/8685.html",
    ],
    "community": [
        # human leads — the highest-probability holders of the demo/beta
        "https://www.reddit.com/r/DispelRPG/",
        "https://www.reddit.com/search/?q={q}",
        "https://butcherabsol.github.io/abalonet-eng/main.htm",
        "https://github.com/butcherabsol?tab=repositories",
        "https://cafe.daum.net/nemo838",
        "https://nemo838.tistory.com/3220",
        "https://www.old-games.ru/forum/threads/dispel-chernoknizhnik-ne-russobit.44778/",
        "https://www.old-games.ru/forum/threads/dispel-on-zhe-chernoknizhnik.26642/",
        "https://tcrf.net/Dispel",
    ],
    "magazines": [
        # Korean cover-disc vector — search scan communities
        "https://www.google.com/search?q=PC%ED%8C%8C%EC%9B%8C%EC%A7%84+%EB%94%94%EC%8A%A4%ED%8E%A0+%EB%B6%80%EB%A1%9D+CD",
        "https://www.google.com/search?q=PC%EC%B1%94%ED%94%84+%EB%94%94%EC%8A%A4%ED%8E%A0+%EC%B2%B4%ED%97%98%ED%8C%90",
        "https://www.google.com/search?q=%EB%94%94%EC%8A%A4%ED%8E%A0+%EB%B6%80%EB%A1%9D+CD+%EB%8D%B0%EB%AA%A8",
    ],
}


def archive_search(keywords, rows=30):
    """Live-query the Internet Archive advanced-search API (returns JSON)."""
    seen = set()
    for kw in keywords:
        params = {
            "q": kw,
            "rows": str(rows),
            "output": "json",
        }
        url = ("https://archive.org/advancedsearch.php?"
               + urllib.parse.urlencode(params)
               + "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=mediatype")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=45) as r:
                docs = json.load(r)["response"]["docs"]
        except Exception as e:
            print(f"  ! archive.org query failed for '{kw}': {e}", file=sys.stderr)
            continue
        for d in docs:
            ident = d.get("identifier", "")
            if ident in seen:
                continue
            seen.add(ident)
            print(f"  https://archive.org/details/{ident}"
                  f"   | {d.get('mediatype','?'):9} | {d.get('year','?')} | {d.get('title','')}")
    if not seen:
        print("  (no archive.org items matched)")


def main():
    ap = argparse.ArgumentParser(description="Generate Dispel search URLs; optionally query archive.org.")
    ap.add_argument("--kw", nargs="*", help="override keywords")
    ap.add_argument("--only", nargs="*", choices=list(CATEGORIES),
                    help="limit to these categories")
    ap.add_argument("--archive", action="store_true", help="live-query the archive.org API")
    args = ap.parse_args()

    keywords = args.kw or DEFAULT_KEYWORDS
    cats = args.only or list(CATEGORIES)

    for cat in cats:
        print(f"\n===== {cat.upper()} =====")
        emitted = set()
        for tmpl in CATEGORIES[cat]:
            if "{q}" in tmpl:
                for kw in keywords:
                    u = dork(tmpl, kw)
                    if u not in emitted:
                        emitted.add(u)
                        print(" ", u)
            else:
                if tmpl not in emitted:
                    emitted.add(tmpl)
                    print(" ", tmpl)

    if args.archive:
        print("\n===== ARCHIVE.ORG (live) =====")
        archive_search(keywords)

    print("\n# Tip: log any real hit in research/search-log.md with the exact URL.", file=sys.stderr)


if __name__ == "__main__":
    main()
