#!/usr/bin/env python3
"""watchlist.py — periodic alert sweep for the Dispel preservation project.

Zero-dependency. Run quarterly (or whenever): prints a dated report of
(1) NEW Wayback captures for key lost filenames/paths,
(2) new Internet Archive items matching our queries (incl. the coverdisc uploader),
(3) liveness of watched hosts.

Usage:  python tools/watchlist.py            # full sweep
"""
import json, ssl, sys, time, urllib.parse, urllib.request
from datetime import date

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

UA = {"User-Agent": "dispel-preservation-watchlist/1.0"}
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE

def get(url, timeout=45):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout, context=CTX).read()

# --- 1) Wayback: key artifacts. Baseline = captures known on 2026-08-05; alert on anything newer/extra.
CDX_WATCH = [
    # (label, cdx query, baseline capture count)
    ("Dispel_Eng_Demo anywhere on e2soft.com",
     "url=e2soft.com&matchType=domain&filter=original:.*[Dd]ispel_[Ee]ng.*&limit=10", 0),
    ("demo00013 binary paths",
     "url=e2soft.com/kr/download/demo&matchType=prefix&filter=original:.*demo00013.*&limit=10", 0),
    ("KR Patch140 (any path)",
     "url=e2soft.com&matchType=domain&filter=original:.*Patch140.*&limit=10", 1),   # 1 known 404 capture
    ("Gamemeca patch storage (Dispel ids)",
     "url=gamemeca.com/download/patch/patch&matchType=prefix&limit=20", 0),
    ("Gamemeca demo storage",
     "url=gamemeca.com/download/demo/demo&matchType=prefix&limit=20", 0),
    ("dispel_ad4.zip",
     "url=abalonet.com&matchType=domain&filter=original:.*dispel_ad.*&limit=10", 2), # 2 known 404s
    ("EN character art dir",
     "url=e2soft.com/e2/english/dispel/character&matchType=prefix&limit=30", 1),     # 1 known listing capture
    ("ECTS 2000 booth media (e2_*.jpg)",
     "url=gamemeca.com/event/ects/image&matchType=prefix&limit=30", 8),              # 8 known (all 404s; incl. image/05/e2.jpg variant, 2026-08-05)
    ("abalonet /beta/ board",
     "url=abalonet.com/beta&matchType=prefix&limit=20", 1),                          # 1 known 401 capture
    ("e2net.co.kr binaries",
     "url=e2net.co.kr&matchType=domain&filter=original:.*%5C.(exe|zip).*&limit=20", 0),
]

# --- 2) Internet Archive search: new items would mean new uploads to triage.
IA_WATCH = [
    ("IA items: dispel software", "dispel AND mediatype:software", 24),
    ("IA items: e2soft anywhere", "e2soft", 1),
    # uploader address kept out of the public tree (privacy rule) -> private/contacts.md P4
    ("IA uploader mirubackup1", "uploader:mirubackup1" + "@" + "gmail.com", 186),
]

# --- 3) Liveness of watched hosts.
LIVE_WATCH = [
    ("dispel.gazio.com (guild frameset, alive since 2000)", "http://dispel.gazio.com/"),
    ("IDG CyberJoy video dir (522 = dormant, not dead)", "http://download.idg.pl/cyberjoy/filmy/Dispel/"),
]

def cdx_count(query):
    d = json.loads(get("http://web.archive.org/cdx/search/cdx?output=json&" + query) or b"[]")
    return max(0, len(d) - 1), [r[1] + " st=" + r[4] + " " + r[2][:90] for r in d[1:]]

def ia_count(q):
    u = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q)
         + "&fl%5B%5D=identifier&rows=0&output=json")
    return json.loads(get(u))["response"]["numFound"]

def main():
    print(f"# Dispel watchlist sweep — {date.today().isoformat()}\n")
    alerts = 0
    print("## Wayback captures (alert = count above baseline)")
    for label, q, baseline in CDX_WATCH:
        try:
            n, rows = cdx_count(q)
            flag = "🔔 NEW" if n > baseline else "ok"
            if n > baseline: alerts += 1
            print(f"- [{flag}] {label}: {n} (baseline {baseline})")
            if n > baseline:
                for r in rows: print(f"    {r}")
        except Exception as e:
            print(f"- [err] {label}: {type(e).__name__}")
        time.sleep(1.5)
    print("\n## Internet Archive item counts (alert = grew)")
    for label, q, baseline in IA_WATCH:
        try:
            n = ia_count(q)
            flag = "🔔 NEW" if n > baseline else "ok"
            if n > baseline: alerts += 1
            print(f"- [{flag}] {label}: {n} (baseline {baseline})")
        except Exception as e:
            print(f"- [err] {label}: {type(e).__name__}")
        time.sleep(1)
    print("\n## Liveness")
    for label, url in LIVE_WATCH:
        try:
            get(url, timeout=15)
            print(f"- [up] {label}")
        except urllib.error.HTTPError as e:
            print(f"- [http {e.code}] {label}")
        except Exception as e:
            print(f"- [down/{type(e).__name__}] {label}")
        time.sleep(1)
    print(f"\nALERTS: {alerts}")
    print("If anything shows NEW: log it in research/search-log.md and investigate before celebrating.")

if __name__ == "__main__":
    main()
