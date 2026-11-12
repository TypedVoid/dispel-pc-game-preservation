#!/usr/bin/env python3
"""watchlist.py — periodic alert sweep for the Dispel preservation project.

Zero-dependency. Run quarterly (or whenever): prints a dated report of
(1) NEW Wayback captures for key lost filenames/paths,
(2) new Internet Archive items matching our queries (incl. two uploaders, queries kept in private/),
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


def _private_uploader_query(key="uploader", env="IA_UPLOADER_QUERY"):
    """Read an uploader search query from private/ or the environment; '' disables the row."""
    import os
    q = os.environ.get(env, "").strip()
    if q:
        return q
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "private", "watch-queries.txt")
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.split("#")[0].strip()
                if line.startswith(key + "="):
                    return line.split("=", 1)[1].strip()
    except OSError:
        pass
    return ""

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
     "url=e2soft.com/e2/english/dispel/character&matchType=prefix&limit=30", 5),     # 5 known listing captures (sort-order variants, 2001-02), 0 art files — re-baselined 2026-10-07
    ("ECTS 2000 booth media (e2_*.jpg)",
     "url=gamemeca.com/event/ects/image&matchType=prefix&limit=30", 8),              # 8 known (all 404s; incl. image/05/e2.jpg variant, 2026-08-05)
    ("abalonet /beta/ board",
     "url=abalonet.com/beta&matchType=prefix&limit=20", 1),                          # 1 known 401 capture
    ("e2net.co.kr binaries",
     "url=e2net.co.kr&matchType=domain&filter=original:.*%5C.(exe|zip).*&limit=20", 0),
    # added 2026-10-07 (second pass): baselines = unique URLs known that day
    ("EN minisite Photoshop sources (*.psd)",
     "url=e2soft.com/e2/english&matchType=prefix&collapse=urlkey&filter=original:.*%5C.psd.*&limit=50", 5),  # dispel/gamesite/mirror/wwar/title — mirrored
    ("html2 download staging (2001-09 site generation)",
     "url=e2soft.com/html2/kr/download&matchType=prefix&collapse=urlkey&limit=200", 30),  # templates only; a new row could name demo files
    ("html2 admin pages",
     "url=e2soft.com/html2/admin&matchType=prefix&collapse=urlkey&limit=200", 16),
    # added 2026-10-08: the Spanish licensee's own site (product sheets were never archived)
    ("Zeta Multimedia product sheets (ficha.asp)",
     "url=zetamultimedia.com/zgasp/ficha.asp&matchType=prefix&collapse=urlkey&limit=50", 1),   # only the bare script URL (500/404)
    ("Zeta Multimedia files named after E2Soft games",
     "url=zetamultimedia.com&matchType=domain&collapse=urlkey&filter=original:.*(dispel|droiyan|mirrorwar).*&limit=50", 3),  # 3 pack shots, all 404
    # added 2026-10-08: the Taiwanese publisher (T-Time) Dispel minisite
    ("T-Time 神鬼戰將 minisite files (/dis/)",
     "url=ttime.com.tw/dis/&matchType=prefix&collapse=urlkey&limit=200", 36),       # page + 35 images; recovered to assets/ttime-tw
]

# --- 2) Internet Archive search: new items would mean new uploads to triage.
IA_WATCH = [
    ("IA items: dispel software", "dispel AND mediatype:software", 24),
    ("IA items: e2soft anywhere", "e2soft", 1),
    # The uploader query embeds a personal address -> it must never live in this public file.
    # Supplied at runtime from the git-ignored private/ tree (or the IA_UPLOADER_QUERY env var);
    # the row is skipped when unavailable, so the tool still runs for anyone cloning the repo.
    ("IA uploader (preservationist, see private/contacts.md P4)", _private_uploader_query(), 186),
    ("IA uploader #2 (Korean online-game clients + DCInside lost-media disc mirror)",
     _private_uploader_query("uploader2", "IA_UPLOADER2_QUERY"), 93),                 # baseline 2026-10-07
    # added 2026-10-07: Korean-script and magazine-disc queries
    ("IA items: 디스펠 (Korean title)", "디스펠", 0),
    ("IA items: Чернокнижник (RU title; noisy — homonyms)", "Чернокнижник", 26),
    ("IA items: Net Power cover-disc dumps", "identifier:netpower_cd*", 31),
    ("IA items: PC파워진 / PC Power Zine", 'pcpowerzine OR "PC파워진" OR 파워진', 1),
    ("IA items: abalon software", "abalon AND mediatype:software", 2),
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
        if not q:
            print(f"- [skip] {label}: query not configured (see private/watch-queries.txt)")
            continue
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
