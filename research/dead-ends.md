# Dead ends — closed vectors registry

Every vector we have **checked and closed**, so nobody re-burns time on it. A documented dead end is a result. Source IDs resolve in [`sources.md`](sources.md); dates refer to [`search-log.md`](search-log.md) entries. **Re-open a vector only with new evidence.**

## The demo bytes themselves

| Vector | Verdict | Evidence |
|---|---|---|
| Wayback / e2soft.com demo files | ❌ never archived — member-login gate; direct `.exe` only as 404; 0 demo paths in 356 `e2soft.co.kr` URLs | [E2-GATE] [E2-DEMO404] [E2-ENG-KR] |
| archive.org (items, coverdisc collections, full-text) | ❌ only full-game ISOs (PL/ES); 0 demo | [LOG] 2026-07-21 |
| Exact filename `Dispel_Eng_Demo(.exe)` / `demo00013` anywhere | ❌ zero hits on Google/DDG/Brave/Bing/Yandex/Mojeek/Marginalia — not even dead-link mentions | [LOG] 2026-07-27/30 |
| Era Western demo mirrors (FilePlanet, 3D Gamers, download.com, GamersHell, Worthplaying, FileFront, Blue's News) | ❌ no Dispel entry ever (Wayback CDX) | [LOG] 2026-07-21 |
| Live FTP / open directories | ❌ only 2 FTP search engines still exist (mmnt.ru, filesearching.com) — both zero; filepursuit/filechef/odcrawler/searchftps/filemare/filewatcher all dead; r/opendirectories full history: never mentioned | [LOG] 2026-07-30 |
| Korean coverdiscs on archive.org (PCGM + GamePia, **every corpus issue Oct 2001→Feb 2002**; GamePia Sep-2001 closed via printed scans; PCGM has no Sep-2001 item) | ❌ ISO path-table triage: no `DISPEL` folder on any of 16 discs | [`coverdisc-corpus.md`](coverdisc-corpus.md) |
| **The ENTIRE IA coverdisc corpus 2001-09→2002-06 (256 items, worldwide)** | ❌ resumable ISO path-table triage (2026-08-05): **0 batch signatures** — 241 clean, 14 packed (.7z/.zip — not Range-readable), 1 no-image. State: `tools/output/coverdisc_state.json` | [`../tools/ia_coverdisc_triage.py`](../tools/ia_coverdisc_triage.py) [LOG] |
| 넷파워 / Net Power coverdiscs | ❌ online-games-only CDs — Dispel structurally impossible there | [IA-COVERDISCS] |
| KGMA supplements catalog (KR cover-CD DB) | ❌ no Korean cover CD catalogued with any Dispel demo; `디스펠 시연판` OCR hits = false co-occurrences | [KGMA] |
| Korean webhard/P2P (Clubbox, Pruna, ed2k…) | ❌ unsearchable today (closed, 본인인증-gated); no filename traces in indexed posts | [LOG] 2026-07-27 |
| PL warez archives (peb.pl sole thread, chomikuj, GRYOnline files) | ❌ full-game rips only; GRYOnline never hosted a Dispel demo | [LOG] 2026-07-30 |
| RU (old-games.ru both threads read fully; rutracker ×3; gamestracker) | ❌ no demo ever seen; veterans: *"английской версии не существует"* | [OG-RU] [LOG] 2026-07-30 |
| CD-Action full-text 1999–2003 | ❌ zero Dispel/E2Soft coverage (bonus: 5/99 documents the E2Soft→PL-coverdisc pipeline via Lamesword) | [CDA-ARCH] |
| PC Gamer US coverdisc catalog 1996–2011 | ❌ checked title-by-title: no Dispel | [LOG] 2026-07-30 |

## Regions

| Vector | Verdict | Evidence |
|---|---|---|
| **Greece** (contract signed) | ❌ release very likely never shipped — PC Master #125–162 (2000-05→2003-04): zero; retromaniax.gr/insomnia.gr: zero | [PCMASTER-GR] [E2-HIS] |
| **Hungary** | ❌ never contracted; PC Guru 2001–02: zero (one D&D false positive) | [PCGURU-HU] |
| **Germany** | ❌ never contracted; GameStar/PC Games/PC Action coverdisc DBs: zero | [LOG] 2026-07-21 |
| **France / Italy** | ❌ never contracted [E2-HIS]; no release evidence encountered in any sweep | [LOG] 2026-07-31 |
| **Japan** | ❌ no era coverage at all; TGS 1999 reports name no Korean PC title but Lineage; no JP release/体験版 | [LOG] 2026-07-30 |
| **Taiwan demo (試玩版)** | ❌ none surfaced anywhere; TW vector = full 2-CD release only (held + mirrors) | [LOG] 2026-07-30 |
| VeryCD / mainland-CN ed2k indexes | ❌ gutted/no entry; only TW-derived shares circulate | [CANG-247] [LOG] |

## Acclaim (Western side)

| Vector | Verdict | Evidence |
|---|---|---|
| Today's "Acclaim" (2025 relaunch) & all successors | ❌ zero archival continuity: Ch.7 2004; Oak Point bought remnants *"did not acquire books and records"*; IP successors (Throwback/Liquid) hold only **shipped** titles — Dispel never shipped | [ACCLAIM-CORP] |
| Western trade press on the deal | ❌ no press release/news/exhibitor mention of Dispel/Abalon/E2Soft anywhere (Wikipedia Acclaim list incl. cancelled; Unseen64; GameSpot 2000 lineup; Blue's News; ECTS press) — deal documented **only** in Korean sources | [ACCLAIM-CORP] [INEWS-ACCLAIM] |
| acclaim.com Wayback (URL level) | ❌ zero dispel-named URLs 1999–2003 | [LOG] 2026-07-27 |
| ECTS Sept 2000 press kit on archive.org | ❌ it is **Sony's** kit (PS2/PSone discs — file lists inspected, no PC content) | [ECTS-IA] |
| Eurogamer ECTS 2000 diary | ❌ read in full: "Koreans on hand" but no names/titles | [LOG] 2026-07-30 |
| wiki.redump.org (PC Zone coverdisc list) | ⚠ wiki defunct (404 site-wide) — list lost; retry via Wayback someday | [LOG] 2026-07-30 |

## Patches (checked 2026-08-02; extended 2026-08-05)

| Vector | Verdict | Evidence |
|---|---|---|
| KR **Patch 1.40** via Wayback | ❌ sole capture = 404 (`/patch/Patch140.exe`, 2001-04-17); no capture on any other path/domain (full-domain CDX) | [PATCH140] |
| KR **Patches 1.22/1.23 bytes** via Wayback | ❌ hosts identified (Gamemeca 자료실 with sizes/dates/ids; HelleS download dir) but **all direct file URLs = 0 captures**. Metadata fully recovered — bytes only via a Zeus Media backup or a collector | [GMECA-LIB] [HELLES-DL] |
| `Patch107p.exe` (`/patch/`, game unattributed) | ❌ 404-only capture (2001-04-17, same crawl as the 1.40 404) | [GMECA-LIB]-era CDX, see log 2026-08-05 |
| Era download portals (toget.co.kr, myfolder.net) | ❌ zero `dispel`/`디스펠` URLs in either archive | [LOG] 2026-08-05 |
| Gamemeca demo library (data_list 2000 + dn_demo_list 2001–02, 37 pages @200) | ❌ no Dispel demo row in any captured page (coverage partial) | [GMECA-LIB] |
| pre-1.31 `patch.zip` via Wayback | ❌ zero captures (mechanism attested by `patch.bak` only) | [E2-PATCHES] |
| ES / TW patches | ❌ none known (ES: no mention in [ABSOC]/[DOBLAJE-ES]; TW: none in sweep — 光譜 site Wayback still unchecked, open) | [LOG] |

## Markets (physical)

| Vector | Verdict | Evidence |
|---|---|---|
| KR big box on live markets (KOBAY, Bunjang, Joongna) | ❌ zero listings (2026-07-31 snapshot; listings rotate — keep alerts) | [`marketplaces.md`](marketplaces.md) |
| Colosseum CD / beta CD ever sold anywhere | ❌ zero sale/trade traces ever; a single unanswered 2019 buy inquiry was seen during the sweep | [LOG] 2026-07-31; context [GMECA-5150] [RDR-COLO] |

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
| `ns.e2soft.com` way-board + 2005 listings (fully mined) | ❌ map-board = Samguk only; 2005 pages = Gamemeca-branded, no Dispel | [E2-BOARDS] |
| LNK Mirror War community 2014–23 (1,703 pages mined) | ❌ **0 hits** — the sibling community never discussed Dispel/beta CDs (27% fetch errors — caveat) | [LNK-MW] |
| Era handles (P1-family, `bojogaeman`, `kiis-2u`) in Western indexes | ❌ nothing; **exception: one era handle → a 2018 modern-platform trace** — see [WEBRATE] (specifics → private P2). Naver-side checks = user-only | [WEBRATE] |
| HelleS stage-guide **part 1** (`fm392519&number=236`) | ❌ 0 captures under any query-param variant — lost; parts 2–13 recovered ([`../found-media/recovered/helles-stage-guide.md`](../found-media/recovered/helles-stage-guide.md)) | [HELLES-ROSTER] |
| ECTS 2000 booth photos (`e2_4.jpg`, `e2_7.jpg`) & Korea-pavilion video (`korea.asf`) in Wayback | ❌ photos 0 captures; `mms://` streams were never crawlable → recovery only via Zeus Media/Gamemeca backups or BBC-era footage | [GMECA-ECTS] |
| donga.com archive (DIFECA 2000 press) | ⚠ fully bot-gated (WebFetch + in-app browser) — **user-side task**, incl. Naver News Library | [LOG] 2026-08-05 |
| **OASIS — National Library of Korea web archive** (now `nl.go.kr/oasis/`) | ❌ queried directly (form reverse-engineered): **0 hits** for every Dispel/E2Soft/Abalon keyword & domain — the KR national archive never collected our sites | [LOG] 2026-08-05 |
| Usenet `han.rec.games` (Giganews mbox on IA) | ❌ downloaded & grepped: coverage starts **2003** (612 msgs, 0 hits) — the 1999–2001 Korean Usenet window survives nowhere accessible | [LOG] 2026-08-05 |
| TW download portals (softking/toget.com.tw/spe.com.tw/udnpaper) Big5+UTF-8 神鬼戰將/封魔志 | ❌ zero in URL space; gamebase/gamer.com.tw + CN portals (skycn/onlinedown/pchome/duote) too large for CDX regex scans — method limit, not proof of absence | [LOG] 2026-08-05 |

## Misc

| Vector | Verdict | Evidence |
|---|---|---|
| Simfile ID 29427 | ❌ **false trail** (our own determination, 2026-07-21) | — |
| ~~"Lord of Darkness" subtitle~~ — **REOPENED & SOLVED 2026-08-05**: a primary print source exists — PC게임매거진 1999-05 p.152 prints "LORD OF DARKNES[S]" under the logo ([press timeline](press-timeline.md)) [KGMA]. It was an **era pre-release subtitle**, later dropped. "LegionSword" credit remains an aggregator artifact | ✅→❌ | [KGMA] [LOG] |
| Lore terms (Daemonlon/Piachi/Galgadol) on EN web | ❌ ~zero footprint → era English press push never happened | [LOG] 2026-07-27 |
| **Official EN vocabulary sweep** (Daemonlon/Deamonlon/Nahashi + all character names from the EN site) | ❌ **zero hits web-wide** — nobody who had the English build ever described it in an indexed venue; strings now serve as identification/alert keys | [E2-ENG] [LOG] 2026-08-05 |
| EN character-art files (`/e2/english/dispel/character/*.bmp/.gif`) in Wayback | ❌ directory listing only; 0 art captures → Zeus-ask item | [E2-ENG] |
| `dispelrpg.tistory.com` fan blog | ⚠ now 404 — itself lost media; check Wayback | [LOG] 2026-07-31 |
| tcrf.net/Dispel via automated fetch | ⚠ AI prompt-injection honeypot — **browser only** | [TCRF] |
| E2Soft `*_read.html` detail pages (paramless captures ×31) | ❌ all render empty templates; only movie00012's parameterized detail was ever captured | [E2-DL-LISTS] 2026-08-05 |
| Page 2 of e2soft `patch_list`/`movie_list` + page 2 of Gamemeca `dn_movie_list` | ❌ never archived (Dispel-era rows would sit there) | [E2-DL-LISTS] [GMECA-LIB] |
| `ftp.gamemeca.com` (movie-storage FTP) | ❌ zero file captures (403 root) → Zeus-ask item, not a crawl target | [GMECA-LIB] 2026-08-05 |
| Gamemeca 2003-era `download/movie/download.html?seq=…` handlers (~200 captures) | ❌ sampled — render empty (JS/gate) | [LOG] 2026-08-05 |
| `ftp.e2soft.com`, `ftp.abalonet.com`, `pds/file/download.e2soft.com` | ❌ zero Wayback captures — no FTP/storage subdomain was ever crawled for either company | [LOG] 2026-08-05 |
| Host guesses round 2 (dispel.kr, dispelonline.com, abalon.net, e2net.com…) | ❌ zero or modern homonyms (2021+ shops/spam) | [LOG] 2026-08-05 |
| Bot-walled engines/APIs (round 2, 2026-08-05): Bing HTML (empty results container to fetchers), Invidious public instances (all HTTPError), grep.app (still 403/429), Wayback `__wb/search/anchor`, KGMA `image-search` POST (CF 403) & `ai-stream` & comments API | ⚠ method-fails, not negatives — **real-Chrome retry (same day): upload + full page-category selection OK, backend still "이미지 검색 중 오류" ⇒ server-side outage; parked in [leads](leads.md)** | [LOG] |
| "Dispel" hosts from the Wayback keyword sweep: `dispel-dispel.hp.infoseek.co.jp` (JP music group), `dispel.net` ("project dispel" — UK personal RPG/affiliate domain), `dispel.ru` "Rise of Darkness" + `dispel.clan.su` (Russian **Lineage 2 private server named "Dispel"**, 2005–08), rest = hair-care/security firms | ❌ all homonyms — no game content | [WB-KEYWORD] |
| btdig.com & Naver search from the real-Chrome session | 🚫 policy-blocked on both our browser surfaces — stays a user-manual task (§3/3b) | [LOG] |
| **Coverdisc window 2002-07 → 2004-06** (the gap our first sweep left), incl. **51 Spanish-language discs around the ES release of March 2003** + late generic coverdiscs + RU magazine discs | ❌ **170 IA items probed by ISO path-table triage, 0 batch signatures** (162 clean / 5 packed / 3 no-image). With the 256-item 2001-09→2002-06 corpus, the archived-coverdisc lane is now closed on **both** sides of the release window | [LOG] [IA-SIBLINGS] |
| Korean university / ISP / portal file archives (ftp.kaist, ftp/mirror.postech, hanyang, kreonet, kornet, bora, dacom, nuri, empas, hanmir, netian, dreamwiz, sayclub, hitel, chollian, daum, freechal, korea.com, hanafos, nownuri PDS) | ❌ **every era host is dead today** (NXDOMAIN/timeout); only `ftp.kaist.ac.kr` still answers and now mirrors only Linux/MacPorts. Wayback shows no Dispel-family path on any of them *(a few CDX queries hit rate limits — worth one re-run)* | [LOG] |
| Gamemeca live archive searched for an **autumn-2001 news item about the English demo** (`디스펠 데모`, `영문 데모`, `이투소프트 데모`…) | ❌ the site's index returns only the 5 known era articles; **no demo-release announcement exists there**. E2Soft's own notice/news listing pages have no captures in that window either | [GMECA-5646] [LOG] |
| The demo's **detail page** `demo_read.html?…id=demo00013…` (reached via a `move.html` 302) | ❌ **never captured with parameters** (9 captures, none carrying `id=`) ⇒ the untruncated filename cannot be recovered from Wayback; it stays an inference | [E2-OPENDIR] |
| **Western demo portals & news** (3DGamers, GamersHell, Avault, DemoNews, Blue's News full 1996→2026 archive, GameFAQs, "Game Patches D" archive) | ❌ zero game-Dispel anywhere (Blue's: 30 hits, all the verb; calibration: Droiyan also 0 there) → **demo never had Western distribution** | [LOG] [IA-SIBLINGS] 2026-08-05 |
| ed2k-era link sites (jigle, ShareReactor, FileDonkey, FileMirrors) in Wayback | ❌ no dispel URLs (FileDonkey search path = 302-only) | [LOG] 2026-08-05 |
| FilePlanet / MegaGames CDX regex scans | ⚠ domains too big — HTTPError (method limit); IA's FilePlanet mirror collection = 0 dispel items | [LOG] 2026-08-05 |
| **Guessed fan-host battery** (17 era free-hosting names: dispel.pe.kr, dispel.wo.to, dispel.com.ne.kr, abalon.co.kr…) | ❌ two hosts existed but both false positives: `dispel.wo.to` → "New Genesis World", a **4LEAF card-game guild site whose webmaster's *nickname* was 디스펠** (all 13 page-captures fetched & read; he quit Dec 2001); `dispel.com.ne.kr` → Netian shell frameset, content frames never captured (unknowable). Other 15 names: 0 captures. *Method validated — hits just weren't our game* | [LOG] 2026-08-05 |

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
[E2-OPENDIR]: sources.md#e2-opendir
[GMECA-5646]: sources.md#gmeca-5646
[WEBRATE]: sources.md#webrate
[E2-GATE]: sources.md#e2-gate
[E2-DEMO404]: sources.md#e2-demo404
[E2-ENG-KR]: sources.md#e2-eng-kr
[E2-HIS]: sources.md#e2-his
[OG-RU]: sources.md#og-ru
[CDA-ARCH]: sources.md#cda-arch
[KGMA]: sources.md#kgma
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
