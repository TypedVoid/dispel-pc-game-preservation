# Dead ends — closed vectors registry

Every vector we have **checked and closed**, so nobody re-burns time on it. A documented dead end is a result. Source IDs resolve in [`sources.md`](sources.md); dates refer to [`search-log.md`](search-log.md) entries. **Re-open a vector only with new evidence.**

## The demo bytes themselves

| Vector | Verdict | Evidence |
|---|---|---|
| Wayback / e2soft.com demo files | ❌ never archived — member-login gate; direct `.exe` only as 404; 0 demo paths in 356 `e2soft.co.kr` URLs | [E2-GATE] [E2-DEMO404] [E2-ENG-KR] |
| archive.org (items, coverdisc collections, full-text) | ❌ only full-game ISOs (PL/ES); 0 demo | [LOG] 2026-07-21 |
| Exact filename `Dispel_Eng_Demo(.exe)` / `demo00013` anywhere | ❌ zero hits on Google/DDG/Brave/Bing/Yandex/Mojeek/Marginalia — not even dead-link mentions | [LOG] 2026-07-27/30 |
| Era Western demo mirrors (FilePlanet, 3D Gamers, download.com, GamersHell, Worthplaying, FileFront, Blue's News) | ❌ no Dispel entry ever (Wayback CDX). **2026-12-24:** the method was weak — most of these sites number their pages, so the name could not stand in an address; their own lists are read now, same result | [LOG] 2026-07-21 [RPGSITES-2612] |
| Live FTP / open directories | ❌ only 2 FTP search engines still exist (mmnt.ru, filesearching.com) — both zero; filepursuit/filechef/odcrawler/searchftps/filemare/filewatcher all dead; r/opendirectories full history: never mentioned **2026-12-22:** mmnt.ru and filesearching.com close their search pages to scripts (a human may use them); searchftps.net 403; napalmftp.com and davos-ftp dead; ftplike.com a casino page; archie.serialport.org's search switched off; no new FTP dump on IA [FTP-LIB-2612]. | [LOG] 2026-07-30 |
| Korean coverdiscs on archive.org (PCGM + GamePia, **every corpus issue Oct 2001→Feb 2002**; GamePia Sep-2001 closed via printed scans; PCGM has no Sep-2001 item) | ❌ ISO path-table triage: no `DISPEL` folder on any of 16 discs | [`coverdisc-corpus.md`](coverdisc-corpus.md) |
| IA items matching the keywords *coverdisc/covercd/bonus-cd/cover cd* with `mediatype:software`, 2001-09→2002-06 — **256 items, i.e. 256 of the 899 items in IA's own `coverdiscs` collection for that window** *(scope corrected 2026-08-29 — this is a keyword sample, not the whole corpus)* | ❌ resumable ISO path-table triage (2026-08-05): **0 batch signatures** — 241 clean, 14 packed (.7z/.zip — not Range-readable), 1 no-image. State: `tools/output/coverdisc_state.json` | [`../tools/ia_coverdisc_triage.py`](../tools/ia_coverdisc_triage.py) [LOG] |
| 넷파워 / Net Power coverdiscs | ❌ online-games-only CDs — Dispel structurally impossible there. **Wrong for 2000 (2026-12-26):** the second disc of July 2000 has patch 1.22 [NETPOWER-0007-2612] | [IA-COVERDISCS] |
| KGMA supplements catalog (KR cover-CD DB) | ❌ no Korean cover CD catalogued with any Dispel demo; `디스펠 시연판` OCR hits = false co-occurrences | [KGMA] |
| Korean webhard/P2P (Clubbox, Pruna, ed2k…) | ❌ unsearchable today (closed, 본인인증-gated); no filename traces in indexed posts | [LOG] 2026-07-27 |
| PL warez archives (peb.pl sole thread, chomikuj, GRYOnline files) | ❌ full-game rips only; GRYOnline never hosted a Dispel demo | [LOG] 2026-07-30 |
| RU (old-games.ru both threads read fully; rutracker ×3; gamestracker) | ❌ no demo ever seen; veterans: *"английской версии не существует"* **2026-12-25:** its list of 786 wanted Korean games has the retail discs only | [OG-RU] [LOG] 2026-07-30 [OGRU-2612] |
| CD-Action full-text 1999–2003 | ❌ zero Dispel/E2Soft coverage (bonus: 5/99 documents the E2Soft→PL-coverdisc pipeline via Lamesword) | [CDA-ARCH] |
| PC Gamer US coverdisc catalog 1996–2011 | ❌ checked title-by-title: no Dispel | [LOG] 2026-07-30 |
| **Russian demo** (Russobit-M) | ❌ **never existed as a public file** — the publisher's «Демки игр» shelf (4 captures, 2001-04 → 2003-04) and the game's own download page never list one | [RUSSOBIT-NEWS] |
| **Micromanía** (ES) full-text, #094–#107 (2002-11 → 2003-12) | ❌ zero Dispel / Zeta / Titanium — the Spanish release got no review, preview or coverdisc demo. **2026-12-27:** not quite: Zeta stands there as the seller of other games (nos. 104, 107). Sixteen later issues, to no. 130 of November 2005: no *Dispel* either [SCANS-2612] | [EU-COVERDISC-NEG] |
| **Czech Level / Score cover-disc runs, Hungarian PC Guru list** (2000–04) | ❌ no Dispel on any headline-game index | [EU-COVERDISC-NEG] |
| **61 Korean cover-disc images on IA** (Net Power 1999-12→2002-12, PCGM 2000-01→2001-04, GamePia 2000-02→2001-10), read over HTTP ranges | ❌ zero Dispel/Abalon/E2Soft/Colosseum signatures; one disc unread (GamePia No.54 CD2) | [IA-SWEEP-2608] |
| **P2P/DHT indexes** (solidtorrents, torlock, knaben, bitsearch, nnmclub, tapochek, rutor, torrentkitty…) + **kdisk.co.kr** file-name search | ❌ no demo, beta, Colosseum or batch sibling; the only KR package is a dead 2019 `디스펠.zip` (1.06 GB) — hash kept as a beacon | [P2P-2608] |
| **IA metadata search for `디스펠`** | ❌ 0 items archive-wide; nothing Dispel-related added since 2026-07 — use romanised terms, uploader accounts and disc-interior reads instead | [IA-SWEEP-2608] |
| **Checksum databases** — CIRCL's hashlookup with the US NSRL, asked for 3,363 sums of our discs' files — and Windows 10's own compatibility databases (2026-12-23) | ❌ nobody has catalogued a Dispel disc; only parts of InstallShield and DirectX are known | [HASH-LOOKUP-2612] |
| **The game's own file names over all disc lists** we hold: 38.1 million names from the discs that we have read since the summer (2026-12-25) | ❌ none of *Dispel*'s own data files, neither the folders `NpcInGame`, `MonsterInGame`, `ExtraInGame` nor `map1.gtl`, `dun03.btl`, `MulMonster.db`, `AllMap.ini`; no `Dispel_Eng…`, no `demo00013`. *Control:* the same search finds the two files called `dispel` that belong to *Dark Omen*. A demo under a foreign title would have been seen if it lay unpacked on the disc; one inside a packed installer would not | [LOG] |
| **GITISS**, the state portal of the Korean game industry, 175 archived list pages of 2004 (2026-12-23) | ❌ Dispel is product no. 778, February 2000; no demo | [GITISS-2612] |
| **Internet Archive full text, by language** — *Dispel* in 15 languages (688 items), Abalon Studio, E2Soft, Чернокнижник, Droiyan, Mirror War (2026-12-23) | ❌ spells, potions and dictionaries; about the game nothing we did not have, no demo | [IA-FTS-2612] |
| **Internet Archive full text, the Western languages** — *Dispel* in 16 more languages and in the English magazines of 1999–2007 (2026-12-24), and the text of 1,225 Russian, Ukrainian and Baltic issues searched with tolerance for reading errors | ❌ spells and dictionaries; the Russian press of 2001–2002 has advertisements and reviews, no demo | [MAGTEXT-2612] |
| **Export portals** (EC21, ECPlaza, tradeKorea, buyKOREA, Tpage …), asked by address in the Wayback Machine (2026-12-23) | ❌ no page named after E2Soft, Abalon or Dispel; 9 of 16 sites did not answer in full | [TRADE-2612] |

## Regions

| Vector | Verdict | Evidence |
|---|---|---|
| **Greece** (contract signed) | ❌ release very likely never shipped — ~~PC Master #125–162 (2000-05→2003-04): zero~~ *PC Master* 117–169 (2000-03 → 2003-11), searched again 2026-12-25 with room for Greek look-alike letters: one preview, in no. 130 of October 2000 [ECTS-PRESS-2612], nothing after it [OCR-SCRIPT-2612]; its cover discs #113–189 (2000-01 → 2005-07), read to the end 2026-12-23: zero; retromaniax.gr/insomnia.gr: zero | [PCMASTER-GR] [E2-HIS] |
| **Hungary** | ❌ never contracted; PC Guru 2001–02: zero (one D&D false positive); the cover discs of *GameStar*, *PC Guru*, *PC Format*, *Guru Gamer*, *CD Games* and *PC Games*, 2001-06 → 2005-12 — 544 images, 833,502 paths (2026-12-23): zero; 677 images of general magazines of the same years: zero; every disc of September 1999 → May 2001, 316 images, 651,087 paths (2026-12-26): zero [EARLY-DISCS-2612] | [PCGURU-HU] [HU-DISCS-2612] |
| **Romania** | ❌ *LEVEL*'s discs through a fan-made file index: 236 volumes, no month missing 2001-01 → 2004-12 (2026-12-23): zero **2026-12-25:** *XtremPC* nos. 1–62 in full text and its early discs: zero | [RO-DISCS-2612] [XTREMPC-2612] |
| **Bulgaria** | ❌ printed labels of 48 magazine discs, 40 of them from 2002-03 → 2005-12, read by eye (2026-12-23), and *PC Mania*'s own articles on the discs of eighteen months, 2002–2007 (2026-12-24): no Dispel; the text of 168 issues of six magazines, 2000-03 → 2004-06, searched with room for look-alike letters (2026-12-25): nothing [OCR-SCRIPT-2612] | [CEE-LABELS-2612] [MAGSITES-2612] |
| **Turkey** | ❌ *LEVEL*: its articles of 1997–2006 by title and keyword, and the disc lists of 2001-09 → 2003-10 with no month missing; 59 discs of the game magazines and 345 of the computer magazines read file by file (2026-12-23): zero | [LEVEL-TR-2612] [TR-DISCS-2612] |
| **Israel** | ❌ *Wiz* and *Freak* ended in 2001, before the time of the magazine-disc witness; the text of 106 issues, *Wiz* above all, has no Dispel (2026-12-25; a weak zero, since Latin words are lost in those scans [OCR-SCRIPT-2612]) | [CEE-LABELS-2612] |
| **Ukraine** | ❌ *Домашний ПК*: the printed contents of every disc, 2001-12 → 2005-12, read by eye (2026-12-24): no Dispel | [MAGTEXT-2612] |
| **Lithuania** | ❌ *PC Klubas*: 42 of the first 43 issues as text, the disc lists of numbers 3–25 by eye (2026-12-24): no Dispel. Open: *Žaidimų Šalis* and the Lithuanian *Game.EXE*, as far as their discs are not on the Internet Archive. **2026-12-25:** *Žaidimų Šalis*: six discs and the demo list of its site gameland.lt read, no Dispel; *Kompiuterija*'s disc lists of 2002–2004: none; six discs after the upload lie in the National Library [BALTIC-LIBS-2612] | [MAGTEXT-2612] [RU-DISCS-2611] [BALTIC-2612] |
| **Czech Republic** | ❌ *Score* 73–121 disc by disc, *GameStar* 47–84 by its own issue pages, *Level*, *Hráč* and *Doupě* on the discs we could read (2026-12-24): no Dispel **2026-12-25, evening:** the web magazine GameNet had a page on *Dispel* and a preview of 28 November 2000 (the preview is not saved); the 69 demos of its download site name no E2Soft title. The scanned papers and computer magazines of the libraries in Brno and Prague: nothing | [MAG0405-2612] [MAGSITES-2612] [EU-COVERDISC-NEG] [GAMENET-CZ-2612] [LIBTEXT-2612] |
| **Norway, Sweden, Finland, Latvia, Slovenia, by full text** | ❌ the national libraries' own text searches, 1999–2005 (2026-12-25): no *Dispel*, no E2Soft. Norway is the strongest: *Hjemme PC* complete, and the same search finds a demo of *Excalibug* | [LIBTEXT-2612] |
| **Brazil** | ❌ the archive Datassette: 484 magazine discs, 785,104 paths (2026-12-24): no Dispel | [DATASSETTE-2612] |
| **India** | ❌ the monthly *Digit*, 55 issues of 2001-06 → 2005-12 read as text (2026-12-24): no Dispel. *PC Quest* and *Chip* are not scanned on the Internet Archive. **2026-12-27:** four discs of these magazines are there and read, *PC Quest* of June and November 2001 and the Indian *CHIP* of January and March 2001: nothing [DISCMASTER-2612] | [MAGTEXT-2612] |
| **Germany** | ❌ never contracted; GameStar/PC Games/PC Action coverdisc DBs: zero | [LOG] 2026-07-21 |
| **France / Italy** | ❌ never contracted [E2-HIS]; no release evidence encountered in any sweep. France, 2026-12-24: the discs of the French magazine archive abandonware-magazines.org — its index of two million files and 432 discs read by us — zero; no review in the French press either | [LOG] 2026-07-31 [FR-DISCS-2612] |
| **Japan** | ❌ no era coverage at all; TGS 1999 reports name no Korean PC title but Lineage; no JP release/体験版. **2026-12-28:** the organiser of the show does name it, first in the Korean booth of March 1999 [TGS99S-2612] | [LOG] 2026-07-30 |
| **Taiwan demo (試玩版)** | ❌ none surfaced anywhere; TW vector = full 2-CD release only (held + mirrors) | [LOG] 2026-07-30 |
| VeryCD / mainland-CN ed2k indexes | ❌ gutted/no entry; only TW-derived shares circulate. **2026-12-27:** the index as saved in January 2011 is read now: no *Dispel* [P2P-2608] | [CANG-247] [LOG] |

## Acclaim (Western side)

| Vector | Verdict | Evidence |
|---|---|---|
| Today's "Acclaim" (2025 relaunch) & all successors | ❌ zero archival continuity: Ch.7 2004; Oak Point bought remnants *"did not acquire books and records"*; IP successors (Throwback/Liquid) hold only **shipped** titles — Dispel never shipped | [ACCLAIM-CORP] |
| Western trade press on the deal | ❌ no press release/news/exhibitor mention of Dispel/Abalon/E2Soft anywhere (Wikipedia Acclaim list incl. cancelled; Unseen64; GameSpot 2000 lineup; Blue's News; ECTS press) — deal documented **only** in Korean sources | [ACCLAIM-CORP] [INEWS-ACCLAIM] |
| acclaim.com Wayback (URL level) | ❌ zero dispel-named URLs 1999–2003 | [LOG] 2026-07-27 |
| Acclaim regional/community sites (co.uk, de, fr, es, it, com.au, co.jp, acclaimnation, acclaim.net, acclaimsports, acclaimstudios) | ❌ no dispel/abalon/e2soft URL; 331 pages of 2000–02 read — nothing (2026-10-08) | [ACCLAIM-REGIONAL] |
| Acclaim press media on archive.org (E3 2000 product disc, Aug-2001 asset disc, 2002 UK booklet, E3 2002 kit) | ❌ no Dispel — the E3 2000 disc predates the deal (2026-10-08) | [ACCLAIM-DISCS] |
| Test discs of a former Acclaim tester, published by collectors (18 PC builds), and the "Acclaim Entertainment Historical Archive" (6,409 file names) | ❌ no Dispel: Acclaim's own games, December 1998 → February 2000 and one of 2004; the discs not yet published stay a question for a person (2026-12-24) | [ACCLAIM-QA-2612] |
| Acclaim's 2004 bankruptcy and other dockets (CourtListener/RECAP) | ❌ "E2Soft" 0 (2026-10-08) | [WEB-2610] |
| Western magazine OCR on archive.org (full-text search) for Dispel + Acclaim | ❌ only E2Soft's World War II PR and the PL/RU releases (2026-10-08) | [IA-FTS-2610] |
| English-language Usenet `comp.sys.ibm.pc.games.*` (six groups, ~987k messages, 1993–2013) | ❌ no mention of the game (2026-10-08) | [USENET-PC] |
| Public résumés/portfolios linking Dispel to Acclaim QA or localisation (open web) | ❌ none indexed; LinkedIn needs a login (2026-10-08) | [WEB-2610] |
| Acclaim's SEC filings 2000–2002 (27 documents) + EDGAR full-text search | ❌ no mention of Dispel, E2Soft, Abalon or Korea — the deal was too small to report (2026-10-07) | [SEC-ACCLAIM] |
| ECTS Sept 2000 press kit on archive.org | ❌ it is **Sony's** kit (PS2/PSone discs — file lists inspected, no PC content) | [ECTS-IA] |
| Eurogamer ECTS 2000 diary | ❌ read in full: "Koreans on hand" but no names/titles | [LOG] 2026-07-30 |
| Trade-show material 1998–2002 (2026-11-25): KGMA for Milia 1999–2002, TGS autumn 1999–2001, E3 / ECTS 2002; IA's TGS directories (spring 1999, autumn 1999, autumn 2000); the Game Infinity **ECTS 2000** press CD (two dumps); show-site captures | ❌ no Abalon, E2Soft or Dispel — but **Abalon was at ECTS 1999 and SICAF '99** (found the same day) | [SHOWS-9901] [SHOWS-IA-2611] |
| wiki.redump.org (PC Zone coverdisc list) | ⚠ wiki defunct (404 site-wide) — list lost; retry via Wayback someday **2026-12-25:** the wiki is back at `wiki.redump.info`, the list with it | [LOG] 2026-07-30 [REDUMP-INFO-2612] |

## Patches (checked 2026-08-02; extended 2026-08-05)

| Vector | Verdict | Evidence |
|---|---|---|
| KR **Patch 1.40** via Wayback | ❌ sole capture = 404 (`/patch/Patch140.exe`, 2001-04-17); no capture on any other path/domain (full-domain CDX) | [PATCH140] **2026-11-25:** its real address was `/patch/dispel/Patch140.exe` (556 KB, listed 2001-03-30) — no capture there either. **2026-12-27:** its program is on our *Colosseum* disc, only the package is missing [BUILDS-2612] |
| KR **Patches 1.22/1.23 bytes** via Wayback | ❌ hosts identified (Gamemeca 자료실 with sizes/dates/ids; HelleS download dir) but **all direct file URLs = 0 captures**. Metadata fully recovered — bytes only via a Zeus Media backup or a collector. **2026-12-26:** ⭐ both are on magazine discs of July 2000, and these are for sale [NETPOWER-0007-2612] [POWERZINE-0007-2612] | [GMECA-LIB] [HELLES-DL] |
| `Patch107p.exe` (`/patch/`, game unattributed) | ❌ 404-only capture (2001-04-17, same crawl as the 1.40 404) | [GMECA-LIB]-era CDX, see log 2026-08-05 |
| Era download portals (toget.co.kr, myfolder.net) | ❌ zero `dispel`/`디스펠` URLs in either archive — *a weak test, since the addresses hold only numbers; MyFolder read properly 2026-12-24, ToGet is archived only from 2008 on* [KRLIBS-2612] | [LOG] 2026-08-05 |
| Gamemeca demo library (data_list 2000 + dn_demo_list 2001–02, 37 pages @200) | ❌ no Dispel demo row in any captured page (coverage partial) | [GMECA-LIB] |
| pre-1.31 `patch.zip` via Wayback | ❌ zero captures (mechanism attested by `patch.bak` only) | [E2-PATCHES] |
| ES / TW patches | ❌ none known (ES: no mention in [ABSOC]/[DOBLAJE-ES]; TW: none in sweep; ~~光譜 site Wayback still unchecked, open~~ its site was read on 2026-10-08 and has none [TTIME-WEB]) | [LOG] |
| **A Taiwanese version 1.43**, named on a collector's page (2026-12-28) | ❌ most likely a misreading of 1.42: on the picture the last digit lies beyond the edge of the screen | [TW-VER-2612] |

## Markets (physical)

| Vector | Verdict | Evidence |
|---|---|---|
| KR big box on live markets (KOBAY, Bunjang, Joongna) | ❌ zero listings (2026-07-31 snapshot; re-checked 2026-10-07 incl. 중고나라 — still zero; listings rotate — keep alerts) | [`marketplaces.md`](marketplaces.md) |
| Colosseum CD / beta CD ever sold anywhere | ❌ zero sale/trade traces ever; a single unanswered 2019 buy inquiry was seen during the sweep | [LOG] 2026-07-31; context [GMECA-5150] [RDR-COLO] |
| KOBAY / Bunjang / Danggeun, re-run 2026-08 | ❌ method-verified zero (KOBAY control query `게임` = 203 items; 디스펠 / 이투소프트 / 아발론 none across live, shop and ended lists). **중고나라 (Joongna) is unreachable to every route — unchecked, not negative** | [SWEEP-2608] |
| Yahoo Auctions TW / Mercari JP / Suruga-ya (2026-08) | ❌ film homonyms only / no items | [SWEEP-2608] |

## E2Soft / IDG follow-ups (checked 2026-08-01)

| Vector | Verdict | Evidence |
|---|---|---|
| English minisite Download section | ❌ menu = main + cont2–cont5 only — the EN minisite **never had a download item** | [E2-ENG-KR] probe |
| E2Soft `movie` category (down02) listing | ⚠ ids movie00006–movie00022 exist in handler captures, but the **listing page was never crawled** — titles/filenames unknowable from Wayback | [LOG] 2026-08-01 |
| IDG CyberJoy `dema/` directories | ❌ 97 captured URLs across a-e…t-z letter dirs: **zero dispel/droiyan/mirror** filenames; `opisy.txt` + dir listings captured empty. *(Caveat: crawler saw only linked files — weak negative, but PCWK's own Dispel page offered only the video)* | [IDG-CYBERJOY] probe |
| KRGsoft domains for the Droiyan 2 **English** demo | ❌ only Korean-era leftovers; `d2demo.zip` / `D2_demo/demo.r00` captured as 404. *(Bonus: several KRG archives ARE recoverable at 200 — `droiyan1.rar` 21 MB, `dro-online.rar` 19.8 MB, patch splits — sibling-preservation targets, not Dispel)* | [LOG] 2026-08-01 |

## Era community boards & fansites (checked 2026-08-03/04)

| Vector | Verdict | Evidence |
|---|---|---|
| The July-2000 board question *"디스펠 데모버젼은 않나오나여"* | ❌ post itself **never captured** — title survives only in adjacent-post navigation; all candidate nums fetched & excluded | [AB-BOARD] |
| Abalon board (403 posts, full keyword mine) for demo/beta/English leads | ❌ no demo/beta-distribution leads beyond the title trace; value = era contacts & webmaster procedure posts | [AB-BOARD] |
| HelleS guild zboard (287 archived pages, 2001) | ❌ **zero** hits for 데모/영문/베타/콜로세움/어클레임 | [HELLES] |
| Chollian (천리안) Dispel board | ❌ PC통신 service — never web-archived; closed | [AB-BOARD] |
| `dispel_ad1–3.zip` (siblings of the ad video) | ❌ zero captures on any abalonet path; `ad4` itself = 404-only | [AD-VIDEO] |
| `ihelles.com` guild photo galleries (2002) | ❌ HTML shells only — gallery images never captured; domain now dead (DNS) | [HELLES] |
| `my.dreamwiz.com/helles` (later guild host) | ❌ single 301 capture, nothing behind it | [HELLES] |
| `masang.gazio.com` / `ccc3.gazio.com` (guild-adjacent sites) | ❌ placeholder / frameset to dead hosts; nothing archived beyond roots | [HELLES] |
| E2NET's own boards (`e2net.co.kr`, Feb–Aug 2001, fully mined) | ❌ zero Dispel/Colosseum talk — Dispel players lived on abalonet's board instead | [E2-BOARDS] |
| `ns.e2soft.com` way-board + 2005 listings ~~(fully mined)~~ | ❌ map-board = Samguk only; 2005 pages = Gamemeca-branded, no Dispel. ⚠ **The host was not fully mined: its picture folders held three of the big press pictures, one of them a screen of the English demo** (2026-12-25) | [E2-BOARDS] [DEMO-SHOTS-2612] |
| `abalonet.com/DispelMulti.exe`, the ten multiplayer screenshots and six moving pictures of Abalon's site; E2NET's file section (2026-12-25) | ❌ none saved: no row for the program in any spelling, the pages of the pictures 404; E2NET offered eleven small files by March 2001, none of ours | [AB-MULTI-2612] |
| `www.e2soft.com/e2board` — E2Soft's first board, Dec 1999 → Feb 2002 (1,338 archived posts read 2026-11-25) | ❌ a 삼국통일 community (general, three faction boards, maps, Mirror War); Dispel named three times in passing; no demo, beta, Colosseum or export talk. About 5% of the general board's threads are archived | [E2-BOARDS] |
| Korean dailies' own archives for an English version or export demo — 전자신문 in full; 매일경제, 조선일보, 동아일보, 경향신문 by site search; 한국경제 in full for our names (in the browser); 중앙일보, 한겨레, 서울신문, 연합뉴스, 머니투데이, 헤럴드경제 empty (2026-11-25) | ❌ none mentions an English Dispel, a demo or a Western release; **no article ties E2Soft to Acclaim** except the investor's piece. The archives did give fourteen dated facts. **2026-12-23:** BIGKinds, 104 papers and broadcasters at once — the same, with six more facts | [ETNEWS-ARCH] [DAILIES-2611] [BIGKINDS-2612] |
| Gamemeca's own news, every item of 2000-12-23 → 2002-05-14 (5,901 items read 2026-11-25, in two ranges) | ❌ Dispel in three items, all before September 2001 (the two Colosseum notices and a server-company profile) and never afterwards; no English version, export, demo or library news — E2Soft's portal never announced the English demos, before or after it uploaded them | [GMECA-NEWS-2611] |
| Internet Archive cover and demo discs of **2000-05 → 2001-08** — 2,217 items, 3,158 disc images, 4.9 million paths read file by file (2026-11-25) | ❌ no Dispel, Droiyan 2 or Mirror War demo by name or size; only IDG's own promo show and patches on *PC World Komputer*. One unopened picture (`DISPEL_1.JPG`, French *Joystick* 118) **Limit (2026-12-22):** discs packed as an image inside a ZIP, RAR or 7z file were not opened — see [IA-PACKED-2612]. | [IA-COVER-0008] |
| Internet Archive cover and demo discs of **1998-11 → 2000-04**, before the Korean release — 3,229 items, 4,682 disc images, 8.0 million paths read file by file (2026-11-25) | ❌ nothing of Dispel, Abalon or E2Soft; homonyms only (Abalone, Dark Omen's `DISPEL.*`, a Droiyan picture on German discs of 1998) **Limit (2026-12-22):** discs packed as an image inside a ZIP, RAR or 7z file were not opened — see [IA-PACKED-2612]. | [IA-COVER-9804] |
| **Discs of September 1999 → May 2001 put aside as too early in December** — Hungary, France, items not filed as software, Redump's open packs, British dumps, pirate sets: 891 images, 97 lists, 1,545,638 names (2026-12-26) | ❌ nothing of ours; the months still missing are in [coverdisc-corpus.md](coverdisc-corpus.md) | [EARLY-DISCS-2612] |
| **Wide IA disc sweep**: Russian bootlegs, anthologies and compilations, demo collections of any date, software in Russian / Ukrainian / Baltic / Romanian / Bulgarian, undated CD-ROM items of 2000–2003 — 6,764 items with images, 9,968 images, 17.5 million paths (2026-11-25) | ❌ no Dispel demo, no Чернокнижник file, no English batch demo; homonyms only; one Droiyan 2 patch on a Russobit-M retail disc of 2003. The dated `cd-roms` items of 2000-05 → 2003-12, missed at first, were read separately (5,787 items with images, 8.6 million paths) — nothing **Limit (2026-12-22):** discs packed as an image inside a ZIP, RAR or 7z file were not opened — see [IA-PACKED-2612]. | [IA-WIDE-2611] [IA-CDROMS-2611] |
| **Chinese-language discs and software on IA** (2000–2004 and undated) — 2,145 items with images, 4,438 images, 6.9 million paths, incl. seven T-Time discs and part of 軟體世界's cover discs (2026-11-26) | ❌ no trial of 神鬼戰將 / 神鬼战将, no batch demo; homonyms of 封魔 / 神鬼 only; E2Soft's logo video on a 2000 disc of another title **Limit (2026-12-22):** discs packed as an image inside a ZIP, RAR or 7z file were not opened — see [IA-PACKED-2612]. **Limit (2026-12-24):** 185 items of 20 MB and more were missing from our list — see [IA-PAGING-2612]. | [IA-CHINESE-2611] [IA-FLYINGSB] |
| **Taiwanese cover discs, by a collector's own lists** (some 65 discs of 1995–2004, thirteen of them from October 1999 to July 2001; 2026-12-25) | ❌ none names *Dispel*, 神鬼戰將, 封魔誌, Abalon or E2Soft | [OGRU-2612] |
| Wayback index of 31 Korean ISP / portal / download hosts filtered by the batch's storage names (`demo0001[2-5]`, `Dispel_Eng`, `Droiyan2Eng`, `MirrorWarDem`, `SETUP_Eng`) (2026-12-02) | ⚠ method limit — a name filter over a whole large domain times out at the Wayback (504/503 on the first eight hosts); stopped rather than hammer the service. Hanafos, the one host read page by page, is done [HANAFOS-PDS-2611] | [LOG] |
| **Korean-language software and disc items on IA** (any date; Korean-titled magazine, cover-disc, trial and old-game items; everything naming the game or its makers, incl. uploads of 2026-09 → 11) — 1,547 items with images, 2,493 images, 7.9 million paths (2026-12-02) | ❌ no demo, trial, beta or Colosseum disc; only the known Spanish and Polish items and known siblings **Limit (2026-12-22):** discs packed as an image inside a ZIP, RAR or 7z file were not opened — see [IA-PACKED-2612]. **Limit (2026-12-24):** 379 items of 20 MB and more were missing from our list — see [IA-PAGING-2612]. | [IA-KOREAN-2612] |
| **Discs without an ISO image on IA** (`.bin`, `.nrg`, `.mdf`, `.iso.gz`, packed), 849 dated dumps with their file trees, and AtomicGamer's saved library of demos and patches (2026-12-24) | ❌ no Dispel among 157 images and the trees; the game lists of AtomicGamer have none of the makers' titles | [IA-NOISO-2612] |
| **Discs without a date on IA**, disc series under titles we had not asked for, and the British dumps of August 1999 to June 2001 (2026-12-25) | ❌ no Dispel among 1313 images with 1,888,648 file names and 135 directory texts | [IA-UNDATED-2612] [IA-SERIES-2612] |
| **Sorted yearly sets of old PC releases on IA**, 145 items, 1998–2007 (2026-12-25) | ❌ about 3,000 releases by name: no Dispel, Mirror War or Droiyan; one demo only, of another game | [IA-YEARSETS-2612] |
| **Whole disc sets under titles that say little, on IA** (Croatian *Bug* and *Enter*, Slovenian *Joker* and *Moj mikro*, Swedish *PC Gamer* and others), and discs with a second session (2026-12-24) | ❌ no Dispel among 859 images, 1,647,707 paths. 26,162 more items could hold the demo by size and date; they are being read | [DISC-SETS-2612] |
| ***Spēļu Pasaule*** (Latvia), five issues of 2000 and April 2002 by their text, the discs of May 2004 and November 2005 (2026-12-24) | ❌ no Dispel; ~~its other discs are not online~~ **2026-12-25:** its site gameland.lv read, and the printed labels of 24 discs, June 2003 → February 2007: no Dispel. Unread discs of 2001, 2002 and 2004 lie in Riga [BALTIC-LIBS-2612] | [LV-PRESS-2612] |
| ***Страна Игр*** (Russia), its printed disc lists, June 2001 → December 2005 (2026-12-25) | ❌ no Dispel in any of the 110 lists | [SI-DISCS-2612] |
| **Estonia**: file server gameland.ee (lists of 2002, 2005, 2006), forum of hinnavaatlus.ee, *Arvutikasutaja*, *Arvutimaailm* (2026-12-25) | ❌ no Dispel; 34 times the spell | [BALTIC-2612] |
| **Discs of which the archive shows only a part of the files** (2026-12-24), and the items that are not filed as software, asked the other way round | ❌ no Dispel on 350 discs read again nor on 1,063 new ones, 31 undated British magazine discs of 2000–2003 among them, nor on 85 packed ones; the reading goes on | [SHORT-LISTS-2612] [IA-MEDIATYPE-2612] |
| **Games magazines of mainland China as text** (2026-12-24): 家用电脑与游戏机, 电子游戏软件, 电子游戏与电脑游戏, 游戏天地, 软件与光盘, *Computer Fan*, 1999 → 2002, 79 million characters | ❌ one page on the game, in autumn 2000, without a demo; no mainland edition reported | [CN-MAGS-2612] [CFAN-2612] |
| **A demo of *Spells of Gold*** as a marker for the disc the witness had (2026-12-24) | ❌ none in 60 file lists with 20.2 million paths; only pictures and trailers. **2026-12-26:** no marker at all: the game was sold in many countries, Poland among them | [REDDIT-AS-2611] |
| IDG Poland's own download catalogue (`pcworld.pl/ftp/gry`, archived 2001–2002) for a playable Dispel demo (2026-11-25) | ❌ six Dispel files only — two videos, the slide show, three patches; no demo in any language. The rest of the archived site, read the same day — the issue archive (tables of contents only, no games section after January 2000, no cover-disc lists) and „Patche i dodatki" (drivers and program updates) — never names Dispel | [PCW-FTP] |
| **DIFECA 2001** (Seoul, 2001-07-27 → 31) for Dispel, Colosseum or an export demo (2026-11-25) | ❌ the organiser's own exhibitor list — 25 titles — has none; E2Soft's circle showed only 태조왕건 | [DIFECA-2001] |
| **KAMEX 2000 and 2001** (대한민국게임대전, Seoul, December of each year) for an E2Soft or Abalon stand (2026-11-25) | ❌ not on the printed booth list of 2000, no title in the hall guides of 2001 — no stand of E2Soft's own is known at any checked show after ECTS 2000 | [KAMEX-0001] |
| The magazines' own web sites of 1998–2000 (`pcchamp.com`, `netpower.co.kr`, `gamechamp.co.kr`, `gamepower.co.kr`) for a download page with a Dispel demo before 2001 (2026-12-01) | ❌ the Wayback holds only a few front pages (≤87 captures each), no download section and no Dispel path — Gamemeca's library, from June 2000, is the only archived one [GMECA-LIB]. **2026-12-26:** the publisher's own site, `powerzine.com`, was missing here; it is saved with 2,833 pages, and there is no demo either [POWERZINE-WEB-2612] | [LOG] |
| TGS autumn 2000 / spring 2001 / autumn 2001, SICAF 2000, Milia 2001, 2000 Korea Game Awards, SOFTEXPO 2000 (전자신문, 136 articles); Russobit-M's own show line-ups 2001–2003 (2026-12-01) | ❌ no Abalon, E2Soft or Dispel; Russobit showed only its own developers' games, never Чернокнижник. **Corrected 2026-12-25:** at the awards *Dispel* was entered; the daily we had read did not print the list [KGA-2000] | [SHOWS-2012] |
| Our own disc images below the file system — unreferenced sectors, file slack, data beyond the volume — and our executables for a dormant demo mode (2026-11-25) | ❌ six images clean (only the mastering programs' own blocks); fifteen original executables without any demo, trial or beta wording | [HIDDEN-2611] |
| LNK Mirror War community 2014–23 (1,703 pages mined) | ❌ **0 hits** — the sibling community never discussed Dispel/beta CDs (27% fetch errors — caveat) | [LNK-MW] |
| Era handles (P1-family, `bojogaeman`, `kiis-2u`) in Western indexes | ❌ nothing; **exception: one era handle → a 2018 modern-platform trace** — see [WEBRATE] (specifics → private P2). Naver-side checks = user-only | [WEBRATE] |
| HelleS stage-guide **part 1** (`fm392519&number=236`) | ❌ 0 captures under any query-param variant — lost; parts 2–13 recovered ([`../found-media/recovered/helles-stage-guide.md`](../found-media/recovered/helles-stage-guide.md)) | [HELLES-ROSTER] |
| ECTS 2000 booth photos (`e2_4.jpg`, `e2_7.jpg`) & Korea-pavilion video (`korea.asf`) in Wayback | ❌ photos 0 captures; `mms://` streams were never crawlable → recovery only via Zeus Media/Gamemeca backups or BBC-era footage | [GMECA-ECTS] |
| donga.com archive (DIFECA 2000 press) | ⚠ fully bot-gated (WebFetch + in-app browser) — **user-side task**, incl. Naver News Library | [LOG] 2026-08-05 |
| **OASIS — National Library of Korea web archive** (now `nl.go.kr/oasis/`) | ❌ queried directly (form reverse-engineered): **0 hits** for every Dispel/E2Soft/Abalon keyword & domain — the KR national archive never collected our sites | [LOG] 2026-08-05 |
| Usenet `han.rec.games` (Giganews mbox on IA) | ❌ downloaded & grepped: coverage starts **2003** (612 msgs, 0 hits) — ~~the 1999–2001 Korean Usenet window survives nowhere accessible~~ **wrong, corrected 2026-12-24:** another item (`usenet-han`) and Google Groups have the group from 1995 on; read, no demo and no beta | [LOG] 2026-08-05 [USENET-NAT-2612] |
| TW download portals (softking/toget.com.tw/spe.com.tw/udnpaper) Big5+UTF-8 神鬼戰將/封魔志 | ❌ zero in URL space; gamebase/gamer.com.tw + CN portals (skycn/onlinedown/pchome/duote) too large for CDX regex scans — method limit, not proof of absence. **GameBase read by its own lists 2026-12-24: no Dispel** [GAMEBASE-2612]; **samples of the lists of GamerSky, PChome, Tom, China.com, Yesky, eNet, 17173, GameSpot Taiwan and Gamemad read 2026-12-25: no Dispel** [PORTALS-2612] | [LOG] 2026-08-05 |

## Misc

| Vector | Verdict | Evidence |
|---|---|---|
| Simfile ID 29427 | ❌ **false trail** (our own determination, 2026-07-21) | — |
| **Official rating register (GRAC)** as a trace of the English demo or Colosseum | ❌ E2Soft's applicant list (2000–2003, 10 records) has **no English, demo or Colosseum entry** — only the two 2000-02-11 base-game records (12+ and all-ages) | [GRAC-RATING] |
| E2Soft/Abalon **non-page files** in Wayback (16 `WS_FTP.LOG`, `.txt`/`.bak`/`.exe`/`.asf`…) as a route to the demo's filename | ❌ no log touches a download or demo path; the `/html2/` staging pages of 2001-09-18/19 are empty templates; the leaked board table definition names columns, not rows (2026-10-07) | [E2-NONPAGE] |
| Gamemeca admin captures **after 2001-09** (incl. the Oracle table browser) | ❌ login stubs only; no 자료실 row for any E2Soft demo in the earlier ones either (2026-10-07) | [GMECA-ADMIN] |
| 藏經閣 #247 Taiwanese Dispel as a separate build | ❌ the retail TW install, Wise-repacked with an 8-byte no-CD patch (2026-10-07) | [IA-CANG-ISO] |
| Chinese-language disc items on IA — 105 items, 860 images incl. all 699 藏經閣 images, plus every 藏經閣 disc index (2,062 repack codes) (2026-11-06) | ❌ only the known Taiwanese repack (#247); no English demo, no Droiyan 2 / Mirror War; the 21 repacks of the demo’s size are other games | [ZH-IA-2611] |
| US trademark register (Justia mirror) | ❌ only later, unrelated DISPEL marks; WIPO bot-gated → human task (2026-10-07) | [TM-2610] |
| Text search for `COLOSSEUM SINGLE EDITION` over our disc images | ❌ 0 hits — the string is a **bitmap** (PL `SCREEN.BMP`), found by eye instead (2026-10-07) | [DISCS] |
| KOTRA 2001 game-industry report | ❌ E2Soft appears only with Mirror War's Taiwanese export in its indexed text; the PDF's text layer is unreadable without OCR (2026-10-07) | [ETNEWS-2001] **Read in full 2026-11-25** (the text layer is readable): the Asia / Oceania volume; E2Soft only for Mirror War; with six related KOTRA reports of 2000–2003 — no Dispel, licensee or Greek name [KOTRA-2611] |
| PC파워진 cover discs 2001-10 → 2002-02 (disc guides read on the scans) | ❌ no Dispel item, no English demo; only E2Soft's Korean Excalibug trial (2001-12) (2026-10-08) | [KGMA] |
| Zeta Multimedia's own site (Wayback) as a source of a demo or product sheet | ❌ Dispel/Droiyan 2/Mirror War listed 2004–05, product sheets never archived, no E2Soft downloads (2026-10-08) | [ZETA-WEB] |
| ~~光譜資訊's website~~ | ✅ found later the same day: `www.ttime.com.tw` (T-Time) | [TTIME-WEB] |
| Greek licensee 벤더스인터액티브 by web search (Vendors/Venders/Benders Interactive) | ❌ no match (2026-10-08); re-tried 2026-11-06 with Korean queries (이투소프트 + 그리스) and Greek distributor overviews (Wikipedia "Video games in Greece", Sega Retro's Greek PC list) — still unidentified; the Greek *PC Master* of October 2000, which previews the game, names no Greek publisher [ECTS-PRESS-2612]; its issues 117–163 have 404 times a firm or a title with "Interactive", none of them like this name (2026-12-25); Greek shops and games sites of 2000–2004 and some thirty likely addresses: nothing [GREECE-2612] | [ETNEWS-2001] |
| KIPRIS (Korean trademark register) for Dispel / Colosseum / Abalon | ❌ no such mark; Abalon filed nothing (2026-10-08) **2026-12-22:** TMview (22 DISPEL marks in classes 9 and 41) and the US Copyright Office's public records — none of ours. | [TM-2610] |
| GRAC register, Latin title `Dispel` / `DISPEL` | ❌ no record (2026-10-08) | [GRAC-RATING] |
| English strings in the TW and ES `Dispel.exe` | ❌ none beyond those shared with the KR and PL executables — compiled per language (2026-10-08) | [STOREDB-EN] |
| Recovered English lines/names of the English data on the open web | ❌ zero pages (2026-10-08) | [WEB-2610] |
| Korea Game White Papers 2001–2003 (export tables) | ❌ Dispel only in the 1999 pre-production grant list (2026-10-08) | [KOCCA-WP] |
| Scene release databases (srrDB, predb, xREL) | ❌ only the Polish full game `Dispel.PL-PPTCLASSiCS` (2012) (2026-10-08) | [SCENE-DB] |
| Unofficial CD and DVD sets, 2000–2005 | ❌ no Dispel: 181 items on the Internet Archive (*Twilight*, *Crazy Bytes*, *Best of Warez*, *Neo*, *Blade* …), 449 images, their menus' own contents lists, and the search of the *Twilight* catalogue (2026-12-23) | [WAREZ-CD-2612] |
| ECTS 2001: exhibitor directory, KGPC pavilion (G505) and the 27-firm Korean list (전자신문 2001-08-30) | ❌ E2Soft did not exhibit; Mirror War shown by eSofnet, a Droiyan title by the KGPC (2026-10-08) | [ECTS-2001] |
| E2Soft's Western PR in magazine OCR (incl. PC Fun ES 2000-11) | ~~❌ WWII only, never Dispel (2026-10-08)~~ **reopened 2026-12-25:** the Greek *PC Master* of October 2000 previews Dispel, and two magazines had a beta of the war game [ECTS-PRESS-2612] | [IA-FTS-2610] |
| Co-traveller English demos (Mirror War, Droiyan 2) on Western cover discs; GameSpot pages | ❌ none (2026-10-08); ~~MobyGames is a method limit (Cloudflare)~~ — it opens in the owner's Chrome, and its page (edited 2026-12-03) lists no demo and no English release [MOBY] | [IA-FTS-2610] [WEB-2610] |
| eSofnet's site (about 85,000 URLs: English pages, about 260 press clippings, downloads) | ❌ no Dispel, no English demo; Mirror War's sequel was eSofnet's (2001-12) (2026-10-08) | [ESOFNET-WEB] |
| Dream Enterprise's site (`dream21c.co.kr`) | ❌ no Dispel or E2Soft; WWII videos and play files listed, never archived (2026-10-08) | [DREAM-WEB] |
| Korean IT company directory 2002 | ❌ E2Soft, Abalon and Zeus Media are not among its 3,859 companies; a selection, not a register (2026-12-23) | [IT-DIR-2002] |
| KGPC site `gameinfinity.or.kr` (English pages, show guides) | ❌ no Dispel or E2Soft page among those read — partial check (2026-10-08) | [ECTS-2001] **Completed 2026-11-06:** all 2,610 content pages of 2000–2002 read — company profiles of Abalon and E2Soft, no demo, export page or media file [KGPC-2611]. **2026-12-25:** that was a selection from some 36,000; the lists of the joint stands of 2000 and 2001 do not name E2Soft either [EXPORT-AID-2001]. |
| E3 2001 Korean exhibitor reports (넷파워 2001-07, PC파워진 2001-06, 전자신문 2001-05-16) | ❌ E2Soft absent — no E2Soft show presence in 2001 (2026-10-21) | [ECTS-2001] |
| Chinese magazine OCR with spaced characters (Soft World 2001–02, CFAN 2000) | ❌ previews and release blurbs only; no 神鬼戰將 trial on any disc listing (2026-10-21) | [CJK-OCR] |
| 老光盘交流群 sets on IA (29 sets, 105,692 files) | ❌ no Dispel-family file name; the 2002 大众软件 disc holds utilities (2026-10-21). **2026-12-23:** that was a search of file names only — of the discs themselves 1153 more are read since, magazines and yearbooks first: zero | [CJK-OCR] [IA-CAP-2612] |
| **大众软件** (*Popular Software*, China), 54 issues, 2000-01 → 2002-03 — contents, the disc lists of 2001-09 → -12, the reports from E3 2000 and ECTS 2000 (2026-12-23) | ❌ no article on Dispel, no demo on the discs listed | [POPSOFT-2612] |
| **电脑报** (Chinese weekly), the text of 2000–2002 and the titles of 2003 (2026-12-23) | one preview, No. 36/2001 [DNB-2001]; ❌ no demo, no mainland publisher or release | [DNB-2001] |
| Daum cafe / blog / web search (via Chrome) | ❌ no English-demo trace; the PC파워진 readers' cafe needs a login (manual task) (2026-10-21) | [DAUM-CHROME] |
| Large Korean portals (24 domains) by filtered CDX; Activision 2000–01 | ⚠ method limit — the Wayback Machine refused the scans (2026-10-21) | [WEB-2610] |
| DemoLand (`demoland.co.kr`): game pages 2001-09-15 → 2002-02-18 (215) and news 2001-06 → 12 | ❌ no Dispel, no E2Soft English demo — while 150–235 MB Korean demos were carried (2026-10-21) | [DEMOLAND] **2026-11-25:** the first year as well — all 1,959 captured game pages of 2000-09-29 → 2001-09: no Dispel, no E2Soft English demo, although other Korean export demos were posted |
| Game Best (`gamebest.com`): 2001 demo database (entries 640–711) and the later database (894 of 1,916 pages, all up to 830) | ❌ no Dispel and no English demo of the batch — while E2Soft's Korean demos were mirrored as they appeared (2026-10-21) | [GAMEBEST] |
| 하나포스 자료실 (`pds.hanafos.com`) — RPG and strategy categories, every archived listing and detail page (1,148 + 723 titles, 1999–2004) (2026-11-14) | ❌ only E2Soft’s **Korean** demos (Mirror War as `demo00014_MirrorWarDemo.exe`, 2001-09-27; Excalibug) — no English batch demo, no Dispel file at all; ≈⅓ of the batch week’s ids unarchived. **2026-12-25:** the older address `pds.hananet.net` has the shelves' own lists by size for November 2001 → February 2002: no file of 345–365 MB but one online game of 2000 | [HANAFOS-PDS-2611] [HANANET-2612] |
| Gamemeca 자료실, 2003–2011 system — the demo library’s full list from #1 (2000-06-03) to #837 (2003-12), and 377 pages of the 고전게임 user uploads (2026-11-14) | ❌ no Dispel or English batch demo; the public numbering jumps from 2001-09-22 to 10-08 — not an empty week, but gold-only rows left out [GMECA-PRE-2611]; 고전게임 seen ≈10 % (4,916 rows) — nothing; **2026-11-26:** the system's own host `download.gamemeca.com` adds 4,078 고전게임 rows, 794 entry pages and two smaller sections — nothing | [GMECA-LIB2-2611] |
| **Gamemeca's paid members' site** (`prewww.gamemeca.com`, 파워업 서비스, 2001–2003): the staff's list, the gold-only list, the demo, video and patch lists, the request board (2026-11-25) | ❌ about 3,400 distinct files listed, numbering unbroken through 2001-09-17 → 10-11 — no Dispel demo, no English demo of Droiyan 2 or Mirror War; E2Soft's Korean files (태조 왕건 map editor, patches, trials) are there within a day of their release | [GMECA-PRE-2611] |
| **Gamemeca's own boards** (`bbs.gamemeca.com`, 2001–2003): the old role-playing board (23 index pages, 143 posts of April 2001) and the 2001 community lists and the other boards' indexes (about 2,000 list pages, 15,308 thread titles in all) and some 1,830 archived posts (2026-11-25/26) | ❌ Dispel named twice in April 2001 (how many CDs; a question whose text is lost) — no Colosseum, English version, demo, E2Soft or Abalon; a thin sample (the role-playing board alone held 23,733 posts) that stops before autumn 2001; the 2003–2005 community host has rooms for 27 current games only (7,599 threads) — none for Dispel | [GMECA-BBS-2611] |
| 게임세상 (`hahoo.new21.net`), `okbari.net`, `gamei.co.kr`, `game24.co.kr`, `kwo2000.com` | ❌ no demos of the batch, no Dispel patch (2026-10-21) | [GAMEBEST] |
| Softpedia games (via Chrome) | ❌ no Dispel, Droiyan or Mirror War; calibration: the English E3 2001 *Arcturus* demo is there (2026-10-21) | [WEB-2610] |
| L&K Logic Korea's 2001 boards (~730 posts) | ❌ no Dispel; one question about English Mirror War screenshots (2026-10-21) | [LNK-MW] |
| KGPC "newgame" pages (2000–01) | ❌ member link list only (Abalon, E2Soft) (2026-10-21) | [ECTS-2001] |
| KGMA: an E2Soft promotional demo CD; PC파워진 download charts after 2000-10 | ❌ none found (2026-10-21) | [KGMA] |
| Russian magazine cover discs and AG.ru | ❌ a review (Mega Game 2001-09) and patch 1.01; no demo (2026-10-08) | [IA-FTS-2610] |
| Russian and Lithuanian magazine discs of 2001–2004 on IA outside the `coverdiscs` collection — 128 items, 168 images, 197,391 paths (Game.EXE, Igromania, Mega Game, Хакер, Страна Игр, Навигатор, Мир ПК, *Žaidimų Šalis*, *PC Klubas*, *Kompiuterija*) (2026-11-25) | ❌ no Dispel file, no batch demo, no 340–372 MB file; ~~IA's runs are thin in 2002–2004, so discs IA lacks stay open~~ **corrected 2026-12-22:** *Игромания* and *Game.EXE* are almost complete on IA for 2000–2004, no Dispel in DiscMaster's index of them; open are ~~*Страна Игр*~~ (closed 2026-12-25 [SI-DISCS-2612]) and the Baltic magazines — *PC Klubas* closed 2026-12-24 [MAGTEXT-2612], the others in part [BALTIC-LIBS-2612] | [RU-DISCS-2611] [DISCMASTER-2612] |
| Central and Eastern European magazine discs of 2001–2004 on IA — 250 items, 455 images, 696,623 paths (Czech *GameStar* / *Level* / *Chip* / *PC World*, Croatian *BUG*, Bulgarian and Hungarian discs) (2026-11-25) | ❌ no Dispel file, no batch demo; Latvian, Estonian, Ukrainian and Romanian discs are barely on IA. **2026-12-23:** the Hungarian game magazines are, filed as *data*, and are read [HU-DISCS-2612] | [RU-DISCS-2611] |
| T-Time news/support pages (86, 2001–03) | ❌ no Dispel trial announced (2026-10-08) | [TTIME-WEB] |
| Spanish portals, TW/CN "trial" searches, Daum, later Korean press on the Acclaim deal | ❌ nothing new; Daum and DuckDuckGo are method limits (2026-10-08) | [WEB-2610] |
| Japan (ディスペル / E2ソフト / a Japanese E2Soft joint venture) | ❌ nothing (2026-10-08) | [WEB-2610] **2026-11-25:** the joint venture is now dated — in existence by August 2000 according to E2Soft's investor [DAILIES-2611]; still unnamed; **4Gamer's monthly news indexes of December 2000 → June 2002** read the same day — no E2Soft, Dispel, Abalon, Mirror War or Droiyan headline, and a search of the Impress, ITmedia and ASCII sites finds no E2Soft partner |
| 유병현 (E2Soft export director) — later career on the indexed web | ❌ not traceable without Naver (2026-10-08) | [WEB-2610] |
| T-Time's archived downloads (131 files, 2000–04) as a source of a Dispel patch or demo | ❌ none for Dispel (2026-10-08) | [TTIME-WEB] |
| Build paths / PDB names in any `Dispel.exe` (KR, Colosseum, PL, TW, ES) | ❌ none — release builds without debug paths (2026-10-08) | [STOREDB-EN] |
| English-build art shared by TW and ES (files identical in both, absent from all KR/PL versions) | ❌ ~~only `map/cat1.btl`, most likely a colour variant, no text (2026-10-08)~~ **2026-12-25:** none; that file is the Korean one for the other colour mode. The two share only the files of patch 1.31 and three title pictures renamed to English | [STOREDB-EN] [EDITIONS-2612] |
| Names of the game's own files (`Magician.spr`, `Message.trc`, `PartyRef.ref`, `monmap1.txt`, `goking2.spr` and others) in 23 million file names of our disc sweeps and on DiscMaster; 29 checksums in CIRCL's public hash database, which holds the NSRL's lists | ❌ nothing of Dispel anywhere (2026-12-25) | [EDITIONS-2612] [ES-WORKFILES-2612] |
| English layer in the Polish and Russian data | ❌ none — 45 Polish "matches" are identical words or names, Russian 0 (2026-10-08) | [STOREDB-EN] |
| Names of the TW localisers in the TW media (installer, autorun, data) | ❌ none (2026-10-08); the ES side is credited in its own `Credit.avi` | [IA-ES] |
| Era Korean game portals in Wayback (≤2004): gamechosun, gamespot.co.kr, gameabc, gamenote, gameshot, gamezone, kgames, gamepark, nownuri… | ❌ no Dispel/E2Soft paths; GameShot's own 2001 search for 디스펠 returned 0 articles. *Large domains (hitel, chollian, dreamwiz, naver, inven, thisisgame) timed out — not covered* **2026-12-25:** GameChosun's articles are still online under bare numbers, and were read there; GameTime has over 21,000 archived pages, its demo list was read whole. No demo, no English version | [DELTA-2610] [KR-LIVE-2612] [GAMETIME-2612] |
| **Korean web directories** (Yahoo Korea, Naver, Empas, Simmani, 2000–2004) as a way to pages we did not know (2026-12-25) | ⭐ worked: a category for *Dispel* led to two unknown reviews and to the list of the download sites of September 2001; ❌ no demo in what is saved of them (one, the Dongseo Game Channel, not read) | [KR-DIRS-2612] [KR-SITES-2612] |
| **Gamemeca's own pages of the game** (`gm_id=gp104200000045`), five copies of its download page, August 2001 → April 2003 (2026-12-25) | ❌ only the patches 1.22, 1.23 and 1.31; the English demo was never attached, though other games there have their demos | [GMECA-GAME-2612] |
| **Gamerpolis, GameBee, GamesDoor, GameTurbo, GameMadang, Gamezone21, GameExit**: file sections and demo lists (2026-12-25) | ❌ no *Dispel* demo; E2Soft's *Mirror War* demo on three of them | [GPOLIS-2612] [GAMEBEE-2612] [KR-SITES-2612] |
| Korean markets, Oct 2026 (KOBAY incl. a visual review of 88 PC-game lots, 중고나라 now reachable, 번개장터, 당근, 옥션, 알라딘, 헬로마켓) | ❌ no Dispel, Colosseum or E2Soft disc; sibling titles and disc-less magazines only | [MARKETS-2610] |
| Korean bulk lots of old PC-game CDs, checked by photo 2026-10-23 (번개장터 7 lots, 당근 39 lots / 162 photos, 중고나라 8 lots / 53 photos, KOBAY 12 lots / 17 photos) | ❌ no Dispel, Colosseum or E2Soft disc in any photo; listings name siblings only (거울전쟁, 드로이얀, 태조왕건) | [MARKETS-2623] |
| IA account mirroring the DCInside lost-media scene (93 items, 2026) | ❌ file lists of every item grepped — no E2Soft/Dispel/sibling names; its PC플레이어 2004-08 disc is an online-game promo | [DELTA-2610] |
| `www.gamemeca.com` CDX as a route to 자료실 binaries | ❌ **closed by the operator's own logs**: twelve archived Webalizer months list HTML paths only; binaries were served from `ftp.gamemeca.com` (six category directories, never crawled) — a backup ask, not a crawl target | [GMECA-ADMIN] |
| Russobit-M's official Чернокнижник forum (12 topics, 2001) | ❌ index captured once; zero thread captures — lost | [RUSSOBIT-NEWS] |
| Colosseum footage on video platforms | ❌ no gameplay anywhere (YouTube / bilibili). Only a 79-s title-screen/credits clip of the public mail-out v1.3 appeared on 2026-09-04 (Fureksu Clips) — the owner confirms nothing new | [YT-MINE] [DELTA-2610] |
| KGMA re-sweep before new ingests | ❌ corpus unchanged since 2026-04-13 (re-checked 2026-10-07; the community notes the operator has been inactive 6+ months); the magazines we need (PC플레이어 2000–02, 게임피아 1999–2002, PC게임매거진 2001–02) are still absent | [KGMA] |
| Bahamut / PTT / Baidu community content for 神鬼戰將 | ❌ Bahamut: one news item ever (the 2001-09-12 launch promo), zero user content; PTT: three 2015 threads, all harvested; Tieba / bilibili search API ~~/ gamebase~~ unreachable (method failure); GameBase opened 2026-12-24 [GAMEBASE-2612]; all of Bahamut's headlines of 2000-11 → 2002-12 and 25 saved pages of its boards read 2026-12-25: nothing more [PORTALS-2612] | [BAHA] [PTT-MEGA] [SWEEP-2608] |
| ~~"Lord of Darkness" subtitle~~ — **REOPENED & SOLVED 2026-08-05**: a primary print source exists — PC게임매거진 1999-05 p.152 prints "LORD OF DARKNES[S]" under the logo ([press timeline](press-timeline.md)) [KGMA]. It was an **era pre-release subtitle**, later dropped. "LegionSword" credit remains an aggregator artifact | ✅→❌ | [KGMA] [LOG] |
| Lore terms (Daemonlon/Piachi/Galgadol) on EN web | ❌ ~zero footprint → era English press push never happened | [LOG] 2026-07-27 |
| **Official EN vocabulary sweep** (Daemonlon/Deamonlon/Nahashi + all character names from the EN site) | ❌ **zero hits web-wide** — nobody who had the English build ever described it in an indexed venue; strings now serve as identification/alert keys | [E2-ENG] [LOG] 2026-08-05 |
| EN character-art files (`/e2/english/dispel/character/*.bmp/.gif`) in Wayback | ❌ directory listing only; 0 art captures → Zeus-ask item | [E2-ENG] |
| `dispelrpg.tistory.com` fan blog | ⚠ now 404 — itself lost media; check Wayback. **Its 2025 mobile-API captures (post-list JSON) still do not replay one year on** (404 on all nine, uniform negative length in CDX ⇒ defective records); posts /2–/3 stay lost — off the recheck list (2026-08-29) | [LOG] [DISPELRPG-TISTORY] [SWEEP-2608] |
| tcrf.net/Dispel via automated fetch | ⚠ AI prompt-injection honeypot — **browser only** | [TCRF] |
| E2Soft `*_read.html` detail pages (paramless captures ×31) | ❌ all render empty templates; only movie00012's parameterized detail was ever captured | [E2-DL-LISTS] 2026-08-05 |
| Page 2 of e2soft `patch_list`/`movie_list` + page 2 of Gamemeca `dn_movie_list` | ❌ never archived (Dispel-era rows would sit there) | [E2-DL-LISTS] [GMECA-LIB] |
| `ftp.gamemeca.com` (movie-storage FTP) | ❌ zero file captures (403 root) → Zeus-ask item, not a crawl target | [GMECA-LIB] 2026-08-05 |
| Gamemeca 2003-era `download/movie/download.html?seq=…` handlers (~200 captures) | ❌ sampled — render empty (JS/gate) | [LOG] 2026-08-05 |
| `ftp.e2soft.com`, `ftp.abalonet.com`, `pds/file/download.e2soft.com` | ❌ zero Wayback captures — no FTP/storage subdomain was ever crawled for either company **2026-12-25:** nor does any saved Korean page give a bare number as the address of such a server: 38 numbers in 13,550 pages, none near our names | [LOG] 2026-08-05 |
| Host guesses round 2 (dispel.kr, dispelonline.com, abalon.net, e2net.com…) | ❌ zero or modern homonyms (2021+ shops/spam) | [LOG] 2026-08-05 |
| Bot-walled engines/APIs (round 2, 2026-08-05): Bing HTML (empty results container to fetchers), Invidious public instances (all HTTPError), grep.app (still 403/429), Wayback `__wb/search/anchor`, KGMA `image-search` POST (CF 403) & `ai-stream` & comments API | ⚠ method-fails, not negatives — **real-Chrome retry (same day): upload + full page-category selection OK, backend still "이미지 검색 중 오류" ⇒ server-side outage; parked in [leads](leads.md)** | [LOG] |
| "Dispel" hosts from the Wayback keyword sweep: `dispel-dispel.hp.infoseek.co.jp` (JP music group), `dispel.net` ("project dispel" — UK personal RPG/affiliate domain), `dispel.ru` "Rise of Darkness" + `dispel.clan.su` (Russian **Lineage 2 private server named "Dispel"**, 2005–08), rest = hair-care/security firms | ❌ all homonyms — no game content | [WB-KEYWORD] |
| btdig.com & Naver search from the real-Chrome session | 🚫 policy-blocked on both our browser surfaces — stays a user-manual task (§3/3b) | [LOG] |
| Coverdisc window 2002-07 → 2004-06 (the gap our first sweep left), incl. **51 Spanish-language discs around the ES release of March 2003** — again a keyword sample: **170 of the 2,128 items** in IA's `coverdiscs` collection for that window | ❌ **170 IA items probed by ISO path-table triage, 0 batch signatures** (162 clean / 5 packed / 3 no-image). With the 256-item 2001-09→2002-06 corpus, the archived-coverdisc lane is now closed on **both** sides of the release window | [LOG] [IA-SIBLINGS] |
| **IA disc images read file by file** (2026-10-23): 5,976 items — `coverdiscs` 2001-09 → 2004-06 in full, undated items with a 2001–04 year, Korean software, demo / magazine discs outside the collection; every path + size + date | ❌ **no Dispel, Droiyan 2 or Mirror War file by name or by size (≈349 MB)**; ExcaliBug (Dinamic) and Abalone homonyms only; completed: **6,280 items, 11,604 disc images / archives** (full Gamepia and PCGM runs, Chip CZ 2001–02, PC Gamer 2001-09 → 2002-01, DVD Gamer 100, PC Format DVD 2002…); residue: PC Master GR `.daa` (covered by OCR), Micro Dingo `.mdx`, three PC images without ISO9660 **Limit (2026-12-22):** discs packed as an image inside a ZIP, RAR or 7z file were not opened — see [IA-PACKED-2612]. | [IA-FULLLIST] |
| FTP game mirrors on IA (ftp.sunet.se games + pc, ftp.funet.fi, games.mirrors.tds.net, gamefiles.blueyonder.co.uk, ftp.gamers.org) and the **Hidden Palace** prototype wiki (2026-10-23) | ❌ no Dispel / E2Soft path; the mirrors had dropped 2001 demos by their 2012–14 snapshots; Hidden Palace: 0 for every title. ⚠ The Archive Team **FilePlanet** save is access-restricted — unsearched | [FTP-HP-2623] |
| Era Korean FTP / PDS hosts in the Wayback (21), Chollian PDS gamebox boards, mmnt.ru, old FTP search engines (2026-11-06) | ❌ no Dispel / E2Soft / batch path; Chollian had a **Droiyan 2** file room, but every captured board page is an error stub | [FTP-KR-2611] Also the game / download sub-domains of 35 portal and ISP hosts (`game.daum.net`, `game.naver.com`, `pds.hanafos.com` …), CDX 2000–2004: zero matching URLs. **2026-12-25:** the libraries themselves opened and read [KR-PROVIDERS-2612]. |
| All 2,388 FTP-server dumps on IA (`ftpsites`, `archiveteam_ftp`) — 705 content lists + 3,666 archive listings read (2026-11-06) | ❌ no batch file by name; no 340–372 MB file dated 2001; residue 202 restricted / erroring items and 1,079 unlistable archives | [FTP-IA-2611] |
| E3 1999 / E3 2000 official exhibitor directories and the E3 2000 media-kit exhibitor list (VGHF, 2026-11-06) | ❌ no E2Soft / Abalon / Dispel entry — only the Korean government pavilion (stand 5000 / 6053) ⇒ Dispel shown inside it **(inference withdrawn 2026-11-25: the 1999 pavilion roster lacks Abalon [SHOWS-E3-1999])** | [VGHF-E3] |
| Press kits and press / media discs 1999–2003 on IA — 647 items, 659 images read file by file, incl. Acclaim's E3 1999 and E3 2000 product-information discs (2026-11-06) | ❌ no Dispel / E2Soft / Abalon / Droiyan 2 / Mirror War file by name or size; the two `.7z` *Play* discs (Sep 2001 – Feb 2002) downloaded and read: Sony PS2 press discs, no PC content **Limit (2026-12-22):** discs packed as an image inside a ZIP, RAR or 7z file were not opened — see [IA-PACKED-2612]. | [PRESS-IA-2611] |
| Redump packs on IA, 45 with some 3,547 magazine and demo discs (2026-12-24) | ❌ no title of ours; 233 discs of 2000–2005 in the open packs read, no Dispel. 463 stand in packs that need a login | [REDUMP-PACKS-2612] |
| Magazine discs of July 2004 → December 2005 on IA (2026-12-24) | ❌ 482 images, 1,128,846 paths, no Dispel; the rest is being read | [MAG0405-2612] |
| Korean markets, 2026-11-06 (KOBAY 58 lots / 176 photos, 번개장터, 당근, 중고나라) | ❌ no Dispel or Colosseum; a sealed 거울전쟁 Advanced only | [MARKETS-2611] |
| Bunjang through its shop for buyers abroad, some 2,800 titles and 121 offers by photograph; KOBAY, Hellomarket and YouTube for the discs with the lost patches (2026-12-26) | ❌ no *Dispel*, *Colosseum* or beta. ⭐ But the two magazine sets are there | [MARKETS-2612C] |
| Magazine sets of spring 2001 on Bunjang, searched by the full games on them, for the package of patch 1.40 (2026-12-27): *PC Player* of March and May, *(PC game)zzang* of May, *PC사랑* of April | ❌ no patch for *Dispel* on any case, cover or disc that can be read | [MARKETS-2612C] |
| A *Dispel* trial version or patch 1.40 in the printed disc guides of *PC파워진* (every issue from August 1999 to February 2002) and *Net Power*; patches of the game in all our stored file lists (2026-12-26) | ❌ neither | [PATCH-DISCS-2612] |
| Images of the discs with patches 1.22 and 1.23, *Net Power* and *PC파워진* of July 2000 (2026-12-27): Internet Archive, Redump, DiscMaster, our 45 million stored file names, a torrent index, a Korean storage site, the Wayback Machine, the National Assembly Library, some thirty web searches | ❌ none. The discs themselves are for sale, and the National Library of Korea has both and takes the data off such discs [NLK-GAMES-2612] | [DISC-IMAGES-2612] |
| *Dispel* in the new index KGDB, 109 Korean magazines, some 28 questions (2026-12-27) | ❌ no further disc with a patch, no trial version, no giveaway of the full game; a hint, no proof. ⭐ But previews of early 1999 that we did not know | [KGDB-2612] |
| A disc of *PC파워진* with the full game *Dispel*: the words 디스펠 정품 부록 in the index KGDB, April 2001, p. 352 (2026-12-27) | ❌ a false alarm, the page is read: an offer of twelve back issues; *Dispel* stands there among the guides of June and July 2000, the full games are others | [KGDB-2612] |
| The demo, a beta, the game, or a press disc of E2Soft or Abalon in the catalogues of national libraries: Korea with its union catalogue, France (19,841 discs of 1999 to 2003 by title), Germany, Italy, Spain, Austria, Switzerland, the Nordic countries, Latvia, the Library of Congress (2026-12-27) | ❌ none. Two other discs of E2Soft stand in Korean public libraries; press discs of other Korean firms in Paris. A dozen catalogues are closed to programs | [LIBCAT-2612] |
| The same names in museums, games archives and among the press kits of the Internet Archive (2026-12-27) | ❌ none. E2Soft's first game twice in Berlin; the Korean press disc of ECTS 2002 is read | [MUSEUMS-2612] |
| **Discs that our own programs had left out** (2026-12-26/27): 41,312 items of all our lists compared file by file with the archive | ❌ 1,008 images, 1,232,575 names read because of it, no *Dispel* | [AUDIT-2612] |
| **The general shelf `cdromimages`** of the Internet Archive (2026-12-27): 38,832 items, 34,661 of them never read by us, sifted by size, date and title | ❌ 1,047 discs, 1,709,749 names, no *Dispel* | [SHELF-2612] |
| **Everything of a disc's size uploaded as software** (2026-12-27): 2005 to 2026, 453,972 items listed by month of upload, 362,908 of them unread, sifted by title | ❌ mostly things of today; the discs of the right years are read, no *Dispel* | [SHELF-2612] |
| **Lists of pirate releases, 1998 to 2002** (2026-12-27): 136 sets on the Internet Archive, sorted by year and letter | ❌ of E2Soft's games only *Lamentation Sword* (1999) | [SHELF-2612] |
| **The magazines' own databases of their discs** (2026-12-26): 42 files on discs of 14 countries | ❌ no *Dispel*; they close *PC Gamer* in Sweden, *NAG* in South Africa and *PC Games* of September 1999 | [DISCDB-2612] |
| **Databases of CD titles** (2026-12-26): freedb to January 2014 and CDDB to 2007, whole | ❌ neither the game nor its music disc | [CDDB-2612] |
| **Collections of web text** (2026-12-26/27): seven through *infini-gram*, FineWeb-2 in 39 languages | ❌ "Dispel demo" nowhere; one page on the game, without a demo | [WEBTEXT-2612] |
| **58 more websites of magazines** (2026-12-26/27): by address, and by their lists of demos and firms where they are saved | ❌ no *Dispel*; the French *Joystick* did not know Abalon | [MAGWEB-2612] |
| **A private archive of game patches** (2026-12-27): 27 items on the Internet Archive, 14,858 files for about 4,200 games, all tables of contents read | ❌ no *Dispel*; of E2Soft's circle a German patch of *Lamentation Sword* and one of *Droiyan* | [PATCH-ARCHIVE-2612] |
| **Old lists of torrents** (2026-12-27): The Pirate Bay of 2012 and of 2019 (with descriptions), BitSnoop of 2015; 23.6 million entries on the Internet Archive | ❌ no demo and no beta by name; two torrents called *Dispel* of unknown contents, and an English *Droiyan* under the name of Aozora | [P2P-2608] |
| **Release notes of the pirate scene, 2000 to 2004** (2026-12-27): two collections on the Internet Archive, 138,625 and 24,352 notes, read as text | ❌ no *Dispel*; of E2Soft's circle *Lamentation Sword* and the first *Droiyan* | [NFO-2612] |
| **Scans of magazines whose discs are lost** (2026-12-27): 794 issues of 34 magazines, 287 million characters: Australia, the United States, Germany, France, Spain, Italy, Romania, Turkey, Bulgaria, Indonesia and others | ❌ no *Dispel*; most of them print only part of what is on the disc | [SCANS-2612] |
| **A magazine made of demos, *101 PC Games*** (2026-12-27): volumes 1, 2 and 9 file by file, two issues of the Russian edition, one of the Spanish, the menu of the first Italian one, the adverts for volumes 3 and 7 | ❌ no *Dispel*; volumes 3 to 8 are not read | [PC101-2612] |
| **Redump's records of single discs** (2026-12-27): 182 records with lists of demos, first the months that we cannot read elsewhere: the American *Computer Games*, the Swedish *PC Gamer*, the Australian *PC PowerPlay*, British magazines | ❌ no *Dispel*; *Computer Games* has no unknown disc left from June 2001 to December 2005 | [REDUMP-DISCS-2612] |
| **Printed faces of German discs** (2026-12-27): 55 discs of September 1999 to February 2005 that no collection has, on the pages of the collector's site KultCDs: *PC Action*, *PC Games*, *PC Joker*, *Computer Bild Spiele*, *Gamblexx* | ❌ no *Dispel*; *PC Action* after April 2003 is not shown there | [DISC-FACES-2612] |
| **Lists of eDonkey and other networks** (2026-12-27): VeryCD of 2011, 1,722,352 links; isoHunt of 2013; the games on RuTracker in 2015; magnet links of 2018, TNTVillage of 2019; the DHT to the end of 2025, 4,617,338 torrents with all their files | ❌ no demo, no beta, no patch; the Russian *Dispel* as we know it, *Flying Superboard*, *Droiyan 2* and *Lamentation Sword* | [P2P-2608] |
| **Things given away at Korean shows, second-hand** (2026-12-28): eleven words for shows on Bunjang | ❌ no disc, no guide | [SHOWS-KR-2612] |
| **The Tokyo shows of 1999 and 2000** in PC Watch and ASCII, and four films on YouTube (2026-12-28) | ❌ the Korean stands are in five photographs, *Dispel* on none; the films pass them by | [SHOWS-JP-2612] |
| **The web site of DIFECA 2000** and Gamemeca's pages on it (2026-12-28) for a disc, a demo or photographs of the stand | ❌ the stand is on the list, but no picture of the hall is saved and no hand-out of E2Soft is named | [DIFECA-SITE-2612] |
| **GameSpot UK, official news site of ECTS** 1999 and 2000 (2026-12-28), about 130 pages and the few saved photographs of the halls | ❌ nothing of ours, no Korean stand on a picture | [ECTS-WEB-2612] |
| **Six more Korean game shows** of November 1999 to June 2001, and five of December 1998 to May 2000 (2026-12-28): newspapers, news sites, lists of exhibitors, the shows' own sites | ❌ no stand of E2Soft or Abalon, no *Dispel* | [SHOWS-KR-2612] |
| **Pictures of the Korean press** in NewsBank (2026-12-28): 683 of 1999 to 2001 for the word game, and all our names | ❌ no *Dispel*, no Abalon, no stand in Tokyo, London or Los Angeles; one picture of the hall of DIFECA 2000 is worth a second look | [NEWSBANK-2612] |
| **The monthly *Disse*** (디쎄, July 1999 to July 2000, two discs an issue) and its web site (2026-12-28) | ❌ eleven printed lists of the discs without *Dispel*; the first and the last issue print none | [DISSE-2612] |
| **Films from the halls, stopped every few seconds**: Tokyo in spring 1999, ECTS 1999, E3 2000, COMDEX Korea '99 (2026-12-28) | ❌ no Korean stand with PC games but the counter at E3 2000, no *Dispel* | [SHOWS-JP-2612] [YT-SHOWS-2612] [DISSE-2612] |
| **Japanese markets for the guide of Tokyo, March 1999**: 日本の古本屋, Mercari, Yahoo! Auctions through ZenMarket (2026-12-28) | ❌ guides of other years, and a PC-Corner Guide without the Korean booth | [TGS99S-2612] |
| **일간스포츠 on the web** (2026-12-28): 46 saved pages on games, November 1999 to April 2000 | ❌ nothing of ours | [DAILIES-2611] |
| **The index KGDB, hit by hit** for 디스펠, November 1998 to June 2001 (2026-12-28) | ❌ no trial, no demo and no patch disc that we did not know. ⭑ But a second beta test [BETA-2000], *Dispel* by name in London [SHOWS-9901] and the first advertisements [POWERZINE-ADS-2612] | [KGDB-2612] |
| **A web site of the developers' association KGCA**, and pictures of its joint stands on the sites of its members (2026-12-28) | ❌ only its games school had a site; KRG's page of show pictures is saved without the pictures | [KGCA-2612] |
| **PiPer, the database of unlicensed Russian discs** (2026-12-27): four cards for *Dispel*; the names of 6,754 games and 2,943 collections, thirty collections of role-playing games, one of demos | ❌ no demo and no second translation; the "unknown" disc is a copy of the first pressing, equal to our image | [PIPER-2612] |
| **English newsgroups under `alt.`** (2026-12-27): 61 groups, 2,715,176 messages: games, cheats, role-playing, shareware, CD-ROMs, copied programs | ❌ one player asks for cheats on 14 May 2001; no demo, no beta | [USENET-PC] |
| **A census of the open FTP servers of May 2018** (2026-12-27): 244,441 servers, 79 million files, read as text on the Internet Archive; nine more copies of game firms' servers | ❌ no name of ours, no program that fits by size | [FTP-IA-2611] |
| **The catalogue TOSEC** (2026-12-27): 4,743 lists, 1,333,267 entries | ❌ nothing of E2Soft's or Abalon's | [TOSEC-2612] |
| **Magazines' own lists of their discs, once more** (2026-12-27): saved web pages: the Slovenian *Joker*, 26 months of February 2002 to December 2005; all demos of the French *Joystick* by kind of game, December 2000 and March 2002; pages of the German *PC PowerPlay*, the Spanish *PCManía*, the Italian *TGM Online*, the Danish *PC Player*, the Indian *Skoar!*, the Belgian *PC Gameplay*, the French *Gen4*, the Croatian *PC Play*, the Czech *Score* and the Romanian *CHIP* | ❌ no *Dispel* | [MAGWEB-2612] |
| **Countries and languages not asked before** (2026-12-27): a search engine asked in Thai, Vietnamese and Persian and with Baltic and Caucasian words; magazine discs of Thailand, Malaysia, the Philippines and India on the Internet Archive | ❌ only general pages; of these countries only Indian discs are there, and they are read | [DISCMASTER-2612] |
| **Small search machines, and Korean words over everything on the Internet Archive** (2026-12-27): Wiby and searchmysite asked for the game, its makers and its siblings; ten words such as 체험판, 번들, 부록, 패치 and 시연판 in the titles of items of every kind, 379 items | ❌ nothing of ours | – |
| **Archives of unreleased games** (2026-12-26): Hidden Palace, the ASSEMbler forum (891,479 posts), pictures of GeoCities pages | ❌ nothing | [PROTO-ARCHIVES-2612] |
| Korean university / ISP / portal file archives (ftp.kaist, ftp/mirror.postech, hanyang, kreonet, kornet, bora, dacom, nuri, empas, hanmir, netian, dreamwiz, sayclub, hitel, chollian, daum, freechal, korea.com, hanafos, nownuri PDS) | ❌ **every era host is dead today** (NXDOMAIN/timeout); only `ftp.kaist.ac.kr` still answers and now mirrors only Linux/MacPorts. Wayback shows no Dispel-family path on any of them *(a few CDX queries hit rate limits — worth one re-run)* **Re-run 2026-12-25, page by page:** Hitel's library is open in the Wayback Machine; no *Dispel* on the pages kept | [LOG] [KR-PROVIDERS-2612] |
| Gamemeca live archive searched for an **autumn-2001 news item about the English demo** (`디스펠 데모`, `영문 데모`, `이투소프트 데모`…) | ❌ the site's index returns only the 5 known era articles; **no demo-release announcement exists there**. E2Soft's own notice/news listing pages have no captures in that window either | [GMECA-5646] [LOG] |
| **Exact-string web search re-run 2026-08-29 in a real browser** (Google, which blocks our fetchers): `"Dispel_Eng_Demo"`, `"demo00013"`, `"Dispel_Eng"`, `"디스펠" "영문 데모"` | ❌ **still zero** — every hit is a homonym (3D-print STL sets, CRM demo records, Tribes match recordings, a Chinese catalogue template). The demo has no web footprint under any of its names, now confirmed with the search engine that actually has the Korean index | [LOG] |
| **Naver — reachable after all, but noisy** (2026-08-29) | ⚠ `search.naver.com` serves only a JS shell and is policy-blocked to our browsers, **but `m.search.naver.com` is server-side rendered and answers scripted requests**. Ran 디스펠 blog/cafe queries: every result is the spell name from other games (Final Fantasy VI, MapleStory, Granado Espada) or the 2025 Japanese novel *디스펠*. ⇒ the Naver blind spot is **method-solved but low-signal**; only tight queries (아발론/이투소프트/콜로세움) are worth running | [LOG] **2026-11-14: scriptable again** (tabs via `ssc=tab.m_*.all`, periods via `nso=`): 45 tight queries × 5 tabs, all time and 2000–05 — no English demo, no Colosseum or beta holder [NAVER-M-2611] |
| Bunjang (번개장터) live search for 디스펠, 2026-08-27 | ❌ 128 results, **all fuzzy matches** (clothing, bicycles, cosmetics) — no game listing of any kind | [LOG] |
| KOBAY auction search | ✅ **method solved 2026-10-07** — a session POST to `/kobay/item/itemList.do` answers (control `게임` = 350); results in [MARKETS-2610]. *Earlier note:* ⚠ method failure, not a negative: the search box submits only inside a real session; the site returned its index page to every scripted and browser-driven query. Stays a human task | [LOG] 2026-10-23: the POST must carry the whole search form (`cmd=search`, `itemType=LB`, `field=SG`, `nowPage`) — with `qry` alone it returns all 45,811 lots [MARKETS-2623]. |
| archive.today (archive.ph) wildcard lookups | ⚠ CAPTCHA to both browser surfaces; we do not solve CAPTCHAs. Human task | [LOG] |
| Reddit (r/DispelRPG, r/lostmedia) | ⚠ HTTP 403 to scripted fetchers and policy-blocked in the in-app browser; **since 2026-10 also refused by the Chrome extension** — human-only now; **2026-11-14: readable after all through the Arctic Shift archive** — r/DispelRPG in full (31 posts), no demo; five larger subreddits searched for *dispel*: the game appears only in r/tipofmyjoystick “what was this game?” answers, the answers never mention a demo, **but in one 2021 thread solved as Dispel the asker had played its demo from a gaming-magazine CD** (language Russian or English, magazine and country unnamed — [leads](leads.md)); a second pass left only seven post-search stretches (≈0.3 % of the span) unread **2026-12-22:** not re-read — the Arctic Shift archive answered HTTP 500. | [RDR-WIKI] [DELTA-2610] [REDDIT-AS-2611] |
| Other web archives — arquivo.pt, Library of Congress, Stanford, perma.cc, UK Web Archive, archive.today, Bibliotheca Alexandrina, the Memento aggregators — and Common Crawl’s 2008–09 index (2026-11-14) | ❌ arquivo.pt: no E2Soft / Abalon capture, Gamemeca only 2008–11 images and 2019–25 pages; the rest refuse scripts (403), return nothing or time out; Common Crawl 504 at first, then answered the same day: `e2soft.com` only as a 2012 parking page. **arquivo.pt asked by full text 2026-12-24: nothing** | [WEBARCH-ALT-2611] [ARQUIVO-PT-2612] |
| KGMA image search, endpoint check 2026-08-29 | ❌ `/api/search/image-search` and `/api/search/image-text-search` now return **404** (previously CF-403 / 500 / UI error) — the feature is gone, not merely broken | [KGMA] |
| **IA "packed" coverdisc residue, partially resolved 2026-08-27** | ⚠ upgrade, not a closure: Internet Archive's *View Archive* endpoint lists an archive's inner files without downloading it. **6 of the 15 packed/no-image items expose full file trees (up to 2,715 entries) — 0 signature hits**; the rest wrap a single disc image whose name tells us nothing, so they still need a real download (~10 GB) to probe | [LOG] |
| Magazine table-of-contents XML corpus as a way to settle the covermount question | ❌ it indexes **articles only** — of 8,615 PC챔프 entries just 21 mention CD/부록/수록, all booklet sections. Cannot confirm or deny a Dispel cover disc | [BIHON-XML] |
| **Korean magazine discs on IA, probed 2026-08-29** — 넷파워 2000-02 / 2000-09 (both discs) / 2000-11 / 2001-02 / 2001-12 and **`PCPOWERZINE` (PC파워진 2001-05)** | ❌ directory trees read over HTTP ranges with Latin **and** Korean signature patterns: all carry online-game clients, utilities and amateur games — **no Dispel content on any of them**. Notably 넷파워 2000-09 came up empty — **resolved 2026-09-14: the "1.31 on the 넷파워/게임파워 2000-09 disc" lines were cross-magazine ads for PC파워진 2000-08, whose disc 2 is the real carrier** [KGMA] [SWEEP-2608] ⇒ print listings of disc contents are claims to verify, not evidence. 넷파워 2001-08 / 2001-11 images would not parse remotely (retry) | [KGMA] [LOG] |
| **Live Gamemeca legacy 자료실 storage** (2026-08-19): probed `www/`, apex, `down.`, `pds.gamemeca.com` for the era objects (`gd502200000718_Patch122.zip` …) under `download/patch/patch/`, `download/demo/` and for the old `dn_*_content.html?id=` handlers | ❌ **every path returns the modern site's HTML (catch-all 200)** — the legacy file store and handlers are gone, even though era *articles* still resolve via `view.php?gid=`. Their **backups remain a human ask**, not a scrape | [GMECA-LIB] [LOG] |
| The demo's **detail page** `demo_read.html?…id=demo00013…` (reached via a `move.html` 302) | ❌ **never captured with parameters** (9 captures, none carrying `id=`) ⇒ the untruncated filename cannot be recovered from Wayback; it stays an inference | [E2-OPENDIR] |
| **Western demo portals & news** (3DGamers, GamersHell, Avault, DemoNews, Blue's News full 1996→2026 archive, GameFAQs, "Game Patches D" archive) | ❌ zero game-Dispel anywhere (Blue's: 30 hits, all the verb; calibration: Droiyan also 0 there) → **demo never had Western distribution**. **2026-12-24:** of these only Blue's News had been read by content; Avault, Gamer's Hell and 3D Gamers are read by their lists since [RPGSITES-2612] | [LOG] [IA-SIBLINGS] 2026-08-05 |
| ed2k-era link sites (jigle, ShareReactor, FileDonkey, FileMirrors) in Wayback | ❌ no dispel URLs (FileDonkey search path = 302-only) | [LOG] 2026-08-05 |
| FilePlanet / MegaGames CDX regex scans | ⚠ domains too big — HTTPError (method limit); IA's FilePlanet mirror collection = 0 dispel items. **FilePlanet's list of role-playing demos read 2026-12-24: complete but for two weeks, no Dispel** | [LOG] 2026-08-05 [RPGSITES-2612] |
| **Guessed fan-host battery** (17 era free-hosting names: dispel.pe.kr, dispel.wo.to, dispel.com.ne.kr, abalon.co.kr…) | ❌ two hosts existed but both false positives: `dispel.wo.to` → "New Genesis World", a **4LEAF card-game guild site whose webmaster's *nickname* was 디스펠** (all 13 page-captures fetched & read; he quit Dec 2001); `dispel.com.ne.kr` → Netian shell frameset, content frames never captured (unknowable). Other 15 names: 0 captures. *Method validated — hits just weren't our game* | [LOG] 2026-08-05 |
| **DiscMaster**, a file index of 43,935 Internet Archive items — by file name in all known spellings, by Dispel's data names, by size (340–372 MB) and by content (2026-12-22) | ❌ no Dispel demo, beta or game file; 34 of 35 control names found, so the zero counts for the discs it holds | [DISCMASTER-2612] |
| *Игромания*'s cover discs, 2000–2004 (2026-12-22) | ❌ three screenshots and a review draft on the disc of 09/2001, no demo, no patch; not the witness's magazine (two months, 2001-03 and 2004-10, are missing on IA) | [IGROMANIA-0109] [DISCMASTER-2612] |
| Korean register of computer programs, for an English version, a demo, a beta or Colosseum (2026-12-22) | ❌ no such entry; only the base game, with a deposited copy that may survive — [leads](leads.md) | [KR-PROGREG-2612] |
| German and US rating boards (USK, ESRB) for Dispel (2026-12-22); PEGI, Australia, New Zealand (2026-12-25) | ❌ no entry | [DELTA-2612] [RATINGS-2612] |
| **News archives of 1999–2003 read day by day** (2026-12-25): GameChosun, KBench, GameDonga, iNews24 in Korea; 4Gamer, GAME Watch and Mado no Mori in Japan; RPGamer; front pages of 52 Western sites | ❌ no demo, no beta, no English *Dispel*; E2Soft appears only in Korea, with other games | [KR-LIVE-2612] [WORLD-NEWS-2612] |
| **Tables of contents of Korean magazines** (National Library of Korea: 399 issues of 21 magazines, August 1999 → April 2002; 2026-12-25) | ❌ no demo of *Dispel* on any disc whose contents are printed there; after April 2001 no piece on the game at all. ⭑ Two unread pieces found | [NLK-SHELF-2612] |
| **Full games given with Korean PC magazines, 1996–2004** (a reader's list; also GameNote's 172 demos and Lycos Korea's download centre; 2026-12-25) | ❌ *Dispel* never; other games of E2Soft yes, and its trial of 태조왕건 of 304,571 KB on Lycos | [KR-EXTRAS-2612] |
| **Monthly lists of new demos in Japan** (GAME Watch December 2000 → February 2003, Mado no Mori 1998 → October 2001; 2026-12-25) | ❌ no *Dispel*, though demos of Korean games are noted | [WORLD-NEWS-2612] |
| **State money for foreign-language versions of Korean games**, 2001 (2026-12-25) | ❌ E2Soft is not among the eleven firms of the first two rounds, which are the ones before E2Soft listed the demo | [EXPORT-AID-2001] |
| **The demo by its size**: programs, archives and data files of 300–420 MB, June 2001 → December 2002, in 25,172,997 stored file names (2026-12-25) | ❌ 226 files, all of them other games and programs | [SIZES-2612] |
| **Magazines of August 2001 → December 2002** with text on the Internet Archive, 615 issues in all languages but Polish (2026-12-25) | ❌ no *Dispel*, no demo of it | [SIZES-2612] |
| Korean shareware libraries 보물섬 (bomul.com), simfile.com, downloads.co.kr, pds.co.kr (2026-12-22/23) | ❌ no Dispel file in what is archived of them; 보물섬 carried other demos of E2Soft's circle | [FTP-LIB-2612] |
| **Shareware Korea / Inuri** (`shareware.co.kr`, `gamecenter.inuri.com`, `softclub.inuri.com`): demo library and monthly member CD (2026-12-24) | ❌ no Dispel: 145 role-playing titles, complete for June 2001 → January 2002; seventeen CDs, May 2001 → October 2002, known by their games | [INURI-2612] |
| **MyFolder, GameSpot Korea, Korilla** — Korean download portals, their lists read rather than their addresses searched (2026-12-24) | ❌ no Dispel: MyFolder's entries of 2001-09-21 → 2001-11-11 one by one and its 146 role-playing titles of 1998 → 2002-01; GameSpot Korea's 979 files of 2000-07-17 → 2002-01-31; Korilla's demo shelf to 2002-02 | [KRLIBS-2612] |
| **File libraries of the Korean providers and portals**: Hitel, Daum, Lycos, ZDNet, Shinbiro, Unitel, Nownuri, Thrunet, Netsgo, Channel i … (2026-12-25) | ❌ no Dispel: Hitel's shelves, 1,367 files on 115 pages, June 2001 → May 2003, with weeks missing; Daum, Lycos and ZDNet = Inuri's catalogue; Shinbiro = MyFolder's; Unitel, Thrunet, Netsgo and Nownuri behind a login | [KR-PROVIDERS-2612] |
| **Korean sites that only the newspapers name**: JoyWorld, Crazyfile, Enzone, iZONE, Game House, GameCraft, GameAtoZ, *Aha! gamer*, game119 and the games pages of 국민일보 (2026-12-28) | ❌ no demo of *Dispel*, no patch, no beta on any shelf that is saved. JoyWorld's list of adventure and role-playing games is complete from April 1999 to October 2000; of Crazyfile, 250,000 files, nothing is saved | [JOYWORLD-2612] [AHAGAMER-2612] |
| **Small Korean file sites, and the own sites of eleven firms at the shows of 1999**, asked for addresses with our names (2026-12-28) | ❌ none; an address without the name proves little | [JOYWORLD-2612] |
| **Tokyo Game Show, autumn 1999**, by the organiser's list of titles (2026-12-28) | ❌ all eleven Korean titles are known, ten from the organiser and the last one from a newspaper; *Dispel* is not among them | [TGS99S-2612] [JOYWORLD-2612] |
| **Seventy-two web sites with demos of PC games**, asked in the Wayback Machine for addresses with our names (2026-12-28) | ❌ none in the 18 that answered; the rest are too large for the question or gave no answer | [DEMOSITES-2612] |
| **Copies of the Korean PC networks on the Internet Archive**: 하이텔, 나우누리, 천리안, 유니텔, PC통신 (2026-12-28) | ❌ nobody has put a file library there. There are nine discs of the networks and their clubs, about 1998 to 2000, and two with dial-up programs; all of them were in our sweeps, no *Dispel* | [SHOWDEMOS-2612] |
| Russian download pages bestgamer.ru and HisGames (2026-12-22) | ❌ the "Dispel demo" link of bestgamer.ru is an empty search; both offer the known Russian disc | [RU-WEB-2612] |
| The National Library of Korea's disc catalogue, for the game itself: 디스펠, Dispel, 이투소프트, 드로이얀, 거울전쟁, 콜로세움 (2026-12-23) | ❌ no game disc of ours; the magazines' cover discs are another matter — [leads](leads.md) | [NLK-DISCS-2612] |
| **Sina's demo library** (games.sina.com.cn), 2000-08 → 2003-03, all 570 titles, 107 single pages of 2001-09 → 2002-06 by company and size (2026-12-23) | ❌ no Dispel, no demo of E2Soft's circle, nothing of the demo's size | [SINA-DEMOS-2612] |
| Sohu's demo library, June–August 2001 (2026-12-23) | ❌ no Dispel; it ends before E2Soft listed the English demo. Its preview of the game is another matter: pictures of a beta-era build | [SOHU-2612] |
| Thirteen more Chinese and Taiwanese game portals, asked in the Wayback for addresses naming the game or the companies (2026-12-23) | ❌ none; 18 others gave no answer (time limit, HTTP 503), which is no negative | [SOHU-2612] |
| **GameBase, Taiwan** — the trial library by date of upload, 2000-09-13 → 2002-04-29 (2026-12-24) | ❌ 636 files, no Dispel; *Black Moon Chronicles*, 349.7 MB, is a namesake by size only | [GAMEBASE-2612] |
| **A trial or a patch of 神鬼戰將 on the three Taiwanese games sites that have a page on the game** — GameBase (no. 3632), 遊戲狂 (Gamemad), 遊戲頻道 (2026-12-24) | ❌ none: GameBase counts no file for the game in any of six states, 2001–2003; the lists of trials of the other two, and Gamemad's list of patches, go on without it; the players' board (2001–2004) knows of neither | [GAMEBASE-2612] [GAMEMAD-2612] |
| **The subtitle "Lord of Darkness" and the captions of the English press pictures** as search words (2026-12-24) | ❌ on the web nothing of ours; in our stored lists only other games (*Nobunaga's Ambition*, a Commodore 64 game) | [GAMEMAD-2612] |
| **Western role-playing sites, demo portals and release lists**, by their own lists, 2000–2002: FilePlanet, The Adrenaline Vault, Gone Gold, Games Domain, 3D Gamers, Download.com, Gamer's Hell, Worthplaying, RPGDot, RPGPlanet, RPG Vault, RPGFan (2026-12-24) | ❌ no Dispel, Abalon or E2Soft; GameBanshee is closed to our programs | [RPGSITES-2612] |
| **Download sites of the second rank**, saved pages asked by the beginning of the address (2026-12-25): Strategy Informer, Happy Puppy, GameSurge, Computer and Video Games, Voodoo Extreme, HomeLAN, DemoNews, GameGuru, zone.ee | ❌ no page called *dispel*. The method says nothing on sites that number their pages (GameZone, Hot Games, FileShack, Worth Downloading, Jumbo) | [LOG] 2026-12-25 |
| **Old demo portals by their own lists**, autumn 1999 to 2003 (2026-12-26): Games Domain, Happy Puppy, Hot Games, Daily Demo, GA-Source, Free Game Demos, GameGuru | ❌ no Dispel under D on any of them. Numbered lists that say nothing: AusGamers, Jolt, FileShack, Gamehelper, ListSoft | [DEMO-PORTALS-2612] |
| **National games portals** of 20 countries, 2001–2005, by their own demo lists: Gamesweb, GameStar, GBase, jeuxvideo.com, Multiplayer.it (sorted by size), Meristation, UOL Jogos, Gamer's Net, BonusWeb, Sector, PC Dome, Igromania, Navigator igrovogo mira, AG.ru, DTF.ru and others (2026-12-24; Poland is the owner's and closed) | ❌ no Dispel; the lists run from *Disciples II* straight to *Divided Ground* | [NATPORTALS-2612] |
| **Newsgroups outside the English-speaking world**, 1995 → about 2010: 649 groups, 9.2 million messages of Europe, Russia, East Asia, Britain, Australia and Chile (2026-12-24/25) | ❌ no demo, no beta, no Colosseum; Korean small ads 1999–2001, a Russian player's question of 2001-09-13 and a Taiwanese pirate list are all there is | [USENET-NAT-2612] |
| **A trial of 封魔誌 from the first Taiwanese publisher** (Smec, 2000), on its site, in its shop or on the discs of *軟體世界* (2026-12-24) | ❌ none; the game was only announced | [SMEC-TW-2612] |
| **The foreign publishers of E2Soft's first game**, Lomax Software (Germany) and JC Research (United States), by their own saved websites, 1999–2003 (2026-12-26) | ❌ no *Dispel*, no Abalon, no E2Soft; the demos they offered are of 퇴마전설 (*Lamentation Sword*, *Akuma*) and *Cybermercs* | [TOEMA-2612] |
| The restorer behind the recreated Abalon site (2026-12-23) | ❌ closed, the owner's call: known to the owner, holds nothing of what we are missing | [GH-BUTCH] |

<!-- Citations — registry: sources.md -->
[AB-BOARD]: sources.md#ab-board
[E2-BOARDS]: sources.md#e2-boards
[LNK-MW]: sources.md#lnk-mw
[AD-VIDEO]: sources.md#ad-video
[E2-ENG]: sources.md#e2-eng
[HELLES]: sources.md#helles
[HELLES-DL]: sources.md#helles-dl
[HELLES-ROSTER]: sources.md#helles-roster
[GMECA-LIB]: sources.md#gmeca-lib
[GMECA-ECTS]: sources.md#gmeca-ects
[E2-DL-LISTS]: sources.md#e2-dl-lists
[IA-SIBLINGS]: sources.md#ia-siblings
[WB-KEYWORD]: sources.md#wb-keyword
[BIHON-XML]: sources.md#bihon-xml
[RDR-WIKI]: sources.md#rdr-wiki
[KGMA]: sources.md#kgma
[E2-OPENDIR]: sources.md#e2-opendir
[GMECA-5646]: sources.md#gmeca-5646
[WEBRATE]: sources.md#webrate
[E2-GATE]: sources.md#e2-gate
[E2-DEMO404]: sources.md#e2-demo404
[E2-ENG-KR]: sources.md#e2-eng-kr
[E2-HIS]: sources.md#e2-his
[OG-RU]: sources.md#og-ru
[CDA-ARCH]: sources.md#cda-arch
[IA-COVERDISCS]: sources.md#ia-coverdiscs
[PCMASTER-GR]: sources.md#pcmaster-gr
[PCGURU-HU]: sources.md#pcguru-hu
[CANG-247]: sources.md#cang-247
[ACCLAIM-CORP]: sources.md#acclaim-corp
[INEWS-ACCLAIM]: sources.md#inews-acclaim
[ECTS-IA]: sources.md#ects-ia
[GMECA-5150]: sources.md#gmeca-5150
[IDG-CYBERJOY]: sources.md#idg-cyberjoy
[PATCH140]: sources.md#patch140
[E2-PATCHES]: sources.md#e2-patches
[ABSOC]: sources.md#absoc
[DOBLAJE-ES]: sources.md#doblaje-es
[RDR-COLO]: sources.md#rdr-colo
[TCRF]: sources.md#tcrf
[LOG]: search-log.md
[SWEEP-2608]: sources.md#sweep-2608
[RUSSOBIT-NEWS]: sources.md#russobit-news
[EU-COVERDISC-NEG]: sources.md#eu-coverdisc-neg
[IA-SWEEP-2608]: sources.md#ia-sweep-2608
[P2P-2608]: sources.md#p2p-2608
[GMECA-ADMIN]: sources.md#gmeca-admin
[DISPELRPG-TISTORY]: sources.md#dispelrpg-tistory
[YT-MINE]: sources.md#yt-mine
[BAHA]: sources.md#baha
[PTT-MEGA]: sources.md#ptt-mega
[DELTA-2610]: sources.md#delta-2610
[GRAC-RATING]: sources.md#grac-rating
[MARKETS-2610]: sources.md#markets-2610
[SEC-ACCLAIM]: sources.md#sec-acclaim
[E2-NONPAGE]: sources.md#e2-nonpage
[IA-CANG-ISO]: sources.md#ia-cang-iso
[TM-2610]: sources.md#tm-2610
[DISCS]: sources.md#discs
[ETNEWS-2001]: sources.md#etnews-2001
[ZETA-WEB]: sources.md#zeta-web
[STOREDB-EN]: sources.md#storedb-en
[IA-ES]: sources.md#ia-es
[ACCLAIM-REGIONAL]: sources.md#acclaim-regional
[IA-FTS-2610]: sources.md#ia-fts-2610
[USENET-PC]: sources.md#usenet-pc
[WEB-2610]: sources.md#web-2610
[TTIME-WEB]: sources.md#ttime-web
[ACCLAIM-DISCS]: sources.md#acclaim-discs
[KOCCA-WP]: sources.md#kocca-wp
[SCENE-DB]: sources.md#scene-db
[ECTS-2001]: sources.md#ects-2001
[ESOFNET-WEB]: sources.md#esofnet-web
[DREAM-WEB]: sources.md#dream-web
[CJK-OCR]: sources.md#cjk-ocr
[DAUM-CHROME]: sources.md#daum-chrome
[DEMOLAND]: sources.md#demoland
[GAMEBEST]: sources.md#gamebest
[MARKETS-2623]: sources.md#markets-2623
[IA-FULLLIST]: sources.md#ia-fulllist
[FTP-HP-2623]: sources.md#ftp-hp-2623
[FTP-KR-2611]: sources.md#ftp-kr-2611
[VGHF-E3]: sources.md#vghf-e3
[MARKETS-2611]: sources.md#markets-2611
[PRESS-IA-2611]: sources.md#press-ia-2611
[FTP-IA-2611]: sources.md#ftp-ia-2611
[KGPC-2611]: sources.md#kgpc-2611
[ZH-IA-2611]: sources.md#zh-ia-2611
[REDDIT-AS-2611]: sources.md#reddit-as-2611
[WEBARCH-ALT-2611]: sources.md#webarch-alt-2611
[NAVER-M-2611]: sources.md#naver-m-2611
[HANAFOS-PDS-2611]: sources.md#hanafos-pds-2611
[GMECA-LIB2-2611]: sources.md#gmeca-lib2-2611
[SHOWS-9901]: sources.md#shows-9901
[SHOWS-IA-2611]: sources.md#shows-ia-2611
[RU-DISCS-2611]: sources.md#ru-discs-2611
[KOTRA-2611]: sources.md#kotra-2611
[SHOWS-E3-1999]: sources.md#shows-e3-1999
[ETNEWS-ARCH]: sources.md#etnews-arch
[DAILIES-2611]: sources.md#dailies-2611
[GMECA-NEWS-2611]: sources.md#gmeca-news-2611
[IA-COVER-0008]: sources.md#ia-cover-0008
[PCW-FTP]: sources.md#pcw-ftp
[DIFECA-2001]: sources.md#difeca-2001
[KAMEX-0001]: sources.md#kamex-0001
[HIDDEN-2611]: sources.md#hidden-2611
[GMECA-PRE-2611]: sources.md#gmeca-pre-2611
[GMECA-BBS-2611]: sources.md#gmeca-bbs-2611
[IA-COVER-9804]: sources.md#ia-cover-9804
[IA-WIDE-2611]: sources.md#ia-wide-2611
[IA-CHINESE-2611]: sources.md#ia-chinese-2611
[IA-FLYINGSB]: sources.md#ia-flyingsb
[IA-CDROMS-2611]: sources.md#ia-cdroms-2611
[SHOWS-2012]: sources.md#shows-2012
[IA-KOREAN-2612]: sources.md#ia-korean-2612
[FTP-LIB-2612]: sources.md#ftp-lib-2612
[IA-PACKED-2612]: sources.md#ia-packed-2612
[MOBY]: sources.md#moby
[DISCMASTER-2612]: sources.md#discmaster-2612
[IGROMANIA-0109]: sources.md#igromania-0109
[KR-PROGREG-2612]: sources.md#kr-progreg-2612
[DELTA-2612]: sources.md#delta-2612
[RU-WEB-2612]: sources.md#ru-web-2612
[NLK-DISCS-2612]: sources.md#nlk-discs-2612
[SINA-DEMOS-2612]: sources.md#sina-demos-2612
[SOHU-2612]: sources.md#sohu-2612
[GH-BUTCH]: sources.md#gh-butch
[BIGKINDS-2612]: sources.md#bigkinds-2612
[HU-DISCS-2612]: sources.md#hu-discs-2612
[RO-DISCS-2612]: sources.md#ro-discs-2612
[CEE-LABELS-2612]: sources.md#cee-labels-2612
[HASH-LOOKUP-2612]: sources.md#hash-lookup-2612
[GITISS-2612]: sources.md#gitiss-2612
[IA-FTS-2612]: sources.md#ia-fts-2612
[TRADE-2612]: sources.md#trade-2612
[LEVEL-TR-2612]: sources.md#level-tr-2612
[TR-DISCS-2612]: sources.md#tr-discs-2612
[IA-CAP-2612]: sources.md#ia-cap-2612
[POPSOFT-2612]: sources.md#popsoft-2612
[DNB-2001]: sources.md#dnb-2001
[WAREZ-CD-2612]: sources.md#warez-cd-2612
[IT-DIR-2002]: sources.md#it-dir-2002
[ACCLAIM-QA-2612]: sources.md#acclaim-qa-2612
[IA-NOISO-2612]: sources.md#ia-noiso-2612
[IA-PAGING-2612]: sources.md#ia-paging-2612
[INURI-2612]: sources.md#inuri-2612
[KRLIBS-2612]: sources.md#krlibs-2612
[FR-DISCS-2612]: sources.md#fr-discs-2612
[DATASSETTE-2612]: sources.md#datassette-2612
[REDUMP-PACKS-2612]: sources.md#redump-packs-2612
[MAG0405-2612]: sources.md#mag0405-2612
[MAGTEXT-2612]: sources.md#magtext-2612
[MAGSITES-2612]: sources.md#magsites-2612
[SMEC-TW-2612]: sources.md#smec-tw-2612
[GAMEBASE-2612]: sources.md#gamebase-2612
[RPGSITES-2612]: sources.md#rpgsites-2612
[NATPORTALS-2612]: sources.md#natportals-2612
[USENET-NAT-2612]: sources.md#usenet-nat-2612
[ARQUIVO-PT-2612]: sources.md#arquivo-pt-2612
[DISC-SETS-2612]: sources.md#disc-sets-2612
[GAMEMAD-2612]: sources.md#gamemad-2612
[SHORT-LISTS-2612]: sources.md#short-lists-2612
[IA-MEDIATYPE-2612]: sources.md#ia-mediatype-2612
[LV-PRESS-2612]: sources.md#lv-press-2612
[CN-MAGS-2612]: sources.md#cn-mags-2612
[CFAN-2612]: sources.md#cfan-2612
[ECTS-PRESS-2612]: sources.md#ects-press-2612
[OCR-SCRIPT-2612]: sources.md#ocr-script-2612
[PORTALS-2612]: sources.md#portals-2612
[EDITIONS-2612]: sources.md#editions-2612
[ES-WORKFILES-2612]: sources.md#es-workfiles-2612
[KR-LIVE-2612]: sources.md#kr-live-2612
[GAMETIME-2612]: sources.md#gametime-2612
[RATINGS-2612]: sources.md#ratings-2612
[WORLD-NEWS-2612]: sources.md#world-news-2612
[EXPORT-AID-2001]: sources.md#export-aid-2001
[SIZES-2612]: sources.md#sizes-2612
[HANANET-2612]: sources.md#hananet-2612
[KR-PROVIDERS-2612]: sources.md#kr-providers-2612
[BALTIC-LIBS-2612]: sources.md#baltic-libs-2612
[BALTIC-2612]: sources.md#baltic-2612
[KGA-2000]: sources.md#kga-2000
[GREECE-2612]: sources.md#greece-2612
[SI-DISCS-2612]: sources.md#si-discs-2612
[DEMO-SHOTS-2612]: sources.md#demo-shots-2612
[AB-MULTI-2612]: sources.md#ab-multi-2612
[KR-DIRS-2612]: sources.md#kr-dirs-2612
[GAMEBEE-2612]: sources.md#gamebee-2612
[GPOLIS-2612]: sources.md#gpolis-2612
[GMECA-GAME-2612]: sources.md#gmeca-game-2612
[KR-SITES-2612]: sources.md#kr-sites-2612
[GAMENET-CZ-2612]: sources.md#gamenet-cz-2612
[LIBTEXT-2612]: sources.md#libtext-2612
[OGRU-2612]: sources.md#ogru-2612
[REDUMP-INFO-2612]: sources.md#redump-info-2612
[XTREMPC-2612]: sources.md#xtrempc-2612
[NLK-SHELF-2612]: sources.md#nlk-shelf-2612
[KR-EXTRAS-2612]: sources.md#kr-extras-2612
[IA-UNDATED-2612]: sources.md#ia-undated-2612
[IA-SERIES-2612]: sources.md#ia-series-2612
[IA-YEARSETS-2612]: sources.md#ia-yearsets-2612
[DEMO-PORTALS-2612]: sources.md#demo-portals-2612
[EARLY-DISCS-2612]: sources.md#early-discs-2612
[TOEMA-2612]: sources.md#toema-2612
[NETPOWER-0007-2612]: sources.md#netpower-0007-2612
[POWERZINE-0007-2612]: sources.md#powerzine-0007-2612
[PATCH-DISCS-2612]: sources.md#patch-discs-2612
[POWERZINE-WEB-2612]: sources.md#powerzine-web-2612
[MARKETS-2612C]: sources.md#markets-2612c
[DISC-IMAGES-2612]: sources.md#disc-images-2612
[KGDB-2612]: sources.md#kgdb-2612
[NLK-GAMES-2612]: sources.md#nlk-games-2612
[BUILDS-2612]: sources.md#builds-2612
[LIBCAT-2612]: sources.md#libcat-2612
[MUSEUMS-2612]: sources.md#museums-2612
[AUDIT-2612]: sources.md#audit-2612
[SHELF-2612]: sources.md#shelf-2612
[DISCDB-2612]: sources.md#discdb-2612
[CDDB-2612]: sources.md#cddb-2612
[WEBTEXT-2612]: sources.md#webtext-2612
[MAGWEB-2612]: sources.md#magweb-2612
[PROTO-ARCHIVES-2612]: sources.md#proto-archives-2612
[PATCH-ARCHIVE-2612]: sources.md#patch-archive-2612
[NFO-2612]: sources.md#nfo-2612
[SCANS-2612]: sources.md#scans-2612
[PC101-2612]: sources.md#pc101-2612
[REDUMP-DISCS-2612]: sources.md#redump-discs-2612
[TOSEC-2612]: sources.md#tosec-2612
[DISC-FACES-2612]: sources.md#disc-faces-2612
[PIPER-2612]: sources.md#piper-2612
[SHOWS-KR-2612]: sources.md#shows-kr-2612
[SHOWS-JP-2612]: sources.md#shows-jp-2612
[TW-VER-2612]: sources.md#tw-ver-2612
[ECTS-WEB-2612]: sources.md#ects-web-2612
[DIFECA-SITE-2612]: sources.md#difeca-site-2612
[AHAGAMER-2612]: sources.md#ahagamer-2612
[JOYWORLD-2612]: sources.md#joyworld-2612
[SHOWDEMOS-2612]: sources.md#showdemos-2612
[TGS99S-2612]: sources.md#tgs99s-2612
[DEMOSITES-2612]: sources.md#demosites-2612
[NEWSBANK-2612]: sources.md#newsbank-2612
[KGCA-2612]: sources.md#kgca-2612
[DISSE-2612]: sources.md#disse-2612
[YT-SHOWS-2612]: sources.md#yt-shows-2612
[BETA-2000]: sources.md#beta-2000
[POWERZINE-ADS-2612]: sources.md#powerzine-ads-2612
