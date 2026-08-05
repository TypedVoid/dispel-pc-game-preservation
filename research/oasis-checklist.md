# OASIS (국립중앙도서관 web archive) — session checklist

> ✅ **EXECUTED AUTOMATICALLY 2026-08-05 — vector CLOSED.** `oasis.go.kr` is gone; the service lives at **`https://www.nl.go.kr/oasis/`**. The search form (`/oasis/contents/O1010000.do`, params `schKeyword`/`schSiteNm`) was queried directly for every keyword (디스펠, 아발론 스튜디오, E2소프트, 이투소프트, 거울전쟁, 드로이얀, 콜로세움) and every domain (e2soft, abalonet, e2net.co.kr, gamemeca.com, gazio, izky, dispelrpg, nemo838): **all 0건** except false positives (게임메카닉스 academic pages; gazio's hosting-service homepage; one modern e-sports article on gamemeca.com). OASIS never archived any of our sites. *The checklist below is kept for method reference only.*

OASIS = the National Library of Korea's web archive (collecting Korean sites since ~2004, **independently of the Internet Archive** — different crawler, different dates, possibly different login/robots handling). One session here either opens a brand-new vein or closes the vector cleanly. ~20–30 min.

## 0. Getting in

1. Try **<https://www.oasis.go.kr>** in a normal browser (our scripts were refused — a browser may pass without VPN).
2. If refused/timeouts → **KR VPN** ([manual-tasks §3c](manual-tasks.md)) and retry.
3. If the domain redirects or looks dead: go to **<https://www.nl.go.kr>** → look for **디지털컬렉션** (Digital Collections) → **웹사이트 아카이브 / 웹 자원** (OASIS was being folded into NLK's digital services). The Korean word to hunt in menus: **아카이브**.

## 1. Mini-glossary (what the buttons mean)

검색 = search · 웹사이트 = website · URL 검색 = search by URL · 수집일(자) = capture date · 원문보기 = view original · 관내(도서관내) 이용/열람 = **viewable only inside the library** · 보존 = preservation · 자료실 = file library/download section

## 2. Search by URL (the priority pass)

Feed these domains one by one into the URL/site search; for each, note **whether any capture exists + capture dates**:

```
e2soft.com          www.e2soft.com      ns.e2soft.com
abalonet.com        e2net.co.kr         gamemeca.com
dispel.gazio.com    helles.izky.net
dispelrpg.tistory.com    anakin.tistory.com
```

## 3. Search by keyword (second pass)

```
디스펠        디스펠 콜로세움      아발론 스튜디오
E2소프트      이투소프트           E2넷
거울전쟁 체험판    디스펠 데모
```

## 4. If ANY e2soft.com / gamemeca.com capture exists → the jackpot check

Navigate **inside** the archived site to the download areas and try the links:

- e2soft.com → `자료실` / `다운로드` → the **demo list** (디스펠 영문 데모버젼 row, id `demo00013`) → **click the download link**. Wayback failed here because of a member-login wall — a different crawler may have captured the handler differently, or archived the binary.
- gamemeca.com (their 자료실 was E2Soft-run) → patch listings → the **디스펠 1.22/1.23 rows** (`Patch122.zip` 446 KB, `Patch123.zip` 447 KB — bytes lost everywhere else).

If a real file starts downloading: **let it finish, do NOT rename**, note byte size (demo ≈ 349 MB; 1.22 = 446 KB; 1.23 = 447 KB), compute MD5/SHA1, and record the exact archived URL + capture date. Then the verification checklist in [`../lost-media/01-english-demo.md`](../lost-media/01-english-demo.md).

## 5. If a capture exists but says 관내이용 (in-library only)

Still a WIN — record the metadata (URL, dates, restriction note). Access can be solved separately (NLK visit by a Korean helper, NLK's reader registration, or an inter-library request). Do not skip logging it just because it's locked.

## 6. Bring back (paste into chat / log)

For every queried domain: `domain → hit/no-hit → capture dates → notes/screenshots`. Negatives matter too — a clean "OASIS has none of our domains" closes the vector permanently in [`dead-ends.md`](dead-ends.md).
