# Research: the Internet Archive trail for E2Soft & the lost demo

This is the reproducible evidence behind the project's central claim: **the official Dispel English demo is not, and was never, on the Internet Archive.** Everything here can be re‑run with `curl` (see [`tools/`](../tools/README.md)).

## 1. The download listing exists (and names the demo)

Archived E2Soft demo listing (works):

- <https://web.archive.org/web/20020212143720/http://www.e2soft.com/kr/download/demo_list.html?main=demo&sub_code=down01&page=&key=&keyfield=> *(the full query string is required — the shorter URL variant is not in the archive)*
- Later snapshot: `.../20031006183517/...` (given in the project brief)

Fetching the **raw** page (`id_`) and stripping tags reveals the demo rows. The Dispel row:

```
디스펠 영문 데모버젼   Dispel_Eng_D...   349MB   2001/09/25
```

Entered together on **2001‑09‑25** — the day E2Soft filled the library of its relaunched site, not a release day ([E2-RELAUNCH](sources.md#e2-relaunch)): War of Mirror EN (110 MB), the Korean War of Mirror demo (203 MB), **Dispel (349 MB)**, Droiyan 2 EN (394 MB), and the Samguk Tongil demo (28 MB) — all identified via the parsed 2003‑10 capture ([E2-LIST-0310](sources.md#e2-list-0310)).

## 2. Mapping the demo to internal ID `demo00013`

Each listing row carries two links — a detail link (`move.html?…&dw[id]=demoXXXXX`) and a download link (`download.html?id=demoXXXXX`). Ordered newest‑first, the IDs were:

```
demo00017 (Excalibug)  ← confirmed by archived file demo00017_excalibug.exe
demo00016 (Wanggun map editor, 153 MB)
demo00015 (War of Mirror EN, 110 MB)
demo00014 (War of Mirror KR demo, 203 MB)   ← identified 2026-08-01 via the 2003-10 capture
demo00013 (DISPEL, 349 MB)      ← target
demo00012 (Droiyan 2 EN, 394 MB)
demo00002 (Samguk Tongil demo, 28 MB)       ← identified 2026-08-01
```

The anchor is `demo00017` → `demo00017_excalibug.exe` (a real archived path), which locks the ordering and makes **`demo00013` = Dispel** solid.

## 3. Why the file itself is absent — the login wall

The download link redirects through `download.html`, whose archived body is only:

```html
<script language="javascript"><!--
  alert('회원으로 로그인을 해 주십시요.');   // "Please log in as a member."
  history.go(-1);
//--></script>
```

Confirmed for `id=demo00012/00013/00016/00017` — all identical (same content digest `YNSQHQKJFBL6WZDTUU5TFR7AESTHMZET`). The crawler hit the members‑only gate and never reached the file.

## 4. The direct file URLs were only ever 404s

CDX for the demo directory returns the demo binaries **only as HTTP 404**:

```
http://www.e2soft.com/kr/download/demo/demo00016_setup.exe      → 404
http://www.e2soft.com/kr/download/demo/demo00017_excalibug.exe  → 404
```

(`demo00013_*.exe` was never captured at all.) So the 349 MB binary is **not** in the archive in any form. ∎

## 5. What the archive *does* have (see found-media)

- Dispel retail patches **1.31 / 1.41 / 1.42** (real `.exe`, status 200).
- The full `/dispel/html/` product mini‑site and ~~about 27 recoverable `/dispel/img/` images (of ~120 capture rows)~~ 47 different pictures *(corrected 2026-12-25)* — inventory in [`../assets/image-manifest.tsv`](../assets/image-manifest.tsv).
- Other E2Soft games' demos/patches (Wanggun, War of Mirror, Samguk, Excalibug link, …).

## 6. Reproduce it yourself

```bash
# a) all Dispel-named captures
curl -s 'http://web.archive.org/cdx/search/cdx?url=e2soft.com&matchType=domain&collapse=urlkey&output=json&filter=urlkey:.*dispel.*&limit=1000'

# b) the demo directory (note the 404s)
curl -s 'http://web.archive.org/cdx/search/cdx?url=e2soft.com/kr/download/demo&matchType=prefix&output=json&collapse=urlkey&fl=original,timestamp,statuscode'

# c) the login-wall page (raw)
curl -s 'http://web.archive.org/web/20011109172747id_/http://www.e2soft.com/kr/download/download.html?id=demo00013&seq=12&sub_code=down01' | iconv -f EUC-KR -t UTF-8
```

## 7. Domains checked

- `e2soft.com` (+ `ns.e2soft.com`) — 14,002 CDX rows enumerated *(unfiltered `matchType=domain` query without `collapse`, run 2026-07-21; the commands in §6 show the narrower filtered variants)*. ⚠ **2026-12-25:** the two names keep different things. The folder `/dispel/img/steelbig/` answers 404 at `e2soft.com`, but three of its seven pictures are saved at `ns.e2soft.com`, one of them a screen of the English demo [DEMO-SHOTS-2612]: "lost" has to be checked on every name of a server, row by row.
- Possible Abalon domains: `abalonsoft.com`, `abalon.com`, `abalon-ent.com`, `abalongame.com` exist in CDX but are **unconfirmed** as the Korean studio (likely the unrelated western *AbalonSoft*). `abalon.co.kr` — 0 rows. Follow‑up in [`leads.md`](leads.md).

**Conclusion:** the demo must be recovered from a third party (collector, magazine disc, mirror, foreign release). The rest of the search is organised in [`search-log.md`](search-log.md) and [`leads.md`](leads.md).
[DEMO-SHOTS-2612]: sources.md#demo-shots-2612
