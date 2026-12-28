# Search log

A running, dated record of what has been searched, so effort isn't duplicated. Add an entry for every session — including **dead ends** (a documented dead end is a result).

Format: `date — source/query — result — link(s)`.

---

## 2026‑07‑21 — Internet Archive / Wayback (E2Soft) — ✅ decisive

- Enumerated the full `e2soft.com` CDX (14,002 rows). Confirmed the Dispel English demo (`demo00013`, `Dispel_Eng_Demo.exe`, 349 MB, 2001‑09‑25) is **absent** from the archive: download gated behind member login; direct demo `.exe` URLs captured only as 404. Full write‑up: [`wayback-e2soft.md`](wayback-e2soft.md).
- **Recoverable** confirmed: Dispel patches 1.31/1.41/1.42, full `/dispel/html/` site, 27 unique `/dispel/img/` images (of ~120 capture rows). See [`../found-media/wayback-recoverable.md`](../found-media/wayback-recoverable.md).
- Extracted the official **prologue** text (creation myth: DMAN, Haras, Bara, Gid, Galgadol, Hallom, Elohim) → summarised in [`../docs/game.md`](../docs/game.md).
- Probed Abalon domains: `abalon.co.kr` = 0 rows; `abalonsoft.com`/`abalon.com`/`abalon-ent.com`/`abalongame.com` exist but likely the **unrelated western AbalonSoft** — unconfirmed.

## 2026‑07‑21 — Broad web sweep (4 parallel passes) — ✅ completed

All four independently concluded: **the English demo is not on the open web** (`demo00013` / `Dispel_Eng_Demo` = zero hits anywhere). What exists online is the **full game** (KR/PL/RU/ES), never a demo. Highlights:

- **Korean web** — ❌ demo absent. Found the **Doogi** launcher/community (<https://nemo838.tistory.com/3220>, <https://cafe.daum.net/nemo838>) preserving the full Korean game; magazine documentation (PC Champ 2/1999, PC Power Zine 6/2000). Reddit/DCInside blocked to automated tools.
- **File‑search / FTP / Polish** — ❌ demo absent. Key breakthrough: English host was **abalonet.com** (`dispel_ad4.zip` = 404). Full‑game mirrors: archive.org `DispelPL`, myabandonware, **chomikuj.pl** (Polish parts + `DispelPatch143.exe`). filepursuit/peb.pl/open‑dir dorks = nothing.
- **China / Taiwan / Russia** — ✅ confirmed **神鬼戰將 = Dispel** (Bahamut s=3147, E2SOFT, 2001‑09‑20) and **Чернокнижник = Dispel** (Russobit‑M / Akella). Export to PL/RU/ES/TW confirmed. Taiwan disc **undigitized**. Full‑game ISOs on archive.org/old‑games.ru.
- **Provenance** — ✅ merger (E2Soft⇄Abalon, May 2000), full **credits** (MobyGames), gameplay/plot/system reqs, press dates. **ECTS 2000 / TGS: not corroborated; evidence against ECTS** (Korean pavilion lists exclude E2Soft/Abalon) *(⚠️ superseded by deep dig #4 below — shows CONFIRMED from primary sources)*. TCRF documents unused content.

Details folded into [`../docs/`](../docs), [`../found-media/full-game-releases.md`](../found-media/full-game-releases.md), [`community.md`](community.md) and [`sources.md`](sources.md).

## 2026‑07‑21 (deep dig #2) — coverdisc corpus & filename recheck — ✅ breakthrough lead

- **Exact‑filename recheck** — `"Dispel_Eng_Demo.exe"` on the open web = **zero real hits**. archive.org `dispel AND mediatype:software` = 24 items, **all full‑game** (`DispelPL`, `dispel-spain`, a Spanish "portable") — **no demo**. archive.org **coverdiscs** collection = **0** hits for dispel. The term `e2soft` returns exactly **one** archive.org item — **not Dispel** but E2Soft's MMORPG **Vastian Online** ([`Vastian-OB-Installer-20030410`](https://archive.org/details/Vastian-OB-Installer-20030410)).
- **BREAKTHROUGH — the Vastian uploader.** That item was uploaded by IA user **mirubackup1** *(address → private P4)*, a Korean preservationist with **186 IA uploads** incl. E2Soft software and **Korean PC‑magazine coverdisc dumps** (Net Power, **PCGM**, **GamePia**). Prime contact **and** in‑hand searchable corpus → new page [`coverdisc-corpus.md`](coverdisc-corpus.md).
- **Net Power ruled out.** Read the Net Power **2001‑11** disc scan ([item](https://archive.org/details/netpower_cd_2001_11)) — it's an **online‑games‑only** CD (Lineage IX, 바람의나라, Metin, ApplePie, Elancia…). Dispel is packaged single‑player → never on Net Power. Right vector = packaged‑game mags (PCGM/GamePia/PC파워진/PC챔프).
- **Limitation:** those dumps are raw CloneCD/Alcohol/BIN images (not ISO) → contents not listable remotely; need per‑disc scan triage, an ask to the uploader, or a targeted download+mount.

## 2026‑07‑21 (deep dig #3) — coverdisc ISO triage + 2 agents + magazine OCR — ✅ thorough, still ❌ found

- **ISO directory triage (novel method).** Read the ISO9660 path table of **16 disc images** (every PCGM + GamePia issue **2001‑09 → 2002‑02**) by fetching only ~12 MB each via HTTP Range — auto‑detecting 2048/2352/2448‑byte sector geometry. **No `DISPEL` folder on any disc.** Method + full table in [`coverdisc-corpus.md`](coverdisc-corpus.md). (Caveat: a demo as a loose file inside a generic `DEMO\` folder wouldn't be caught; a 349 MB demo almost always has its own folder.)
- **Korea Game Magazines Archive** (`koreagamemagazinesarchive.org`, OCR + JSON API) — **PC파워진 (PC Power Zine)** is *the* magazine that covered Dispel (1999→2003); but its 2001 cover‑CDs are **not** in the archived disc corpus. The `디스펠 시연판` hits are **false OCR co‑occurrences** (시연판 = other games on shared index pages; one is a 2004 nostalgia column). No OCR proof of the 2001 English demo on any specific disc.
- **Redump.org** — no `Dispel`; **Чернокнижник (Russian retail) IS catalogued**. No demo.
- **Two parallel research agents** (Korean deep sweep + Western mirrors/coverdisc/P2P) both concluded **the demo is on no indexable source**. Reconfirmed: E2Soft only ever listed **one** demo (`demo00013`, English) → any coverdisc "Dispel demo" would be *this* file. New leads surfaced: **Dispel Discord = the community file stash** (alt invite `discord.com/invite/fSVfhkfJ88`), **butcherabsol**, **reszy/DispelTools**, **Korea Game Magazines Archive**, DCInside lost‑media gallery. Both agents independently hit the **tcrf.net/Dispel prompt‑injection honeypot** and correctly ignored it (documented in [`community.md`](community.md)).
- Verified origin record (Wayback): demo_list.html capture `web.archive.org/web/20011208121603/http://www.e2soft.com/kr/download/demo_list.html…` shows the `demo00013` / `Dispel_Eng_D...` / 349MB row; the `download.html?id=demo00013` handler capture is a **377‑byte member‑login alert** → proves why the bytes were never archived.

## 2026‑07‑21 (deep dig #4) — trade shows CONFIRMED + Acclaim + marketplaces — ✅ major

- **Corrected a wrong earlier conclusion.** The show claims are **real**, proven by the developers' own archived sites: **TGS** (동경 게임쇼, March — Spring 1999), **E3 1999** (May, LA), **London ECTS** (단독부스 / standalone booth), + Korean launch events (용산/여의도). Sources + Korean quotes in [`../docs/exhibitions.md`](../docs/exhibitions.md).
- **🔑 Acclaim.** E2Soft's 연혁: *"게임 디스펠 어클레임사와 수출 계약"* — **Dispel signed to Acclaim** for the West → the likely reason the English demo exists. Full confirmed export list: **Greece, Poland, Russia, Spain, China, Taiwan**. New search direction = **Western/Acclaim** channels + **ECTS 2000 press kit**.
- Also confirmed from the same pages: music by **LYON MUSIC**; **대상** (grand prize) in the MIC 게임사전지원제 pre‑production program.
- **Marketplaces** ([`marketplaces.md`](marketplaces.md)): Bunjang API = no Dispel items now; **Ruten TW = 18 `神鬼戰將` listings** (Taiwan boxed game on sale); Shopee/eBay/Yahoo‑JP bot‑blocked (need a browser).

## 2026-07-26 — repository refactor & source audit — 🧹 (no new search results)

- Introduced a **central source registry** ([`sources.md`](sources.md)) with stable IDs (`[E2-HIS]`, `[KGMA]`, …) and retro-fitted **per-claim citations** across all `docs/`, `lost-media/`, `found-media/` pages and the README.
- **Consistency fixes:** README and `docs/timeline.md` still called the trade shows "unverified" — now aligned with the confirmed evidence [`../docs/exhibitions.md`](../docs/exhibitions.md); `leads.md` ECTS item closed as CONFIRMED; Korean-demo existence in `lost-media/02` downgraded from "very likely" to **unconfirmed, evidence leans no** (only the English `demo00013` was ever listed); Vastian Online added to the E2Soft catalog; Greece/China export contracts surfaced as explicit research targets; Greek line added to the README beacon.
- Honest-provenance rules now stated in the README (claims without a source are marked unverified).

## 2026-07-27 — magazine-scan full-text mining + Chrome pass (deep dig #5, part 1) — ✅ new regional finds

- **archive.org full-text ("e2soft")** surfaced print traces, then per-item OCR grep confirmed:
  - **Soft World 軟體世界 (TW)**: Dispel 中文版 announced **Apr/May 2000** under the **宇多媒體** distributor block; scheduled **Jan/Feb 2001**; released as 神鬼戰將 with coverage in **#150 (Oct 2001)** printing `www.e2soft.com` [SWM]. → TW publisher candidate identified; possible early alternate Chinese title (~~garbled OCR — verify against scan pages~~ **read on the pages 2026-12-24: publisher 會宇多媒體 (Smec), title 封魔誌, first listed 1999-12-20, last for November 2000; "Jan/Feb 2001" was a misreading** [SMEC-TW-2612]).
  - **CD-Action 5/99 (PL)**: demo column covers **Lamentation Sword** — "udostępniają ją … E2Soft i Trigger Soft" [CDA-ARCH] → maps patch codename `trigger` → **Trigger Soft**; proves E2Soft demos reached Polish coverdiscs in 1999. **CDA 2000–2002 = zero Dispel/E2Soft** (meaningful negative).
  - **Страна игр #111 (RU)**: E2Soft hit = **Droiyan** review (Russobit-M) [SI-111] — sibling context only.
  - "daemonlon" full-text = only 19th-century OCR noise; negative.
- **Wayback CDX**: `acclaim.com`/`acclaim.net` have **zero** dispel-named URLs (URL-level check only — page-text can't be CDX-searched); softking/toget TW portals: 0 (files behind numeric IDs — weak negative).
- **Chrome pass**: namu.wiki article read in full (adds: KR package bonus = 2 character art sheets + world map; no demo/beta mention) [NAMU]; **Naver blocked by extension policy**; Daum 디스펠 데모 = empty; DCInside 디스펠 아발론 = unrelated noise.
- **6-agent workflow sweep** (lore-terms, KR, PL/RU warez archives, FTP/open-dir, CJK, Western press) launched — results pending.

## 2026-07-27 — 6-agent workflow, part 2 (lore-EN + Korean finders returned) — ✅✅ major recoveries

- **✅ RECOVERED: the PC파워진 1999-09 cover-CD trailer** — on YouTube as *"Dispel - First Trailer - PC POWER ZINE September 1999"* (Fureksu Clips) [YT-TRAILERS]. **✅ RECOVERED: the Polish "Prolog" cinematic trailer** (PC World Komputer jubilee 2001; 2 independent uploads; first-party trace = PC World's dead `ftp/pobierz/gry/928.html` page [PCW-FTP]).
- **Beta identified**: Anakin's own 2008 blog documents his **Dispel multiplayer beta CD v1.0** with photos + provenance (E2Soft acquaintance; test CDs to selected owners; public v1.3 "completely reprogrammed") [ANAKIN-BLOG]; he also holds a **Mirror War: Silver Woman beta CD**. Print corroboration of an *earlier single-player* closed beta: PC파워진 2000-03 "1차 베타 테스트 총정리" [KR-PRINT].
- **Acclaim deal fully documented**: contract after **E3 May 2000**, **$1.2M / $6 per copy / 200k+ expected**, export planned July 2000, battle-server to be added first [INEWS-ACCLAIM] [KR-PRINT]; **Acclaim NY ran a 4-week test with a supplied build** → an English/test build existed at Acclaim in mid-2000 [KR-PRINT]. **ECTS pinned to 2000** (Abalon news 2000/10/02: Bruce Shelley met CEO Park during "the last ECTS period") [AB-NEWS-EN]. E2Soft ads billed Dispel "E3 출품작" (Jul 2000) [KR-PRINT].
- **Polish date reconciliation needed**: PL covermount release **2001-05-04** per [PL-DUB] vs "1/2001" recorded on [IA-DPL]; jubilee set was **4 CDs** (archived Allegro auction).
- **Meaningful negatives**: `Dispel_Eng_Demo`/`demo00013` = zero hits on every engine tried; lore terms (Daemonlon/Piachi/Galgadol) have ~no English-web footprint → era English press push never happened (consistent with Acclaim deal dying); KGMA supplements DB catalogs no Dispel demo on any Korean cover CD; GRYOnline (biggest PL demo host) never carried a Dispel demo; Korean wikis don't know the English demo exists.
- New leads: dead PL fansites to CDX-crawl (`dispel.prv.pl` snapshot 2002-11-29 + namaxa/juha/doker.prv.pl), dead KR blog `dispelrpg.tistory.com`, RPG Codex Droiyan 2 translation thread (403 — browser needed), gry-online.pl 20-year thread, Fureksu Clips channel enumeration.
- 4 finders (FTP/open-dir, warez PL/RU, CJK, Western press) + verifies hit a session limit — **workflow resumed** (same run id, cache replay).

## 2026-07-30 — workflow part 3 (FTP/open-dir, warez PL/RU, CJK finders returned) — 🎯 TAIWAN VERSION RECOVERABLE

- **Taiwan release located in the wild — then CORRECTED: the project owner already holds a TW ISO** [OWNER], so this is a *mirror*, not a recovery. MEGA folder contents decrypted **without downloading** (AES attr decryption via the folder key): plain `神鬼戰將_中文版_CD1.iso` (288,552,960 B) + `_CD2.iso` (299,411,456 B), **no extras/demo inside** [PTT-MEGA]. Value: checksum cross-verification vs the owner's copy — note both discs are far smaller than KR (588+347 MB) / PL (541+656 MB), so either TW cut FMV/music (as Russia did) or dumps differ. Other vectors: 藏經閣 #247 on Baidu Pan [CANG-247]; Ruten bare discs NT$1,899 + five 首發大盒版 big-box sets ~NT$18k [RUTEN]. **TW publisher resolved: 光譜資訊/Spectrum; pre-release Chinese title 封魔志** [ALI213].
- **🇵🇱 IDG CyberJoy directory** [IDG-CYBERJOY]: archived 2001 listing names **5 promo videos with exact sizes** — `prolog.avi` 57,230,432 B (source of the recovered trailer) and **`dispel.avi` 43,984,978 B (unrecovered second video)** + zips. Origin dormant (522/000, not NXDOMAIN) — poll; contact IDG / the dispel.cba.pl maintainer *(address → private P6)*.
- **E2Soft English mini-sites** for Dispel + **War of Mirror** + wwar on `e2soft.co.kr` (Mar–Apr 2001) [E2-ENG-KR]; CDX of 356 unique URLs: **zero demo paths ever crawled** — corroborates the login gate.
- **Conclusive negatives:** live FTP/open-dir world exhausted (mmnt.ru + filesearching.com the only survivors, both zero; filepursuit/filechef/odcrawler/searchftps etc. all dead); r/opendirectories full history: never mentioned; exact filename `Dispel_Eng_Demo(.exe)` / `demo00013`: **zero on Brave/DDG/Marginalia** — not even dead-link mentions; RU side flatly negative (old-games.ru both threads fully read: *"английской версии не существует"*; 3 rutracker topics: no demo; peb.pl sole thread = full PL rips, links dead); chomikuj = full-game rips only; VeryCD gutted; Japan dry (no era coverage; TGS 1999 reports name only Lineage among Korean titles; Spring-1999 report mentions unnamed "Korean booth RPGs" [weak]).
- New human leads: PTT/MEGA sharer `danny5417`, Bilibili archivist 怀旧藏经阁 (藏經閣 series), the dispel.cba.pl maintainer *(address → private P6)*, HG101 Korea authors, Inveth/dispel-game-installation + LordCardwell patch Drive (gry-online thread).

## 2026-07-30 — workflow part 4 (west-press finder + verify pass; Chrome gap-closing) — workflow COMPLETE (22/22 agents)

- **CORRECTION to 2026-07-21 entry: Redump DOES catalog Dispel** — the **Spanish retail 2-CD set** (discs 127429/127430, added 2025-09-10 by "discpreserver"; my earlier quicksearch read only the nav letters — sloppy, missed it). Verify agent read both pages in-browser: **CD1** 602,925,792 B, CRC-32 `841749c1`, MD5 `54c27407f82c1e4a6f6de64c3d94ef91`, SHA-1 `a8e3bde5f5ef75f3cb63c79a5c2e368e787e10a8`, vol `Dispel_1`, pressed MPO Ibérica, PVD 2002-08-16; **CD2** 627,090,240 B, CRC `5d9367a7`, **1 data + 11 audio tracks** (Red Book soundtrack!), vol `Dispel_2`, PVD 2002-07-24; serials 10012001/1-2. Not the demo — but byte-perfect ES reference hashes for the project.
- **Western-press negatives (Acclaim angle):** Wikipedia "List of Acclaim Entertainment games" (incl. cancelled section) — no Dispel/Abalon/E2Soft; Unseen64 Acclaim cancelled/beta archive — nothing; GameSpot "Acclaim Talks 2000 Game Lineup" (Apr 2000) — no RPG/Korean title (weak negative, read via search synthesis); Felipe Pepe's Korean-RPG history — no Dispel/Acclaim. **PC Gamer US coverdisc catalog 1996–2011 (blackfalcongames.net) checked title-by-title: no Dispel** — solid negative.
- **Eurogamer ECTS 2000 show diary read IN FULL via Chrome** (closing the finder's unread gap): notes *"Canadians, Russians and Koreans on hand"* among exhibitors — **Korean presence at ECTS 2000 corroborated**, but no Dispel/E2Soft/Abalon/Acclaim-RPG named anywhere. <https://www.eurogamer.net/ects2k-diary>
- **wiki.redump.org is defunct** (Apache 404 on all paths) — the PC Zone (UK) coverdisc list is gone from there; retry via Wayback or forum.redump.org someday. **2026-12-25:** it is back at `wiki.redump.info` [REDUMP-INFO-2612].
- Bottom line of the whole 22-agent sweep: **zero Western-side footprint of the Acclaim deal** (Korean-side sources remain the only documentation) and **zero trace of the demo bytes on the indexable web** — the demo hunt now rests on humans (Fureksu Clips, mirubackup1, Discord/butcherabsol, KGMA curator, Doogi, danny5417, 怀旧藏经阁, the dispel.cba.pl maintainer (P6)) and dormant servers (IDG `download.idg.pl` — poll for `dispel.avi`).

## 2026-07-31 — deep dig #6: KR auctions (big box / Colosseum beta), Anakin re-read, ex-staff leads — mostly ❌ market, ✅ leads

- **Korean auctions for the KR big box: negative across the board** — KOBAY live search 0 (both categories), Bunjang 0, Google sweeps show no sale traces; 중고나라 web domain dead (cafe needs Naver account). Watch-list + big-box ID checklist added to [`marketplaces.md`](marketplaces.md). Wayback is a weak vector here (auction titles don't live in URLs; listings JS-rendered).
- **Colosseum beta CD: no second copy ever documented/sold.** The r/DispelRPG wiki *already runs* "SEARCH FOR LOST MEDIA: Dispel Colosseum BETA" (beta 01/2001, public 04/2001) and asks for exactly the disc Anakin holds [RDR-COLO].
- **Anakin's post re-read in full** [ANAKIN-BLOG]: the beta CD **still installed and ran in 2008** (v1.0 title screen) → current "damaged" = ongoing disc rot → **imaging is time-critical** *(⚠️ superseded 2026-08-05: recovery declined by the holder; disc no longer reads — see [ANAKIN-DISCORD])*. Photos document 4 discs (2 game + public mail-out multi v1.3 + beta v1.0). He "spoke with the maker's side" back then → the acquaintance trace runs through Anakin himself. Comments incl. a 2023 Polish "Można odkupić?" comment *(commenter → known to the owner)*.
- **New ex-staff lead:** 박정수 (Park Jung-su) — Dispel character-design credit → Wemade '창천' lead, profiled by etnews 2005 [ETNEWS-PARK]. Timeline corroboration: Dispel KR release **May 2000** [KEVINO].
- **3-agent workflow returned (institutions / Acclaim / Colosseum-market):**
  - **Institutions** [INST-ARCH]: ranked — VGHF (3 Acclaim press kits + Flitman papers; `info@gamehistory.org`), The Strong/ICHEG (curator contact → private P5), Centre for Computing History (holds an ECTS press-kit artifact; `collection@computinghistory.org.uk`), Nexon Computer Museum (archives unreleased KR games). None has Dispel *catalogued* (catalogs bot-blocked — verify by hand). archive.org hosts the **Sony** ECTS-2000 press kit (PS2/PSone discs — file lists inspected: no PC content, negative) [ECTS-IA].
  - **Acclaim** [ACCLAIM-CORP]: corporate track = dead end (Ch.7 2004; Oak Point: "did not acquire books and records"; today's 2025 relaunch = zero continuity). **Productive path = named era execs** (Bilger/Ma/Suarez/Cousens/Jafrato/Jackson — from Acclaim's own archived press releases) + VGHF as partner. No trade-press record of any Acclaim–Korea deal beyond Dispel itself.
  - **Colosseum market** [GMECA-5150]: zero sale/trade traces of the Colosseum CD or beta CD anywhere; single unanswered 2019 buy-inquiry (스파이크27, Ruliweb). Primary 2001-03-10 Gamemeca article: public CD mailed to ALL registered owners; **beta testers selected by application-and-review** → beta batch small, unnumbered, count unpublished. Namu: big-box **first-print (초회판)** bonus = 2 settei sheets + world map. Also: `dispelrpg.tistory.com` fan blog now 404 (lost resource).

## 2026-07-31 — deep dig #7: European sweep (ES/GR/HU + repo cleanup) — ✅ Spain solved, ❌ Greece/Hungary closed

- **🇪🇸 Spain fully documented** [DOBLAJE-ES] [ABSOC]: publisher **Zeta Multimedia**, budget label "**Titanium**", release **March 2003** (not ~2002); dubbing studio Global; translator Iolanda Rabascall; narrators Rosa Guillén & Carles Davó; full Zeta team credits. abandonsocios thread (read in full): Spanish fans found "not a shred of info"; ES 2-CD rips mirrored on MEGA; **no Spanish demo ever existed/mentioned**. Redump ES hashes already logged (deep dig #6).
- **🇬🇷 Greece closed as negative** [PCMASTER-GR]: OCR grep of **PC Master #125–162** (2000-05→2003-04, full scans, 38 issues) = zero dispel/abalon/e2soft; retromaniax.gr + insomnia.gr via Google = zero. The contracted release [E2-HIS] very likely never shipped.
- **🇭🇺 Hungary closed** [PCGURU-HU]: PC Guru 2001–02 OCR = only an Icewind Dale "Dispel Effects" false positive. (FR/IT: never contracted [E2-HIS]; DE closed earlier.)
- **Repo cleanup:** new [`README.md`](README.md) (status dashboard) + [`dead-ends.md`](dead-ends.md) (30+ closed vectors, tabular); versions.md rows updated (ES/GR/CN/HU).

## 2026-08-01 — deep dig #8: repo audit + six data-derived probes — ✅ batch fully identified, counts updated

- **Citation audit (mechanical):** 70 registry entries, **0 broken anchors**; 9 missing link definitions fixed. Semantic audit (5-agent workflow) returned **23 findings** — all triaged and applied 2026-08-01: 1 wrong-source attribution split (README exports), 5 inference-vs-fact rewordings (credits FMV, timeline Acclaim-wave, e2soft-catalog "proves", colosseum engine-sharing, beta disc-rot), 2 stale-contradiction fixes (TW "undigitized" ×2), 1 date-conflict surfaced (PL "1/2001" vs 2001-05-04 [PL-DUB]), 1 source-discrepancy noted (TW publisher: Spectrum [ALI213] vs E2SOFT in Bahamut's field), and ~12 missing tags/links added (RU/TW titles pointer, Allegro auction URL, dispel.cba.pl contact provenance, IDG check-date, Ruten confirmation wording, NAMU for press issues, CDX count method, FR/IT row, RDR-COLO vs RDR-WIKI). Post-fix integrity check: **0 undefined tags, 0 broken anchors** repo-wide.
- **🎯 2003-10 listing parsed for the first time** [E2-LIST-0310]: **every batch item identified** — `demo00014` = **거울전쟁 체험판 (Korean WoM demo)** `MirrorWarDem...` 203 MB **9,413 downloads**; `demo00002` = **삼국통일 체험판** `sam_demo.exe` 28 MB 7,247 dl; demo00016 corrected to 153 MB. **Dispel demo downloads: ~484 (2002-02) → 1,093 (2003-10)** — 1k+ potential holders. Korean demos out-downloaded English 3–9× → **Korean WoM demo = best-surviving co-traveller; new search vector** (`MirrorWarDemo`, `거울전쟁 체험판`).
- **Closed** (see [`dead-ends.md`](dead-ends.md)): EN minisite had no download section; movie-category (down02, movie00006–22) listing never crawled; CyberJoy `dema/*` = zero relevant filenames in 97 captured URLs; KRG domains = no English D2 demo (but `droiyan1.rar` 21 MB & friends recoverable at 200 — sibling preservation).
- KGMA `어클레임` sweep: mostly other-game noise; KR press covered Acclaim's 2004 bankruptcy (PC파워진 2004-10 p38) — deal-fate trail viable via `이투소프트` 2001–02 queries (open).

## 2026-08-02 — deep dig #9: owner inventory + patch verification — ✅ 1.40 mystery solved, 1.42 notes recovered

- **Owner inventory recorded** [OWNER]: full game **PL/KR/TW/RU/ES** + Colosseum; patches **PL 1.42/1.43/1.44, KR 1.31/1.41/1.42, RU 1.01**.
- **KR Patch 1.40 — verdict:** the link the owner remembered is real: `http://www.e2soft.com/patch/Patch140.exe`, captured **once, as a 404, on 2001-04-17** (path `/patch/`, unlike 1.41+ in `/patch/dispel/`); Patch141.exe appears 2001-04-26 ⇒ **1.40 was a short-lived release superseded by 1.41 within ~9 days** — unrecoverable from Wayback (no capture on any path of e2soft.com / abalonet.com / e2soft.co.kr) [PATCH140]. Added to lost-media (minor target) + dead-ends.
- **New recovery: official 1.42 release notes** (`Patch142.txt`, 6×200 captures): *fixes crash-to-Windows in the 야스헨 dialogue; otherwise identical to 1.41* [E2-PATCHES]. Legacy: `patch.bak` reveals a pre-1.31 auto-download `patch.zip` — zero captures.
- **ES/TW patches:** none known (ES: nothing in [ABSOC]/[DOBLAJE-ES]; TW: nothing in the sweep; 光譜資訊's own site in Wayback = open task). down03 (patch category) listing: **never crawled** (0 captures).
- Repo updated: patch matrix in [`../found-media/full-game-releases.md`](../found-media/full-game-releases.md), owner inventory in [`../found-media/README.md`](../found-media/README.md), versions/lost-media/dead-ends/dashboard.

## 2026-08-02 — deep dig #10: our own discs inspected (PL CD1+CD2, Colosseum) — ✅ multiple finds

- **MD5 manifests generated** for all three discs → [`../found-media/manifests/`](../found-media/manifests/) (901 + 34 + 27 files). ⚠ **One unreadable file on PL CD2: `DirectX8\DX80NTpol.exe` (read error)** — the disc is starting to degrade; raw imaging of our own discs is now also a priority.
- **PL date conflict RESOLVED** [DISCS]: disc 2 is marked **"PCWK CD J/2001/B"** — IA's "issue 1/2001" is a misreading of **J/2001** (jubilee); readme (CD1) dated 2001-04-05; release 2001-05-04 [PL-DUB].
- **Full official Colosseum credits recovered from disc** (`credits.lst`, 131 lines, ABALON STUDIO): "Arthur Park" confirmed as a credited name; new names absent from MobyGames (Jeong Euy-heon & Lee Woong-hee — lead programming; Kim Young-ho, Kim Young-ryong, Park Jong-kwun; + design staff) → [`../docs/credits.md`](../docs/credits.md).
- **FMVs held first-hand** (PL CD2): `Opening.avi` 41,137,756 B, `Credit.avi` 19,931,136 B, `E2Logo.avi` 4,527,934 B + Prologue slideshow; sizes ≠ IDG promo encodes (those remain lost).
- **Colosseum CD documented**: autorun patcher (2001-03-04), `DispelMulti.exe` (2001-02-26), twin patch trees `Patch555/565` (~~❓ meaning open~~ — *superseded: solved as RGB555/RGB565 pixel-format variants, dig #17*), `Patch.txt` notes (Alt-run; Lizardman/Cyclops/Specter; Infra-Vision/Windy Armor/Concentration).

## 2026-08-02 — consistency-hunt workflow (4 agents) — 13 findings, all fixed

Cross-file contradiction hunt returned 13 genuine issues, all applied: demo00016 size 98→**153 MB** everywhere; `wayback-e2soft.md` updated with the 2026-08-01 identifications (no longer "unidentified"); TW publisher caveat (Spectrum [ALI213] vs E2SOFT in Bahamut's field) propagated to versions+timeline; Korea row now reflects **we hold it**; PL date fully propagated (J/2001, 2001-05-04) to versions+timeline; Greece split from China in full-game-releases (❌ closed vs ❓ open); timeline gained the missing **E3 2000** row + Colosseum dates row, and stale open questions (Acclaim date, show years, Colosseum rollout) were resolved/trimmed; game.md now notes the **DirectX 7.0 (KR site) vs 6.0 (EN minisite)** discrepancy; community.md no longer implies the Acclaim NY test build was `demo00013`; developers.md notes the CEO-vs-"Director" title variance; dashboard no longer implies we hold the beta CD (it is with Anakin, unimaged); leads.md de-staled (1,093 downloaders; 1999-only year-pinning); coverdisc triage coverage corrected to **Oct 2001→Feb 2002 corpus issues** (GamePia Sep-2001 closed via scans; PCGM has no Sep-2001 item). Post-fix integrity: **0 undefined tags, 0 broken anchors**.

## 2026-08-02 — deep dig #11: full link audit (143 URLs) + photo archiving + a THIRD recovered video

- **Link audit** (curl bulk + Chrome for bot-gated): 143 unique URLs. **Real fixes applied:** wayback-e2soft.md listing link needed the **full query string** (short variant 404s in Wayback); `find.ruten.com.tw` host dead → migrated to `www.ruten.com.tw/find/?q=` (34+ live items); dead `web.joonggonara.co.kr` removed from the watch-list table (cafe only); Delcampe deep-links 404 (format churn) → generic; archived Allegro auction page now redirects to live search (title fact kept as historical; **live Allegro: 4 offers of the PL edition, ~99 zł**, noted). **Non-issues:** 403/418 on mobygames/eBay/suruga-ya/fandom/museumofplay/auction/gmarket/naver = bot-gates (fine in a browser); `Patch140` Wayback link returns 404 **by design** (replay of an archived 404); e2soft.com historical URLs now answer 200 junk (parked catch-all — already documented).
- **📸 Photos archived** (per owner's request; © Anakin, re-publication pending his OK): [`../assets/anakin-beta-cd/`](../assets/anakin-beta-cd/) — 8 photos of the **Colosseum beta CD v1.0** incl. the running v1.0 title screen; [`../assets/anakin-mirrorwar-beta/`](../assets/anakin-mirrorwar-beta/) — 7 photos of the Mirror War: Silver Woman beta CD. MD5s in folder READMEs.
- **🎞 Third Dispel video found on Fureksu Clips:** ["Dispel - zapowiedź gry" (2:01)](https://www.youtube.com/watch?v=NJmSAgeBEo0) — title matches PC World's dead download page verbatim ⇒ very likely the recovered content of IDG's `dispel.zip`/`dispel.avi` preview [YT-TRAILERS]; channel also hosts two **Dispel OST** uploads. lost-media/04 updated (bytes still wanted for hash-grade preservation).

## 2026-08-03 — audit round 2 (5-agent consistency + citation-adequacy) — 13 findings, all fixed; repo integrity 0/0/0

- **Terminology rule verified repo-wide** ✅ — every file frames Anakin's disc as the **Colosseum beta CD v1.0**; the one residual ambiguity (README's multilingual outreach asking for an unqualified "beta CD") fixed with explicit "Colosseum beta CD / 콜로세움 베타 CD + any unreleased build" wording, also propagated to the outreach templates in community.md.
- **Stale registry entry caught by the auditor:** [REDUMP] still said "no Dispel entry" although the ES 2-disc dump was found 2026-07-30 — registry entry rewritten with disc IDs + hashes; the versions/full-game citations of [REDUMP] are now genuinely supported. [OG-RU] extended with the thread-documented fact that the **Russobit release cut music/video** (now properly supports the size-comparison note).
- **Holdings propagation completed:** Russia + Korea rows in versions.md / full-game-releases.md now carry "✅ we hold it [OWNER]" (matched to the inventory).
- **timeline.md repaired:** orphaned header-less Colosseum row (stranded under "Trade shows") merged into the main chronological table at 2001-01→04 (absorbing the old "~2001 Colosseum" row); Poland row re-sorted to its 2001-05-04 position; **Spain Mar 2003 row added** (was missing entirely).
- Minor: exhibitions "Still wanted" now reflects the recovered 1999-09 video (disc dump still wanted); TW announced/scheduled dates re-hedged as OCR-pending [SWM]; dispel-colosseum's install-requirement cite corrected GMECA-5150→ANAKIN-BLOG; assets/README MD5-note symmetry.
- **Final integrity: 0 undefined tags, 0 broken anchors, 0 dead relative links** (incl. the fixed `manifest.csv` link). New-URL spot checks: all live.

## 2026-08-03/04 — deep dig #12: Abalon board mined in full + the HelleS fansite complex — ✅ era contacts & a new confirmed exhibition

- **Abalon's own board mined end-to-end** [AB-BOARD]: 1,698 unique 200-captures → 817 readable post pages → 403 distinct posts, keyword-mined twice (fast + slow full-coverage run, 91% fetch success). Results: webmaster confirmations (**retail-only, no downloads**, buy at gamemeca.com; Colosseum CD mail-out procedure via `webmaster@abalonet.com` with an E2Soft shipping contact *(identity → private P3)*), reviewer **달팽이**'s beta-tester-circle post, and the trace of a **July-2000 player question "디스펠 데모버젼은 않나오나여"** — title preserved *only* in adjacent-post navigation; the post itself was **never captured** (all candidate nums fetched and excluded). A side mention points to a **Chollian (천리안) Dispel board** — unarchivable (PC통신).
- **HelleS guild fansite complex discovered** [HELLES]: `dispel.gazio.com` (the 2000 frameset **still live in 2026**) → content host `helles.izky.net` dead, but **461 URLs at 200 in Wayback**, incl. a 48-page Dispel fan-site (items/monsters/story DB), guild history (site 2000-04-19; guild 2000-04-22; **first fan save-editor 2000-05-05**; Anti-Abalonet Jun–Jul 2000), download page [HELLES-DL] with an **independently archived `Patch131.exe`**, and member rosters (~100 named members — cited, not republished [HELLES-ROSTER]).
- **Recovered a fan-recorded developer Q&A** ("13 questions to Abalon", 2000-08-08 [HELLES-13QA]): multiplayer architecture (Battle.net-style, 8/room, ~6-floor multi-only dungeons, external server company, server-side saves, PC-bang w/ CD-key), **cut item Sylph's Wing**, **Dispel 2 considered-not-planned**, next project = 풍운 online.
- **NEW confirmed exhibition: DIFECA 2000** (2000-08-09→15, SETEC Seoul) — **Abalon booth promoting Dispel**; guild meetup at the booth; invitation tickets from Abalon [DIFECA-2000]. Added to [`../docs/exhibitions.md`](../docs/exhibitions.md) + timeline.
- **New lost file identified: `dispel_ad4.zip`** — the official **13,089 KB ad video** behind abalonet.com's English "download" banner; Wayback = two 404s only; no ad1–3 siblings [AD-VIDEO]. Added to [`../lost-media/04-trailers-press.md`](../lost-media/04-trailers-press.md).
- **Era-contact continuity established** [WEBRATE]: 달팽이's unique era handle **reappears in a 2018 domain-registration record on a modern platform** ⇒ best still-reachable candidate of the 2000–01 circle *(all specifics → private P2)*.
- **Negatives logged** (see [`dead-ends.md`](dead-ends.md)): HelleS guild zboard **287 pages → 0** demo/영문/베타/콜로세움 mentions; the demo-question post unarchived; `ihelles.com` photo galleries = HTML shells (images not captured; domain dead); `my.dreamwiz.com/helles` 301-only; `masang.gazio.com` placeholder; era search of the P1-family handles came up empty elsewhere
- **Corporate-successor lane documented** [INEWS-MERGER]: E2Soft **merged into Zeus Media 2003-11**; Zeus CEO 서인석 = E2Soft's era CEO; Zeus publishes Gamemeca (자료실 ran to ~2011) → top outreach door for E2Soft-era backups.
- **LNK / Mirror War corrective** [LNK-MW]: Mirror War IP was LNK Logic Korea's (E2Soft = era distributor only); LNK service closed 2024-06-17; 2001 `mwsilver` site archived incl. a beta-patch exe at 200; 2014–23 community boards archived (minable).

## 2026-08-05 — deep dig #13: Gamemeca = E2Soft's own portal; patches 1.22/1.23 documented; ECTS 2000 corrected; walkthrough recovered — ✅ major

- **Gamemeca's file library was E2Soft's own infrastructure** — era listing pages footer: *"Copyright ⓒ 2000 e2soft"* [GMECA-LIB]. Mined 499 archived library pages (2000–02):
  - **Patches 1.22 & 1.23 fully documented** (the versions asked about): `Patch122.zip` **446 KB, ≤2000-05-24**; `Patch123.zip`/`디스펠 1.23패치.zip` **447 KB, ≤2000-05-27** (multiple re-uploads) — *bytes not archived* (storage URLs `download/patch/patch/{id}_{fname}` = 0 captures), but sizes/dates/ids now known → concrete ask for Zeus Media backups.
  - **Patch 1.31 chronology corrected**: available on Gamemeca **by 2000-07-04** (listed 601 KB — conflicts with e2soft's 574,761 B copy captured 2001-03-07 [E2-PATCHES]; either an earlier 1.31 build or rounding — **to check against our held KR 1.31**) *(⚠️ superseded by dig #14: the "conflict" was a CDX transfer-length artifact — real file = 614,912 B ≈ 601 KB, one build)*; plus `patch131.zip` 564 KB (2001-01-25).
  - **Demo library listings (37 pages incl. Sept-2001 era): no Dispel demo row** (partial coverage) — Gamemeca did not visibly mirror `demo00013`.
- **ECTS 2000 rewritten from the on-site Korean press report** [GMECA-ECTS]: E2Soft's **first** ECTS; booth featured **World War 2** (not Dispel — Dispel absent from Gamemeca's exhibit coverage); interest from Eidos/Take 2/Infogrames **and Spanish/Polish producers** (foreshadowing the actual PL/ES Dispel releases); **detailed export talks with Ubi Soft**; **BBC visited** after the German-insignia booth incident. **New named lost media**: booth photos `e2_4.jpg`/`e2_7.jpg` + Korea-pavilion video `korea.asf` (mms — unarchivable then) → top items for the Zeus Media ask. Exhibitions/timeline updated with this nuance.
- **HelleS stage walkthrough RECOVERED into the repo** → [`../found-media/recovered/helles-stage-guide.md`](../found-media/recovered/helles-stage-guide.md): 13 posts (parts 2–12 + tips + finale; daily 2000-07-16→30; earliest known Dispel walkthrough, morality effects per quest). **Part 1 (`number=236`) has 0 captures — lost.**
- Patch-hunt battery elsewhere: **1.2x/1.40 on zero other hosts** (e2soft/abalonet/helles CDX filters; toget.co.kr & myfolder.net = 0 for both `dispel` and EUC-KR 디스펠). New 404-only curiosity: `e2soft.com/patch/Patch107p.exe` (captured 2001-04-17, same day as the 1.40 404) — an early patch with no surviving copy, game unattributed.
- **World War 2 (월드워)** added to the sibling catalog — E2Soft's ECTS-2000 flagship; own product minisite archived (`/kr/games/wwar/` weapon DB @200) [E2-CDX] [GMECA-ECTS].
- Gamemeca 2000 points-ranking page (in the `/event/dispel/` dir — otherwise a points-info page, no Dispel content) lists a name-variant of E2Soft's shipping contact under handle `mrson0` (identity details → private P3) [AB-BOARD].
- Blocked/negative: donga.com fully bot-gated (DIFECA press = user-side task, also Naver News Library); BBC's ECTS-2000 booth-incident coverage not indexed in modern search (manual BBC archive task); `bbs4u` guide part 1 unarchived.

## 2026-08-05 — owner input (three vector closures) + manual-task split — 🧹

- **Fureksu Clips closed as a lead** — owner's call (owner's call); nothing more to obtain beyond the already-recovered videos.
- **Korean magazine scanning deprioritized** — per the owner, the KR press is already scanned by the scene (incl. Fureksu); the library/legal-deposit angle for magazine discs is not worth pursuing.
- **Colosseum beta CD imaging BLOCKED — now fully documented** [ANAKIN-DISCORD]: a first-hand Feb-2026 exchange establishes the beta discs are **individually burned CD-Rs**, the disc **no longer reads**, and **recovery was declined by the holder** — respected. Full log & condition specifics → `../private/anakin-discord.md`. Implication: independently-aged copies at other recipients may survive ⇒ **second-copy hunt is the primary route** ([`../lost-media/03-beta.md`](../lost-media/03-beta.md)).
- All human-only actions consolidated into the new **[`manual-tasks.md`](manual-tasks.md)** (outreach sends, logged-in checks, local disc checks, decisions).

## 2026-08-05 — deep dig #14: mirror secured; patch sizes corrected; the English site text-mined; lore-keyword sweep — ✅ multiple

- **Wayback mirror secured** → [`../found-media/mirror/`](../found-media/mirror/) (9 files, MD5+SHA1 manifest): Patch 1.31/1.41/1.42 from **both** hosts each — **every cross-host pair byte-identical** — plus `Patch142.txt`, the patch-notes page, and LNK's `mwlsb1.15p.exe` (sibling preservation).
- **Patch-size errata:** the registry's old figures were CDX *transfer* lengths. Real bytes: **1.31 = 614,912** (≈601 KB — **the Gamemeca-listing "conflict" dissolves; one 1.31 build existed**), 1.41 = 568,241, 1.42 = 569,856. Registry/matrix/timeline corrected [E2-PATCHES].
- **English minisite fully text-mined** [E2-ENG]: official EN romanizations (DEAMONLON/DAEMONON, AESH, YAMM, SHEREG, DMAN, **NAHASHI** = Daemonlon's capital, ADON, SHEM, Haras) + full **English character-name set** (Shyas Hearon, Unkus Toom, Kasra Aesh, **Yass Hen**, **Razkel**…); the feature page states **Daemonlon was the *first* playable area (~20 h, poisonous swamps)** → cut-content confirmation for the owner's report, documented in [`../docs/game.md`](../docs/game.md); **WS_FTP.LOG uploads date the EN site to 2000-08-30/31** (revised 09-18) — built straight into the ECTS 2000 window.
- **Lore-keyword sweep — decisive negative:** every unique official EN string (Daemonlon/Deamonlon, Nahashi, "Unkus Toom", "Shyas Hearon", "Kasra Aesh"…) returns **zero web-wide** ⇒ no one who had the English build ever described its contents anywhere indexed. The vocabulary is now an identification/alert asset in [`../lost-media/01-english-demo.md`](../lost-media/01-english-demo.md).
- **EN character-art set = named lost media** (only the directory listing captured; 0 art captures) → added to [`../lost-media/04-trailers-press.md`](../lost-media/04-trailers-press.md) + the Zeus ask.
- **Sibling-demo sonda on Gamemeca's demo library** (120 pages re-mined for the 2001 batch): **Excalibug's demo was mirrored there** — detail page @200: `ex.zip`, **115,139 KB, uploaded 2002-01-14, 4,765 downloads by Apr 2002** (= the content of the lost `demo00017`; wider reach than e2soft's own listing) — storage URL 0 captures, bytes still lost. Also documented: a user-uploaded 3 MB *"데모거울전쟁임다"* `Mirror_War.exe` (2001-07-10, up to 4,069 dl; direct path `demo/gd501200100713_Mirror_War.exe` revealed in commented-out HTML — 0 captures) and the 108 MB Droiyan Online installer (2001-10-19). **No Dispel row anywhere** (reconfirmed). Net: the gamemeca file store was never crawled at binary level — every recovery path runs through the **Zeus Media backup ask** [GMECA-LIB].

## 2026-08-05 — deep dig #15: the board-infrastructure campaign closes — ✅ map complete, ❌ no new demo/beta talk

The last unmined community venues of the E2Soft world are now done; **every known era board has been content-mined end-to-end**:

- **E2NET's own domain found & mined** [E2-BOARDS]: `e2net.co.kr` boards (Feb–Aug 2001) — portal's own beta Feb 2001, opening ~March (admin's words), Mirror War roster demands, **zero Dispel talk**.
- **`ns.e2soft.com` found & mined** [E2-BOARDS]: later-dated Dispel-site mirror (2003 captures), a Samguk map way-board (no Dispel), and **2005 pages branded Gamemeca** — the server-level proof of the e2soft⇄Gamemeca continuity.
- **LNK Mirror War community (2014–23): 1,703 pages, 0 hits** — the sibling game's later community never touched Dispel [LNK-MW].
- Also closed this day (logged above/dead-ends): OASIS (0 for everything), Usenet han.rec.games (coverage starts 2003 — *in that file; the older years were found on 2026-12-24 [USENET-NAT-2612]*), KR/TW/CN portal URL-sweeps, base-game beta board (401-only [AB-BETA]), E2Net client binaries (never archived).

**Net read:** era Dispel conversation lived in exactly three places — **abalonet's koinboard** [AB-BOARD], the **HelleS guild ecosystem** [HELLES], and print [KGMA] — and all three are now fully mined. Community archaeology is **done**; everything further runs through people (outreach) and backups (Zeus/KOCCA).

## 2026-08-05 — deep dig #16: build forensics, the base-game beta dossier, 신경민, photo analysis, paper-trail OSINT — ✅ multiple *(ran concurrently with #15's miners)*

- **Patch build forensics** (ZIP internals of our mirrored SFX archives): 1.31 content freeze **2000-06-26** (files 05-09→06-26 ⇒ ~Jul-4 release, closing the triangle with the 자료실 upload); **1.41 built 2001-03-29** (adds `MonsterInGame/`); **1.42 built 2001-05-17** (7 months before its first capture); e2soft ≡ HelleS copies identical down to internal timestamps [E2-PATCHES]. Full patch file-inventory recorded (Event\*.scr quest scripts, dialogs, DBs) as verification reference.
- **The base game's closed beta (1차 베타) fully dossiered** [AB-BETA] [KGMA]: recruitment **1999-12-27** (homepage), test window **2000-01-21→02-13**, "98% of system bugs fixed", bug pipeline = the **password-protected `/beta/` board** (sole Wayback trace = a 401 capture, 2000-05-06); the wrap-up article (PC파워진 2000-03 pp.166-167) prints **screens of the beta build** — its only known imagery. Both betas (SP + Colosseum CD-R) now share one dossier and one witness circle ([`../lost-media/03-beta.md`](../lost-media/03-beta.md)).
- **달팽이 identified: 신경민 (Shin Kyung-min)** — PC파워진's Colosseum review byline (2001-04 p.260) matches his board e-mail; a multi-year 파워진 writer (5 issues 2001–2004) [KGMA] [AB-BOARD]. The review also records the multiplayer patch **exceeded 400 MB** (why it shipped as a CD).
- **Colosseum/E2넷 print pack** [KGMA]: official ads branded **E2NET** (2001-01, phone 02-3142-6886) + the mail-out ad (*"따로 팔지 않습니다"*, distribution from Jan 2001); E2넷 service history from Oct-1999 announcements (own server, 100 concurrent, Dispel rooms 4→8). **E2소프트 spelling sweep** (200-hit cap): brand "E2 소프트" vs legal (주)이투소프트; earliest print mention pushed to **PC챔프 1998-12** ("신생업체 아발론… 디스펠").
- **Photo forensics of the beta set** (all 8 images read visually; README rewritten): the patcher installs to `C:\Program Files\Dispel\Map\Multi\`; **v1.0 vs v1.3 title screens side by side**; the beta disc is **factory-printed-looking** while a separate hand-labelled green CD-R appears — media question 1.8c for Anakin; photos `_05`/`_08` = **our own mail-out edition running** (documentation win); `_07` unrelated. Fraps on the taskbar ⇒ a 2008 **video recording** of the beta may exist (ask).
- **Paper-trail OSINT queued** (manual §3b/4b): KIPRIS trademarks, GRAC rating records (an export-version entry = paper proof of the English build), KOMCA (composer 안용진), **corporate registry extracts (등기부등본)** for both companies, KOCCA grant archives (Dispel's 1999 대상 submission!). Domain check: `dispelgame.com`/`abalonstudio.com` = NXDOMAIN (beacon-domain option).
- Negatives: E2Net client binaries never archived (Samguk side clean); Common Crawl lacks the dead tistory blogs; 풍운 Online = announced (press 2000) then vanished — likely cancelled [KGMA].

## 2026-08-05 — deep dig #17: our own disc under the microscope + the last unnamed demo ids — ✅ two internal finds

- **Patch555 ≠ Patch565 — riddle SOLVED** [DISCS] [E2-PATCHES]: an MD5 diff over our Colosseum manifest shows **124/445 shared files differ** (all graphics/map data; every differing pair has equal sizes) while both executables are byte-identical; `Map\dun09.*` (3 files) exists only in Patch555. Then the smoking gun: base patches **1.31/1.41/1.42 each carry `Sprite\Ev_{Sky,Earth}555.spr` + `…565.spr`**, installer strings map the chosen one onto suffix-less `Inter\item_consumption\Ev_*.spr` — and all four variants are **MD5-identical to the CD's corresponding tree files**. With the engine's `.spr` format documented as RGB555 [GH-RESZY]: **"555"/"565" = RGB555 vs RGB565 pixel-format asset variants** *(format reading = inference; MD5 identities = fact)*. Full write-up in [`../found-media/dispel-colosseum.md`](../found-media/dispel-colosseum.md).
- **demo00020–22 identified** via the previously unparsed 2002-06-03 demo_list capture [E2-LIST-0206]: 태조왕건: 제국의 아침 체험판 (`Wang_Demo…`, 298 MB, **5,798 dl** — second-most-downloaded file of the system), its hotfix (792 KB) and a scenario-contest file (40 KB). Every demo id in E2Soft's system is now identified.
- **The full 7-point download curve extracted** [E2-LIST-CURVE]: all 15 unique demo_list captures fetched; 7 render counts. Dispel: **174 (2001-12) → 484 → 681 → 947 → 997 → 1,066 → 1,093 (2003-10)** — fastest uptake **Dec-2001→Feb-2002 (~140/mo)**, the exact window Excalibug's KR demo flooded the library (55 → 5,266); the demo stayed live ≥ 2 years. Same sweep mapped the whole `/kr/download/` URL space: **patch/movie/etc/utility/map listing pages and 28 per-file handler captures exist** — a movie-자료실 inventory (possible trailer *source files*) is minable → follow-up miner launched.
- **Movie/patch 자료실 swept end-to-end** [E2-DL-LISTS] [GMECA-LIB]: page-1 listings (2002) parsed — no Dispel rows (WW2 opening uploaded **2001-09-25, same day as the EN-demo batch**; WoM 1.15 as `mwef115p.exe` ≠ our LNK filename); page 2 of every listing (e2soft ×2 + Gamemeca dn_movie_list) **never archived**; all 31 paramless `_read` captures + 2003 Gamemeca handlers render empty; `ftp.gamemeca.com` (revealed movie-storage host, scheme `gamemovie/{gd-id}_{fname}`) has zero file captures. Net new leads: **`movie00006`** (oldest movie id, pre-2001-09-25, unidentified — the one candidate slot for a Dispel video) and the **gamemovie FTP path** added to the Zeus Media ask.

## 2026-08-05 — deep dig #18: new-vector day — Western portals, PL/CZ databases, side-browser round, domain fate — mixed

- **Side-browser round (executed by us, 2026-08-05):**
  - **GameFAQs — closed clean** [LOG]: *Dispel (2000)* has a page (`/pc/634413-dispel-2000`, modern data-only entry: dev Abalon Studio, pub E2 Soft, **release "Korea 2000" only — no Western SKU in their DB**); message board **empty**, no era posts (high game-id = added long after 2001). Independent confirmation that no Western retail ever existed.
  - **Gry-Online.pl mined** [GOL]: encyclopedia entry corroborates the PCWK covermount (4 maja 2001, "dodatek do jednego z pism"); **330 user ratings** = reachable PL base; **no files/demo hosted**; era forum thread 2004-02-10. → new §2 venue: post on GOL's RPG forum.
  - **DDG exact-phrase round** (browser, real results — the `html.` endpoint 403s our fetcher): `"Dispel_Eng_Demo"` **0 hits**, `"demo00013"` 1 false positive (a 2025 CN Python-exercise blog), `"Wang_Demo.exe" OR "mwef115p"` **0**, `디스펠 영문 데모` **0**. The zero-footprint conclusion re-verified with fresh signatures.
  - Blocked in the pane (policy): btdig, Naver, web.archive.org keyword search → stay in §3b manual list.
- **Method-fails logged honestly**: `html.duckduckgo.com` = challenge page to fetchers (all "0 results" from the scripted run are void); `oldgames.sk` search = JS stub to fetchers (control query "mafia" also 0); Google Books API = HTTP error without key. CZ/SK coverdisc-DB check therefore **stays open as a browser task**, not a negative.
- **e2soft.com domain fate** [LOG]: today **squatted — HugeDomains/NameBright resale** ("client transfer prohibited", reg-cycle 2005-05-28, expiry 2027); a WordPress interlude in 2018 (wp-json header in the 404 capture). Beacon on this name = broker prices; the $10 route stays `dispelgame.com`/`abalonstudio.com` (manual §5).
- **Western-channel sweep — ~~decisive~~ negative with one calibration** *(2026-12-24: only Blue's News was read by content then; for the others we had searched addresses, which are numbered. Their lists are read since, with the same result [RPGSITES-2612])* [LOG] [IA-SIBLINGS]: 3DGamers (`/games/dispel/` = no such dir), GamersHell, Avault, DemoNews, ed2k-era link sites (jigle/ShareReactor/FileMirrors; FileDonkey `search/dispel` = 302-only), the Western "Game Patches D" archive (Droiyan yes, **Dispel no**), and **Blue's News' full 1996→2026 archive: 30 "Dispel" hits, all the English verb, zero the game** — *calibration: "Droiyan" also scores 0 there, so Blue's ignored the KR-import scene generally*. FilePlanet/MegaGames domains too big for CDX regex (method limit), but IA's FilePlanet mirror collection has **0 dispel items**. GameFAQs: KR-only entry, empty board. **Conclusion hardened: the English demo was never distributed through any Western channel — e2soft.com member-downloads only ⇒ holders are Korean (+ the era's individual downloaders); outreach priority stays KR + co-travellers.**
- **Guessed fan-host battery — method works, hits were homonyms** [LOG]: of 17 era free-hosting name guesses, two existed. `dispel.wo.to` (2001-07→11) framed `paewangdispel.htm` (hanmir → a hananet user dir with a `/dispel/` folder) — **all 13 surviving page-captures fetched: "New Genesis World", a 4LEAF card-game guild whose webmaster's *nick* was 디스펠**; he abandoned the site Dec 2001. `dispel.com.ne.kr` (2001-05→2002-06): Netian shell frameset only, content frames never crawled. Both closed as false positives — but the technique (name-guessing on 2001 free hosts) is validated for future terms.
- **New co-traveller lane — EU coverdiscs** [IA-SIBLINGS]: a German **PC Games 10/98 coverdisc on IA carries a Droiyan demo** (channel proof), and **Droiyan 2 had Spanish retail 2002** ⇒ the batch's `Droiyan2EngD…` demo may sit on 2001–02 DE/ES/PL coverdisc dumps. **Phase 1 executed same night**: the IA search returned **306 result rows dated 2001-09→2002-06** (raw, incl. cross-page duplicates — **256 unique identifiers** after dedup, the figure used from dig #21 on); all metadata records (title+description+file list) grepped for batch signatures (dispel/droiyan/mirror war/SETUP_Eng/디스펠/거울전쟁/드로이얀) — **0 hits**. *Not a negative*: most items are bare .iso/.bin images whose descriptions don't list disc contents. **Phase 2 (queued, automatable)**: ISO path-table probes over HTTP Range (the dig-#3 PCGM method, ~12 MB/disc) — shortlist first (DE/PL/CZ/ES gaming-mag discs of the window, ~40–60 items, ~2 h), full 306 (~8–15 h) if the shortlist stays dry.

## 2026-08-05 — deep dig #19: the full press-coverage index + EU coverdisc phase 2 — ✅ major documentation win, ❌ no demo bytes

- **Complete magazine link-index built** [KGMA]: 5 디스펠-family queries over the whole KGMA corpus → 214 unique magazine-pages, curated (spell-name false positives excluded) into **[`press-coverage.md`](press-coverage.md)** — every known Dispel/Colosseum appearance in Korean print, 1998-12 → 2003, each with a viewer link. Headline new facts: **TGS 1999 press-dated** (PC게임매거진 1999-05 p.152 — "지난 4월", 한국관 booth, visitor praise) ⇒ exhibitions updated; **Apr-1999: two editions announced** (retail package + 온라인 전용 — the online one never shipped) ⇒ cut-content note; **윤진영's "디스펠 만들기" making-of column series** (2000-01→05) + a 1999-11 **photo day-feature** on him (studio interiors, shot 1999-10-02); **print-confirmed coverdisc patch carriers**: 게임파워 2000-09 (1.31), 넷파워 2000-07 ("최신 패치" — possibly a 1.2x we lack!) and 2000-09 (1.31) ⇒ corpus notes; **two more named-and-trailed devs**: 이용희 (prog lead, multi version, 2001-02) and 신동우 (실장 at E2Soft, 2002-05) ⇒ witnesses table; rating record 전체 이용가 Feb-2000 in print.
- **EU-coverdisc phase 2 executed** (non-PL shortlist, owner's call): 41 gaming-mag discs 2001-09→2002-06 (PC Action DE, Game.EXE RU, Mega Game RU, PC Gamer US/UK, Computer Games US, PC Zone UK…) — ISO path-table probes via [`iso_dir_probe`](../tools/iso_dir_probe.py): **0 batch signatures**; ~12 rate-limited probes retried; 4 items packed (.7z) = not range-readable (method limit). Combined with the Western-channel negative (dig #18): the EU-coverdisc lane is now **largely closed for the probed corpus** — remaining openings are the packed items and any dumps IA doesn't hold.

## 2026-08-05 — deep dig #20: the PCWK jubilee-team masthead — ✅ recovered (owner's request)

- **The Polish edition's editorial team recovered** [PCWK-MAST]: the era "Redakcja PCWK" page (`pcworld.pl/reklama/0334.html`), captured **2001-04-13** — three weeks before the jubilee covermount shipped — lists the full masthead (naczelny **Lech Zdanowicz**, z-ca Marcin Lejman, sekretarz Beata Brzeg-Wieluńska, **Paweł Brągoszewski = "PCWK Plus, oprogramowanie"** — the cover-disc section, + 9 more & 7 współpracownicy). Written into [`../docs/credits.md`](../docs/credits.md).
- **Convergence with our own disc** [DISCS]: the `Readme.doc` on PL CD1 carries **OLE author "Lech Zdanowicz"** — the editor-in-chief personally wrote the Dispel readme. Wikipedia PL confirms his tenure 1999–2006.
- Route notes: the jubilee **J/2001 disc set is NOT on IA** (the `pcwk_*` cover-disc collection holds the regular monthly A/B discs — 04/2001/B=#82, 05/2001/A=#83 — but no J-series), and **no 2001 PCWK magazine scans** exist on IA (texts = 1993 era only) — the paper masthead of the jubilee issue itself remains uncaptured; the site masthead above is the era-exact substitute. The IDG media-kit PDF (`PCWK-redakcyjne.pdf`, 2000) = ad rate card, no names.

## 2026-08-05 — deep dig #21: tistory recoveries, Vastian named, bot-wall round 2 — ✅ three real finds

- **`dispelrpg.tistory.com` partially recovered** [DISPELRPG-TISTORY]: the dead community blog had 3 posts; **post /4 recovered in full** — composer research tracing **안용진**: G.O.D. → 바이탈 디바이스: 여왕의 음모 → 패러렐 월드 벨리알 이야기 → **music director of Lineage 2** (vgmdb cross-ref) → new section in [`../docs/credits.md`](../docs/credits.md). Posts /2–/3 (root title suggests *"Dispel 1/1999 Preview"*) were **never captured** — a micro-loss inside the community itself. The 2025 mobile-API captures (post-list JSON) exist in CDX but don't replay yet — recheck in a few months.
- **Anakin's blog contextualized** [ANAKIN-BLOG]: Wayback holds series-adjacent posts (285/286/288, Dec-2008 captures) proving /284 belonged to a **same-day "오픈케이스" beta-CD photo series** (Empire Earth, Atrox, **Beneshion** — explaining photo `_07` — Dispel Multi, Navy Field, Warcraft 3; Mirror War Silver Woman days earlier) ⇒ **Anakin = KR beta-CD collector generally**; photo-set README and [`../lost-media/03-beta.md`](../lost-media/03-beta.md) updated.
- **E2Soft's 2002 3D online game NAMED: 바스티안 (Vastian Online)** [NP-VASTIAN] — the 넷파워 dev-series (2002-05→09) followed it monthly under dev chief 신동우 (closed beta planned 2002-07-15; graphics overhaul by 09); loops back to the **open-beta client already preserved on IA** [IA-VAST]. Lead closed same-day; remaining sliver = launch-vs-merger timing.
- **Watchlist quarterly run #2**: 1 alert — the ECTS booth-media CDX counter grew 3→8; investigation shows **no new bytes** (all 404), but a **second booth-photo path variant `event/ects/image/05/e2.jpg`** surfaced → added to the Zeus-ask path list; baseline updated.
- **Full-corpus coverdisc triage COMPLETE** [LOG]: the new resumable tool ([`../tools/ia_coverdisc_triage.py`](../tools/ia_coverdisc_triage.py), per-item checkpointing — the 5 transient fails were cleaned by a one-command resume) probed **all 256 IA coverdisc items of 2001-09→2002-06: 0 batch signatures** (241 clean / 14 packed / 1 no-image). The archived-coverdisc lane is now **decisively closed**; residue = 14 packed items + discs IA lacks.
- **Round 3 battery** [LOG] [GMECA-5646]: (a) **Gamemeca's LIVE era-article archive works** (`search.php?q=…&mode=all`; era gids resolve) — recovered the **Colosseum beta-start news (2001-01-22): beta CDs already mailed ≤01-22, E2Net beta service from 01-29** ⇒ precise dating written into [`../lost-media/03-beta.md`](../lost-media/03-beta.md) + master timeline; also live: the 2000-04-15 preview crediting 이상균 as production lead *(2026-12-23: an article of 1999 put online later — it knows one of four regions as finished [SHOWS-PEOPLE])*. (b) A **Gamemeca 숨은힌트 Dispel walkthrough section** (9 pages, `sumhint/…/dispel_*.htm`, 2003 captures) — same text family as the PC파워진 guide; recoverable, low priority. (c) **KGMA roster check**: `PC플레이어` and `게임정보` ARE in the corpus — their zero 디스펠 hits mean unscanned issues or no coverage (lead corrected). (d) **ftp.e2soft.com / ftp.abalonet.com / pds|file|download.e2soft.com: zero captures ever** (dead-ends). (e) **Redump PC dat grep** (no login needed, 13.8 MB): full verified **Droiyan (Germany) 12-track dump exists**; no Dispel entry. (f) Host-guess round 2: only modern homonyms.
- **COLOR_555/565 — closed as disc-documented fact** [DISCS]: reading our Colosseum CD's configs directly (drive F:) — `Dispel.lst` sections are literally **`[COLOR_555]` / `[COLOR_565]`** (the twin trees are color-mode variants by the installer's own naming; the RGB reading is no longer an inference) and `Initial.ini` gives **`PATCH_NAME=DISPEL MULTI,1.30`** (public Colosseum = Multi v1.30 ⇒ explains the title screen's "Version 1.3" vs the beta's 1.0). `DispelMulti.exe` strings: Winsock + "E2 Net" but **no hard-coded server host** — the E2NET endpoint stays unknown.
- **Vastian fate completed** [NP-VASTIAN]: follow-up 바스티안 sweep (100+ pages, 2002-06→2004-07) — 3차 closed beta 2002-08-10, **open beta 2002-12-02**, guilds 2003-05-31, PK 2003-06-25, **commercial service by early 2004 under 제우미디어** (service box lists Zeus as dev/publisher; free-trial switch 2004-01-12) ⇒ the game **survived the merger and launched**; based on the novel 《그림자의 왕—바스티안》 (방지나). Bonus sibling datapoint: a year-index notes **드로이얀 온라인 정식 서비스 2003-04**.
- **Bot-wall round 2 (method-fails, logged in [`dead-ends.md`](dead-ends.md))**: Bing HTML serves an empty results container to fetchers; Invidious public instances all error; grep.app still 403/429; Wayback `__wb/search/anchor` gated; **KGMA `image-search` POST = Cloudflare 403** and `image-text-search` JSON = 500 (format unknown) — the visual-similarity sweep needs a real-browser upload session (lead updated).

## 2026-08-05 — deep dig #22: real-Chrome round — KGMA image search closed as outage; Wayback keyword sweep pays out — ✅ new catalog title + Zeus-infra tie

- **KGMA visual-similarity search — honestly closed as a server-side outage** [LOG]: in the real-Chrome session the full flow finally ran (our Colosseum title screen uploaded as the reference image; the hidden validation "페이지 카테고리를 최소 1개 선택하세요" cleared via 전체 선택; both 전체/선택-영역 searches fired) — the backend still returns **"이미지 검색 중 오류가 발생했습니다"**, consistent with the API-side 500. Not an access problem ⇒ parked in [`leads.md`](leads.md); mention the bug to the KGMA curator on contact.
- **btdig + Naver: policy-blocked in the real browser too** — genuinely user-manual now [LOG].
- **Wayback keyword search (browser-only vector) — executed at last** [WB-KEYWORD]: sweeps `dispel`/`e2soft`/`droiyan`/`abalon` over the title/anchor index. **(a) `pinkpanther.e2soft.com`** — unknown 2003 E2Soft mini-site: **KR distribution of Wanadoo Edition's Pink Panther** (dev Etranges Libellules) ⇒ new [catalog](../docs/e2soft-catalog.md) row, E2Soft's only Western-title distribution on record; **its Feb-2005 captures serve Gamemeca's 자료실 under the e2soft.com hostname** ⇒ a hard post-merger infrastructure tie for the **Zeus estate ask** ([community](community.md)). **(b) Four era Polish fan sites** recorded and handed to the owner per the PL rule ([manual-tasks](manual-tasks.md)). **(c) Homonyms closed** ([dead-ends](dead-ends.md)): JP "dispel-dispel" music group; UK `dispel.net`; `dispel.ru`+`dispel.clan.su` = Russian Lineage-2 private server named "Dispel". `droiyan` = only the Droiyan-Online MMO ecosystem; `abalon` = only non-game firms.
- **Audit pass #2 folded in — 7 findings, all fixed** [LOG]: **P1's name redacted from two public files** (the one real problem — privacy policy now holds repo-wide); Vastian timeline row re-dated **2002-12-02** [NP-VASTIAN]; ECTS path variant added to the Zeus ask; ANAKIN-BLOG adjacent-posts corrected to **285/286/288** (no /287 capture — CDX-verified); `credits.lst` recounted from the disc: **131 lines**; dig numbering healed (#22→#21 + a dangling forward-ref). **Bonus find while verifying:** the demo00017 "55 dl" vs "uploaded 2001-12-27" tension resolved from raw captures — **Excalibug's demo id first went up 2001-11-30 as a 90 MB build (55 dl by 12-08) and was silently replaced 2001-12-27 by the 112 MB build under the same id** [E2-LIST-CURVE] ⇒ E2Soft re-used demo ids across file swaps (a calibration point for reading listing history — and a reminder that `demo00013`'s single listed date needn't be its only build).

## 2026-08-06 — deep dig #23: the developer's open directory + first-hand data forensics — ✅ two structural wins, several lanes closed

- **E2Soft's own Apache index read file-by-file** [E2-OPENDIR]: `/dispel/dispatch/` was served with directory listing on, and the Jan/Feb-2002 captures enumerate **exactly what sat on the developer's server** — `patch.zip` **445k / 2000-05-23 19:07**, `Patch122.zip` **446k / 05-24 12:39**, `Patch123.zip` **446k / 05-27 20:29**, `Patch131.exe` 601k. So the two lost KR patches (known till now only from Gamemeca's 자료실 + the HelleS page) were **also on e2soft.com, still there in 2002, and never crawled** — and the previously undated pre-1.31 `patch.zip` is now pinned to **one day before 1.22** ⇒ it is the 1.2x that 1.22 replaced. Patch matrix updated. Sibling indexes mapped (`/dispel/img/**`, `ns.` mirror). **Method note for the future: check for auto-indexes before assuming a file is undocumented.**
- **Download-system internals** [E2-OPENDIR]: each listing row links `move.html?dw[mode]=read&dw[id]=demo00013…` → **302** → `demo_read.html?…&file_url=`. The handler carried the **direct path in a `file_url` parameter** ⇒ a surviving 자료실 **database row** would give the demo's untruncated filename even without the binary — folded into the Zeus ask. Wayback never captured any parameterized `demo_read.html` (9 captures, none with `id=`) ⇒ the filename stays an inference; logged in [dead-ends](dead-ends.md). Origin stack: Apache 1.3.17 / PHP 4.0.6.
- **Subdomain census**: the 14k-row e2soft corpus holds exactly four era hosts — `www`, apex, `ns.`, `pinkpanther.` — plus **`abalon.e2soft.com`** (2001-08→2002-07), Abalon Studio's own Flash splash whose asset **`abalon.swf` has no capture** → new minor lost item in [04-trailers-press](../lost-media/04-trailers-press.md). No `demo.`/`down.`/`pds.` host ever existed.
- **First-hand forensics over every release we hold** [GAMEDATA] (~4.3 GB of images + the installed PL retail copy): the shipped data carries **Latin-script proper nouns**, in a **second romanization family** distinct from the marketing site's (Casra/Palchen/Gin Monen/Hak Milan/Hara Tume/Haren Galuc/Bandal Frondo) ⇒ keyword registry and the demo's identification vocabulary now list **both**; the PL scripts **keep the original Korean as comments**, proving localizations were made by editing the Korean source ⇒ an English build only needed the displayed text swapped *(inference)*; **`DAEMONLON` is absent from retail data**, confirming the cut kingdom from the files themselves; **`ADON` is likewise absent — the retail hero is player-named** (owner's correction, 2026-08-06) ⇒ corrected in README/game.md/keywords, and `ADON` inside a build now marks it **pre-release**; the UI is **sprite-based**, so a genuine English demo carries **English UI sprites** that exist in no other release — the fastest authenticity test and a reason the demo is not reconstructible. Bonus: `Dispel.exe` contains **`Cheat Enabled`** and the registry root `SOFTWARE\AbalonStudio\Dispel` (key present but empty on this machine — no E2NET endpoint).
- **`demo00013` was never file-swapped**: the row is byte-identical across all 7 listing snapshots (`Dispel_Eng_D…`, 349 MB, 2001/09/25) — unlike Excalibug's id, which changed build under the same number [E2-LIST-CURVE]. One build, one date.
- **Lanes closed** ([dead-ends](dead-ends.md)): the **coverdisc gap 2002-07→2004-06** incl. **51 Spanish discs around the March-2003 ES release** — 170 IA items probed, **0 hits** (both sides of the release window are now swept); **all Korean university/ISP/portal file archives are dead hosts** today with no Dispel path in Wayback; **Gamemeca has no autumn-2001 demo-release news** and E2Soft's notice pages have no captures in that window.
- **YouTube mining** [YT-MINE] (`yt-dlp`, metadata + comments): catalogued the KR/RU/PL video landscape and pulled two leads — a Korean viewer recalling **Dispel as a magazine 부록 CD** (unsupported by our KGMA sweep ⇒ new question for the KR community, [leads](leads.md)) and a Polish owner of a **working original + trailer disc** (PL lane → owner). Live owners and uploaders are now listed as contactable in [manual-tasks](manual-tasks.md), together with the KGMA-operator, National-Library-of-Korea, prototype-community, ES-localization-chain and "developers-as-holders" asks, plus the two **API keys** (Naver, Brave) that would unlock automated KR-web search for us.

## 2026-08-19 — dig #24: two-week recheck + the executable question — ✅ one correction that changes the target's shape

- **Watchlist run #3: 0 alerts.** No new Wayback captures of any watched artifact, IA item counts unchanged (dispel software 24, e2soft 1, uploader 186), hosts unchanged. Two weeks is short — the value is that the baselines still hold.
- **Owner's correction, verified — every language version is a SEPARATE BUILD** [GAMEDATA]: display strings are **hard-coded in `Dispel.exe`**. Confirmed first-hand: the PL retail binary carries `Czary zwykłe`, `Piekielne zaklęcia`, `Święte zaklęcia`, `Magia duchów`, spell labels `OGNISTA KULA`/`BŁYSKAWICA`/`WYROK`/`KLĄTWA`… and classes `Rycerz/Wojownik/Łucznik/Mag`; the RU binary carries `Архимаг`, `Берсеркер`. ⇒ **the English demo contains a unique executable that exists in no other release** — it cannot be reconstructed from anything we hold, which raises the artifact's value; and its English labels are now the **strongest authenticity test** for any candidate. *(This corrects the 2026-08-06 wording that an English build "needed only the data swapped".)*
- **What is language-neutral** (and therefore identifies a build as Dispel in any language) [GAMEDATA]: the sprite/path table (`inter\item_consumption\1_fireball.spr`, `4_healing.spr`, `6_cure.spr`, `9_judgement.spr`, `2_hellscream.spr`, `4_sylph.spr`…) and the internal symbols sitting beside the localized labels (`HEALING`, `CHAINLIGHTNING`, `FIREWALL`, `INVISIBILITY`, `JUDGMENT`, `TURNUNDEAD`, `RESURRECTION`, `DIVINEGRAB`, `GREATDARKORB`, `CIRCLEORB`, `ELECTRICFIELD`, `SALAMANDAR`, `EFREET`, `DIJINI`, `UNDINE`, `DRYAD`, `MELOW`, `GNOME`; skills `PICKPOCKET`/`LOCKPICK`/`HAGGLE`/`DISARMTRAP`/`DETECTTRAP`; stats `STRENGTH`/`CONSTITUTION`/`WISDOM`/`AGILITY`/`MORAL`). Verification recipe written into [01-english-demo](../lost-media/01-english-demo.md).
- **Cheat/debug phrases recovered from retail** → [game.md](../docs/game.md): `Cheat Enabled`, `Show me the monkey`, `Too cruel`, `Not enough blood`, `Pupil of archmage`, `Avatar comes`, `Turn off the light`. Independent of TCRF's notes; also useful to the reimplementation effort.
- **New vector tried and closed: live Gamemeca legacy storage** [dead-ends]. Since their live server still resolves 2001 *articles* (`view.php?gid=`), we probed whether the old 자료실 **files/handlers** survive too — `download/patch/patch/{gd-id}_…`, `download/demo/…`, `dn_patch_content.html?id=…` across `www/`, apex, `down.`, `pds.` hosts: **everything returns the modern site's HTML (catch-all 200)**. The legacy store is gone from the public web; Zeus-side backups stay a **human ask**, not a scrape.

## 2026-08-27/29 — dig #25: the Korean collector scene, in the open — ✅ best new venue since the project began

- **The collector's blog is live again** [ANAKIN-LIVE]: `anakin.tistory.com` answers directly today, and the whole January-2008 beta-CD series `/282`–`/293` is readable with images up to 1280 px. Titles enumerated; **`/287` (the post Wayback never captured) turns out to be 엠파이어 어스**, closing that gap harmlessly.
- **His Ruliweb write-up read in full** [RULIWEB-BETACD] — three things we did not have: (a) his Dispel holdings are **two retail CDs + the retail multi patch CD + the multi beta CD**; (b) **거울전쟁: 은의 여인 shipped a "멀티 트라이얼" CD *through game magazines*** — a same-circle precedent for Korean magazine distribution; (c) **월드워2: 포화속의 유럽 distributed a single-player demo that is now lost** and he has never found it, though he owns its beta CD ⇒ new sibling target in [e2soft-catalog](../docs/e2soft-catalog.md). He also names his channels: contracted **Wizard Soft** beta tester and **Hanbit Soft** monitor — official tester programmes are themselves a lane.
- **Two DCInside galleries surveyed — and both are wide open** [DC-GALLERIES]. 로스트 미디어 마이너 갤러리 runs on `수배`/`발굴` requests, has a live bounty culture, an **open 수배 for the 월드워2 demo (2026-08-04)** whose author says it came on a **magazine 부록CD**, and — decisively — **a PC파워진 2000-02 cover CD recovered and posted there in 2024**. 게임잡지 마이너 갤러리 is a community of people who photograph and catalogue their **magazine cover-disc collections**. **Neither contains a single Dispel thread.** Drafts written ([manual-tasks](manual-tasks.md), `private/outreach-drafts.md`).
- **The covermount question upgraded to the strongest open lead** [leads.md]: three independent testimonies (a viewer's memory of Dispel itself; the 거울전쟁 magazine trial CD; the 월드워2 demo on a 부록CD), plus PC챔프's own published debates about giving away **full retail games** on magazine discs (1999-09 p.409, 2002-09 p.330) [BIHON-XML].
- **An independent magazine index found and mined** [BIHON-XML]: machine-readable XML tables of contents for 게임챔프/게임파워, PC챔프/PC파워진 and 넷파워 (8,615 PC챔프 entries alone). **17 of the 18 direct Dispel entries it contains are already in our press index** ⇒ independent confirmation that [`press-coverage.md`](press-coverage.md) is essentially complete. It indexes articles only, so it cannot settle the covermount question — recorded as a method limit.
- **Method status this round** ([dead-ends](dead-ends.md)): Google in the owner's own Chrome works and re-confirms **zero** for `Dispel_Eng_Demo`/`demo00013`; **Naver turns out to be scriptable** through its server-rendered mobile endpoint but returns only spell-name noise for 디스펠; Bunjang zero; KOBAY needs a real session; archive.today CAPTCHAs; Reddit is 403/policy-blocked outside the owner's browser; **KGMA's image-search endpoints now 404** (feature withdrawn, not merely broken). Chrome-bridge note for future sessions: when the extension reports "not connected", call `list_connected_browsers` and `select_browser` — the binding, not the extension, is usually what is missing.
- **IA packed-coverdisc residue partially cleared**: Internet Archive's *View Archive* endpoint lists an archive's contents without downloading it — **6 of the 15 packed items now show full file trees (up to 2,715 entries) with 0 signature hits**; the remainder wrap a single disc image and still need a full download.

## 2026-08-29 — dig #26: the adversarial repo audit — ⚠ two of our headline negatives were overstated

An eight-slice audit of the whole repo, every finding then re-checked by a single verifier against the files and the live
sources: **80 raw findings → 50 confirmed**. What it changed:

- 🔴 **A privacy breach of our own making**, in a public git-tracked file. `tools/watchlist.py` held the preservationist's
  personal address, and the "fix" applied on 2026-08-19 — splitting it into concatenated string literals — left it fully
  readable *and* taught it to evade our own leak scanner, which is why the checker kept printing PROBLEMS: 0. Now: the query
  is read at runtime from git-ignored `private/watch-queries.txt` (or `$IA_UPLOADER_QUERY`) and the row self-skips when
  unset; `tools/integrity_check.py` joins `"a" + "b"` before matching so the trick cannot work again. ⚠ **The address is
  still in git history** (commit 566452e) — purging it means rewriting history, which is the owner's call.
- 🔴 **The coverdisc negative was a keyword sample, not the corpus.** Our triage query was
  `(coverdisc OR covercd OR "bonus-cd" OR "cover cd") AND mediatype:software`, which covered **256 of the 899 items** in IA's
  own `coverdiscs` collection for 2001-09→2002-06, and **170 of 2,128** for 2002-07→2004-06 — and Korean discs are not in
  that collection at all. Proof it leaks: **`PCPOWERZINE` — the PC파워진 2001-05 부록CD — sits on IA as a plain 637 MB ISO in
  `opensource_media`** and was never in either corpus. **The European/coverdisc lane is therefore reopened as *sampled*, not
  exhausted**, and the next run must iterate `collection:coverdiscs` plus Korean-language items.
  *(We probed `PCPOWERZINE` the same day by reading its directory tree over HTTP ranges: `AMATEUR / BANNER / DIRECTX /
  ED5_WIN / PATCH / UTIL`; its `PATCH` folder carries Baldur's Gate II KR, Zeus, MechWarrior 4 and others — **no Dispel**.)*
- 🔴 **A false discriminator in the identification criteria**: game.md implied that a build containing **NAHASHI** would be
  pre-release. NAHASHI is in the retail data (it is a town); only `DAEMONLON` and `ADON` are absent. Corrected — this is the
  kind of error that would make us reject a genuine find.
- **`demo00016` was swapped too** — listed 2001-09-28 as `setup.exe`, **98 MB**, then replaced in place under the same id by
  `wang_map edi...`, **153 MB**, by 2002-06. So id-reuse was routine at E2Soft, not an Excalibug one-off, and our earlier
  "demo00013 was never swapped, unlike Excalibug's id" understated the pattern.
- Other confirmed corrections applied: Redump **does** catalogue Dispel (the Spanish 2-CD set) — our dossier said it held
  none; "~484 downloads" restored to **1,093**; ECTS 2000 no longer listed as confirmed Dispel show history; the login-gate
  body is **182 bytes** (377 was the compressed CDX record); the 120-spell figure marked as the *design* total against the
  ~41 implemented; Vastian open beta re-dated 2002-12-02 in developers.md; `netpower_cd_2000_09` noted as already on IA;
  KOBAY's "0 results" downgraded to a method failure; TGS reference in CONTRIBUTING fixed to spring 1999.

**Method note:** the audit is worth repeating. Two of the three critical findings were errors *this project introduced while
tidying up* — an overstated negative and a privacy fix that made things worse — and neither was visible to the mechanical
checker.

## 2026-08-27 → 09-01 (deep dig #27) — multi-agent sweep, 11 lanes; integrated 2026-09-14 — ✅ major, ⚠ agent-sourced [SWEEP-2608]

- **Scope & status:** lanes KR web · KGMA · KR boards · IA · video · Wayback · markets · CN/TW · P2P · RU · ES/EU finished; wikis / paper-trail / preservation-scene / siblings / out-of-the-box and the sweep's own verifier + synthesis never ran. On 2026-09-14 we re-checked **18 of the cited pages by hand** (all present with the quoted strings), **downloaded and hashed one binary**, and **re-read one ISO**; everything else is marked agent-sourced in the registry.
- **Corrections to our own record:** (1) the "1.31 on 넷파워/게임파워 2000-09" carrier lines were cross-magazine ads for **PC파워진 2000-08**, whose disc guide gives `2번 CD\Patch\Patch131.exe` [KGMA] — this dissolves the 08-29 "print vs disc" contradiction; (2) RU release = **week of 9 July 2001**, licence direct from E2Soft, **no RU demo ever** [RUSSOBIT-NEWS]; (3) ES registry date **01-04-2003**, ISBN 978-84-9738-029-4 [ZETA-ISBN]; (4) Bahamut lists E2SOFT as 製作 and 光譜 as 代理 — our "conflation" note was a misread [BAHA]; (5) Excalibug was a Dinamic Multimedia (ES) game, so E2Soft's KR demo was an import *(inference)* [RUSSOBIT-NEWS].
- **New primary material:** Gamemeca's admin backend on pcchamp.com — six FTP storage directories, Oracle 8.0.6, one box with www.pcchamp.com, E2Soft/Gamemeca on one phone line, Dispel auctioned at 20–26k원 in Oct 2000, twelve Webalizer months proving www never served binaries [GMECA-ADMIN]; the DIFECA prize page (privacy-flagged) [GMECA-DIFECA-PRIZE]; **Russobit's original `patch101.exe` (10,578,625 B) secured with hashes** [RU-PATCH101]; a period RU review [KG-REVIEW]; 13 new KGMA pages incl. the CEO's "Colosseum = separate RPG in alpha" (2001-01 p.195), the multiplayer-only dungeon (2001-04 p.164), LYON MUSIC's founding (1999-08 p.167), the DIFECA video (2000-09 p.231) and mail-order sales (2000-06/08) [KGMA].
- **Artifacts & mirrors:** the 藏經閣 #247 ISO on IA with the TW build `2001C159.EXE` [IA-CANG-ISO]; `cnk-1999` RU WIM [IA-CNK]; Droiyan II ES Redump on IA (uploader discpreserver) [IA-SWEEP-2608]; Ruliweb board 4213 with 12 live screenshots + KR box-insert photos [RULIWEB-4213]; the `디스펠.zip` 1.06 GB DHT hash [P2P-2608].
- **People & doors:** Zeta Multimedia = documented recipient of the three-title English portfolio [ZETA-ISBN]; the abandonsocios thread alive to Nov 2025 (new boxed owner), ES/PL exe interchangeability, ES no-CD offset 0x1E18 [ABSOC-2]; a Ruliweb user claiming closed-beta-tester credit [RULIWEB-4213]; PTT korry (damaged TW CD2) [PTT-MEGA].
- **Negatives:** KGMA unchanged since 2026-04; 61 KR cover discs on IA clean; mirubackup1 dormant; IA `디스펠` = 0; Micromanía / Level / Score / PC Guru zero; no Colosseum footage anywhere; KOBAY/Bunjang/Danggeun zero, Joongna unreachable; dispelrpg.tistory 2025 captures still dead → [dead-ends](dead-ends.md).
- **Method notes:** the KGMA viewer gates non-browser clients with a human check; DCInside minor galleries serve `/mgallery/board/view/`; kdisk's Sphinx endpoint is open without login; several IA/host pages need a browser UA; meshok / eBay / todocoleccion are browser-only; the `1999-2006` IA item's discs are 2352-byte-sector images (use `tools/iso_dir_probe.py`).

## 2026-10-07 (dig #28) — delta check after three weeks; Korean markets; rating register — ❌ no demo/beta trace, ✅ new paper trail [DELTA-2610]

- **Method:** solo session, no multi-agent workflow (owner's standing instruction); repo watchlist + scripted IA/Wayback/KGMA/Redump/Ruten checks + the owner's Chrome for DCInside, YouTube, bilibili, Korean markets, namu.wiki and the rating register.
- **Demo / Colosseum beta:** no trace anywhere. `"Dispel_Eng_Demo"` on Google = one Tagalog WoW homonym. DCInside lost-media gallery: zero Dispel/E2Soft posts since September. No new IA item; no new Wayback capture on any watched host.
- **New:** (1) **GRAC rating register** — Dispel has **two** records of 2000-02-11 (2000-CR0036 12+, 2000-CR0037 all ages); E2Soft's full applicant list adds Darkstone, 녹정기2, 무지개요정 통통, 키리쿠 to the catalogue and files Excalibug as foreign (`FCR`) [GRAC-RATING]; (2) the English minisite's **five Photoshop files** recovered from Wayback and mirrored — `dispel.psd` shows the menu had no download item [E2-ENG]; (3) KGMA ⭑ snippets: E2Soft–Activision talks on Mirror War (2000-12 p.208), the Excalibug demo write-up (2001-11 p.187) [KGMA].
- **Markets** [MARKETS-2610]: KOBAY searched by session POST and **88 lots / 256 photos reviewed by eye** — no Dispel; 중고나라 reachable for the first time — siblings only; Ruten/eBay unchanged; Meshok auction closed.
- **Corrections:** the Colosseum v1.3 CD is the **public mail-out** edition — sent free to registered owners, never sold — not a "retail" product (owner, 2026-10-07); wording fixed across the repo. The "zero Colosseum footage" negative now notes Fureksu's 2026-09-04 title-screen clip (owner: nothing new).
- **Method failures:** Reddit refused by the Chrome extension; Naver mobile now 403 to scripts; Gamemeca's scan viewer froze the browser while RAM was at 0.7 GB, so the ⭑ KGMA pages are **still unverified by eye**; large portal domains timed out in CDX.

## 2026-10-07 (dig #29) — eleven follow-up points; English text recovered from the TW and ES data — ✅ new evidence, ❌ still no demo bytes [STOREDB-EN]

- **Method:** solo, no multi-agent workflow; downloads and extractions only in the git-ignored scratch folder; the owner's disc images read-only. Our own readers for ISO/MDF/MDX/CloneCD images and our own Wise/Inno unpackers (7-Zip opens neither).
- **English text existed and went to licensees** [STOREDB-EN]: the Taiwanese and Spanish `STORE.DB` were translated over the **same English file** (0 conflicts where both survive); 105 English shop and inn lines merged into [`../found-media/recovered/store-db-english-remnants.tsv`](../found-media/recovered/store-db-english-remnants.tsv). Korean, Polish, Russian and Colosseum copies: no English (PL and RU were translated from Korean).
- **Owner's discs** [DISCS]: "DISPEL COLOSSEUM SINGLE EDITION" found on the PL CD1 installer background (a bitmap — text search had missed it); `Credit.avi` (identical on the KR/TW/PL second discs) ends with a 36-name "Beta Testing" roll (names → private notes); the Colosseum disc holds the multiplayer-only maps; RU 1.01 and KR 1.31/1.41/1.42 byte-identical to the official copies.
- **藏經閣 #247** [IA-CANG-ISO]: downloaded (808 MB) and unpacked — the retail TW install with an 8-byte no-CD patch; not a separate build.
- **Spanish portable** [IA-ES]: CloneCD images of both CDs (CD1 = Redump size, different MD5) + an installed copy; installer built 2002-08-16.
- **KGMA** [KGMA]: all ⭑ pages read on the IA `gamechamp` scans (16 issue zips) — all hold; 1999-05 p.139 and 2003-11 p.148 reworded; new detail on Colosseum (an online RPG; up to 8 players) and on Mirror War's export partners.
- **Paper trail:** etnews 2001-03-23 names the Polish (IDG) and Greek (벤더스인터액티브) licences [ETNEWS-2001]; Acclaim's 27 SEC filings 2000–02 — nothing [SEC-ACCLAIM]; US trademarks — nothing, WIPO bot-gated [TM-2610].
- **Servers:** E2Soft non-page files (16 FTP logs, `/html2/` staging of 2001-09-18/19, a leaked board table definition) — no demo filename [E2-NONPAGE]; the rest of Gamemeca's admin backend — no demo row [GMECA-ADMIN].
- **GRAC, slow re-try** [GRAC-RATING]: 거울전쟁 (applicant L&K Logic Korea, 2000-06-16), 드로이얀2 (applicant KRG소프트 — **rated twice on 2000-01-21, 12+ and all ages, the same pattern as Dispel**), 삼국통일 (no record). The site stopped answering after four searches again, so the Latin title `Dispel` is still untested.
- **Not done:** KIPRIS and WIPO trademark searches (manual-tasks §4b); `Dispel` in Latin script on GRAC.

## 2026-10-08 (dig #30) — the English layer is the whole database; discs catalogued; registers and magazine discs closed — ✅ new evidence, ❌ still no demo bytes [STOREDB-EN]

- **English data** [STOREDB-EN]: the Spanish install read in full from the portable's qcow2/FAT32 image; a three-layer byte comparison (owner's April-2000 KR retail install / TW / ES) finds English leftovers in **33 fixed-record data files** — 564 fragments beyond the 105 shop lines ([`../found-media/recovered/english-data-remnants.tsv`](../found-media/recovered/english-data-remnants.tsv)). Dialogue files are plain text rewritten whole (not testable). The TW and ES executables hold no English of their own.
- **Localisers** [IA-ES]: the Spanish CD2 has Zeta's own `Credit.avi` (project supervisor, editorial team incl. the translator, Global's voice cast); the Spanish install ships the Colosseum-era `credits.lst`. Nothing names the TW localisers.
- **Discs** [DISCS] [REDUMP]: whole-image hashes and per-file manifests for every image ([`../found-media/manifests/images.tsv`](../found-media/manifests/images.tsv)); one harmless bad EDC field on KR CD2. ES CD2 data track = Redump; ES audio and CD1 differ. Our RU disc is the July-2001 first pressing — not in Redump, nor are KR/TW/PL/Colosseum.
- **Magazines** [KGMA]: PC파워진 cover discs 2001-10 → 2002-02 — no Dispel, no English demo; E2Soft's Korean Excalibug trial on the 2001-12 disc.
- **Publishers' sites** [ZETA-WEB]: Zeta's archived games list carries Dispel (2004–05) but no product sheet or demo; 光譜資訊's domain not found.
- **Registers**: KIPRIS — no Dispel/Colosseum/Abalon mark; E2Soft filed GameMeca, E2NET, Vastian [TM-2610]; GRAC — no Latin-titled record [GRAC-RATING]; Greek licensee still unidentified [ETNEWS-2001].

## 2026-10-08 (dig #31) — the English layer dated; PL/RU, art and build paths checked — ✅ date window, ❌ no new demo trace [STOREDB-EN]

- **Dating:** TW/ES data follow patch 1.31+ wherever 1.0 and 1.31 differ, and their zero-padded string fields (1.0 pads with `0xCC`) carry the English layer ⇒ English data made from 1.31-era data (June 2000+), the window of the English master reported delivered to Acclaim in July 2000 [KGMA]. TW sits on pre-Colosseum data, ES on Colosseum-era data; same English layer in both.
- **PL / RU:** no English layer (45 Polish coincidences, 0 Russian). **Art:** nothing English shared by TW and ES. **Executables:** no build paths; link dates recorded.
- **Concordance:** [`../found-media/recovered/english-data-concordance.tsv`](../found-media/recovered/english-data-concordance.tsv) — 769 fragments with the KR/PL/ES/TW strings of the same field.
- **Watchlist:** two Zeta rows added (product sheets; files named after E2Soft games) [ZETA-WEB].

## 2026-10-08 (dig #32) — the Western side and the Taiwanese publisher — ❌ no Acclaim trace, ✅ T-Time site found [TTIME-WEB]

- **Acclaim** [ACCLAIM-REGIONAL]: eleven regional/community domains — no Dispel URL; 331 pages of 2000–02 read, nothing.
- **Magazine OCR** [IA-FTS-2610]: archive.org full-text search finds E2Soft's Western PR for *World War II: Europe in Gunfire* (PC Player DE 2000-11, PC Powerplay AU 2001-03, 576 Kbyte HU), the RU and PL releases — never Dispel with Acclaim.
- **Usenet** [USENET-PC]: six `comp.sys.ibm.pc.games.*` groups, ~987k messages — nothing.
- **Taiwan** [TTIME-WEB]: the publisher is **T-Time** (`www.ttime.com.tw`, domain printed in Soft World #150); its 神鬼戰將 page of 2001-08-25 (planned 08-15, NT$780) and 36 images recovered to `assets/ttime-tw/`; one screenshot has an English E2Soft caption; no demo or patch.
- **Corporate** [DAUM-2000]: Daum's 2000-03-17 alliance with E2Soft (₩800m stake; E2Soft held the magazines' online content).
- **Open web** [WEB-2610]: recovered English lines, Japan, 유병현, résumés, the Spanish translator — nothing.
- **Watchlist:** T-Time `/dis/` row added (36 files).

## 2026-10-08 (dig #33) — official papers, scene DBs, Acclaim press media, RU/ES/TW/CN, courts — ❌ no demo trace

- **Korea Game White Papers 2001–03** [KOCCA-WP]: Dispel only in the 1999 grant list; no export tables naming E2Soft or Acclaim.
- **Scene DBs** [SCENE-DB]: only `Dispel.PL-PPTCLASSiCS` (2012).
- **Acclaim press media** [ACCLAIM-DISCS]: the E3 2000 product disc (read over HTTP ranges), the Aug-2001 asset disc, the 2002 UK booklet and the E3 2002 kit — no Dispel.
- **T-Time** [TTIME-WEB]: 86 news/support pages; Dispel listed for August 2001; no trial version.
- **Russia** [IA-FTS-2610]: a Mega Game 2001-09 review; AG.ru has patch 1.01 and screenshots only.
- **Elsewhere** [WEB-2610]: Korean press on the deal's fate, Spanish portals, TW/CN trial searches, CourtListener — nothing; DuckDuckGo (bot challenge) and Daum (dynamic results) are method limits.

## 2026-10-08 (dig #34) — ECTS 2001, E2Soft's Western PR, co-traveller footprints, eSofnet, Dream Enterprise — ❌ no demo trace

- **ECTS 2001** [ECTS-2001]: exhibitor directory (KGPC stand G505), the 27-firm Korean list (전자신문 2001-08-30), Micromanía #81 and PC Zone #108/#109 — **E2Soft did not exhibit**; Mirror War was shown by eSofnet and a Droiyan title by the KGPC, three weeks before the 2001-09-25 upload. The same clipping archive confirms E2Soft's own booth at ECTS 2000 and shows that the E3 2000 pre-show lists do not name E2Soft.
- **Western PR** [IA-FTS-2610]: PC Fun (ES) 2000-11 adds a fourth country of E2Soft's WWII PR; no Dispel anywhere.
- **Co-travellers** [IA-FTS-2610] [WEB-2610]: no English Mirror War or Droiyan 2 demo on any OCR'd Western cover disc; Mirror War reached Germany only as eSofnet's *Mirror War Advanced* (2002); GameSpot has no pages; MobyGames is behind Cloudflare (stopped).
- **eSofnet's site** [ESOFNET-WEB]: about 85,000 URLs; Mirror War's sequel (*Advanced: Silver Woman*, 2001-12-14) was eSofnet's — Anakin's *은의 여인* beta CD is therefore an eSofnet disc; no English demos.
- **Dream Enterprise's site** [DREAM-WEB]: company history, an E3 2001 beta for foreign companies, a July 2001 closed beta with mailed CDs, and a download folder (`ects.zip`, `WW2play.zip` …) that was never archived; no Dispel, no E2Soft.

## 2026-10-21 (dig #35) — spaced CJK OCR, E3 2001, Daum via Chrome, L&K's 2001 boards — ❌ no demo trace

- **Method gap closed** [CJK-OCR]: IA's Chinese and Korean OCR spaces out characters; spaced queries find Soft World 2001 (#148 preview p.166, T-Time ads, #150 blurb with `www.e2soft.com`), a CFAN 2000 preview of *Dispel 封魔志* and a CALTA catalogue line for a mainland repack — no trial on any disc.
- **Shows** [ECTS-2001]: E2Soft absent from E3 2001 too — no show presence in 2001.
- **Daum via Chrome** [DAUM-CHROME]: works (results render once the tab is painted); the PC파워진 readers' cafe 파사모 needs a login → manual task; no English-demo trace.
- **Method limits** [WEB-2610]: filtered CDX scans of 24 large Korean portals and of Activision's site refused; the KGPC 2003 directory is image-only.
- **L&K Logic Korea's 2001 boards** [LNK-MW]: about 730 of 1,670 posts read — players used the Korean demo, asked about English unit names in screenshots, met Taiwanese players; no Dispel.
- **DemoLand** [DEMOLAND] (found via the Game Best directory the L&K players recommended): 215 game pages of Sep 2001 – Feb 2002 and the news of Jun–Dec 2001 — **no Dispel or E2Soft English demo**, though 150–235 MB Korean demos (Ragnarok, Magna Carta, the 은의 여인 open beta) were carried; the Spanish Excalibug demo was there in March 2001.
- **Game Best** [GAMEBEST]: its 2001 demo database lists the batch's **Korean Mirror War demo on 2001-09-26, one day after the upload** — the first third-party mirror of the batch found; no Dispel among 55 captured entries of Sep–Dec 2001 (17 uncaptured). 게임세상 and three smaller sites: nothing. The later database (894 pages, incl. 144 entries of Sep 2001 – Mar 2002) adds E2Soft's Taejo Wanggun trial (mirrored the day it appeared, 2002-04-12) and the Vastian open beta — and still no Dispel: **Korean portals mirrored E2Soft's Korean demos, not the English batch.**
- **Softpedia** [WEB-2610]: no Dispel; calibration — the English E3 2001 *Arcturus* demo survives there (Wizardsoft was at E3 2001, E2Soft was not).
- **IA** [IA-COVERDISCS]: a new *Gamepia Demo CD Archive* item (2025) whose uploader seems to hold a near-complete Gamepia run (→ private P12).

## 2026-10-23 (dig #36) — delta check; Korean bulk lots by photo; IA disc images file by file — ❌ no Dispel

- **Delta since 2026-10-08** (IA new items, Wayback captures of nine domains, KGMA, Redump, Anakin's RSS, the Ruliweb board, old-games.ru, wikis): nothing new on the demo or the Colosseum beta. The "new" October dates on old-games.ru's Dispel page are the site's sidebar, not comments.
- **Markets** [MARKETS-2623]: the owner's idea — Dispel hiding in a "box of old CDs" — checked by eye: **66 unlabelled lots, about 280 photos** on 번개장터, 당근, 중고나라 and KOBAY (≈200 discs in one 중고나라 spread alone). No Dispel, Colosseum or E2Soft disc. Listings name only siblings: Mirror War (incl. the 게임피아 cover CD of *어드밴스드 은의 여인*), Droiyan (incl. a sealed PC파워진 cover CD), Taejo Wanggun.
- **Methods**: KOBAY needs its whole search form; 중고나라's search pages are readable by script; 당근 and 번개장터 by their JSON (see [`marketplaces.md`](marketplaces.md)).
- **Internet Archive, file by file** [IA-FULLLIST]: the old cover-disc triage read only folder names, skipped packed items and never saw the 5,380 undated `coverdiscs` items. IA's server-side listing (`/download/<item>/<file>/`) gives every path, size and date inside an ISO / ZIP / RAR / 7Z; raw .bin / .mdf images were walked through their whole ISO9660 / Joliet tree over HTTP Range. **Final, after closing three gaps the same day (images beyond the first 3–4 per item; IA listings that failed silently; main .bin images hidden behind a listable companion zip): 6,280 items, 11,604 disc images / archives — no Dispel, Droiyan 2 or Mirror War file by name or by size.** Only ExcaliBug (Dinamic's own demo on *Mega Game* №10/2001) and Abalone homonyms. New tools: [`../tools/ia_listing_triage.py`](../tools/ia_listing_triage.py), [`../tools/iso_tree_walk.py`](../tools/iso_tree_walk.py).
- **FTP mirrors and prototypes** [FTP-HP-2623]: SUNET (games, pc), FUNET, games.mirrors.tds.net, Blueyonder gamefiles and gamers.org on IA read through their content lists — no Dispel or E2Soft path (their 2012–14 snapshots no longer held 2001 demos); the Archive Team FilePlanet save is access-restricted (→ manual task); Hidden Palace wiki = 0 for every title.

## 2026-11-06 (dig #37) — delta, markets, FTP search, NLK / 하우PC, VGHF E3 materials — ❌ no Dispel

- **Delta** [DELTA-2611]: nothing new on the demo; PCFSite's Spanish uploads (Micromanía / PC Mania cover CDs) read file by file — clean.
- **Markets** [MARKETS-2611]: ≈1,800 new listings; 69 unlabelled lots checked by photo — no Dispel; a sealed 거울전쟁 Advanced on KOBAY.
- **FTP** [FTP-KR-2611]: 21 era Korean FTP / PDS hosts, Chollian's game PDS (a Droiyan 2 room existed; captures are error stubs), mmnt.ru, old FTP search engines, the game / download sub-domains of 35 portal and ISP hosts (CDX 2000–2004) — nothing. **All 2,388 FTP-server dumps on the Internet Archive** [FTP-IA-2611] read for file names (705 content lists, 3,666 archive listings) — no batch file, no 2001 file of the demo's size; homonyms only.
- **New lane** [NLK-HOWPC]: the general PC monthly **하우PC** reviewed Dispel and followed E2Soft; its 2001 CDs carried demos; its Sept 2001 – Feb 2002 discs are archived nowhere.
- **VGHF** [VGHF-E3]: E3 1999 and 2000 exhibitor directories and the E3 2000 media kit — no E2Soft / Abalon / Dispel entry; Dispel was shown inside the Korean government pavilion. GamePro's press-CD collection is catalogued only to 1999 (2000–04 discs pending). **Press kits / media discs on IA** [PRESS-IA-2611]: 647 items, 659 images read file by file — Acclaim's E3 1999 and E3 2000 discs now read in full — no batch file; the two `.7z` *Play* Europe discs of Sep 2001 – Feb 2002 were downloaded and read — Sony PS2 press discs, no PC content.
- **KGPC site, 2000–2002 in full** [KGPC-2611]: 2,610 pages — Abalon began as **BYBIT Entertainment** (1998-02); E2Soft and Zeus Media shared CEO 서인석 from 1999; no demo or export page.
- **Chinese-language discs on IA** [ZH-IA-2611]: 105 items, 860 images (all 699 藏經閣 images) read file by file, and every 藏經閣 disc index read for its code → title list (2,062 codes) — only the known Taiwanese repack; no demo.

## 2026-11-14 (dig #38) — Reddit archive, other web archives, Naver, 하나포스, Gamemeca 2003–11 — ❌ no Dispel demo, ✅ a witness to it on a magazine CD [REDDIT-AS-2611]

- **Reddit** [REDDIT-AS-2611]: the Arctic Shift archive answers scripts, so Reddit is readable again — r/DispelRPG in full (31 posts, 2022–2026): no demo, no beta thread. Five larger subreddits (r/lostmedia, r/abandonware, r/tipofmyjoystick, r/retrogaming, r/koreangames) searched for *dispel*: the game turns up only as the answer in r/tipofmyjoystick “what was this game?” threads (23 comments, 2017–2026). The answers never mention a demo, but **the 11 threads behind them, read in full, include one from 2021, solved as Dispel, whose asker had played its demo from a gaming-magazine CD**, in a language they took for Russian or English (magazine and country unnamed) — new lead in [leads](leads.md). About 14 % of the span timed out at first; a second pass in shorter windows left only seven post-search stretches (≈0.3 %) unread.
- **Other web archives** [WEBARCH-ALT-2611]: only arquivo.pt answers — no E2Soft / Abalon capture, Gamemeca only from 2008 on and without the 자료실; Library of Congress, Stanford and perma.cc refuse scripts; Common Crawl's 2008–09 index timed out. Re-tried the same day, Common Crawl answered: `e2soft.com` only as a 2012 parking page, and Gamemeca’s 2008 자료실 front pages (635 demos, 24,364 user uploads).
- **Naver** [NAVER-M-2611]: the mobile search answers scripts again — 45 tight queries × 5 tabs (blogs, cafés, 지식iN, web, news), all time and 2000–05: no English demo, no Colosseum or beta holder; but 지식iN shows where players got demos in 2004–07 (하나포스, 심파일) and one player who **downloaded the English Mirror War demo** in 2004.
- **하나포스 자료실** [HANAFOS-PDS-2611]: followed the 지식iN pointer — the RPG and strategy categories read in full from the Wayback (1,871 titles): E2Soft’s **Korean** Mirror War demo mirrored two days after the batch under E2Soft’s own storage name `demo00014_MirrorWarDemo.exe`; no English batch demo and no Dispel file at all.
- **Gamemeca 자료실, 2003–2011** [GMECA-LIB2-2611]: the 2003 demo list carries the library from its first entry (2000-06-03) — no Dispel or English batch demo, and no demo at all added in the batch’s week (#323 2001-09-22 → #324 2001-10-08); 고전게임 user uploads (≈10 % seen) — nothing.

## 2026-11-25 (dig #39) — markets (Korean and abroad), delta, search engines other than Google — ❌ no demo, Colosseum or beta on offer

- **Markets** [MARKETS-2611B]: 번개장터, 당근, 중고나라, KOBAY, 옥션, G마켓 and eBay / Mercari — no Dispel, Colosseum or beta disc; ≈3,000 listings and lots read, new bulk lots checked by photo. On offer inside the batch window: the PC파워진 2001-12 cover CD (KOBAY, ends 11-29; its guide lists no Dispel item) and PC플레이어 2002-02 / 2002-03 with their CDs (중고나라).
- **Delta** [DELTA-2611B]: IA, Wayback, KGMA, Redump, Anakin's blog, Ruliweb, old-games.ru, Reddit — nothing new. GitHub: four new Wayback-based restorations of the E2Soft, T-Time and early Abalon pages — no demo link.
- **Search engines** [DELTA-2611B]: Bing, DuckDuckGo, Brave, Daum — only known pages, our own repository and homonyms (two modern Steam games named *Dispel*). Yandex, after the owner solved its CAPTCHA — download pages of the full game, a Russian fix pack, a VK post sharing the game, no demo; Lost Media Wiki — no Dispel article; Mojeek (403) not used.

## 2026-11-25 (dig #40) — trade shows 1998–2002, Acclaim and E2Soft at shows — ✅ ECTS 1999 and SICAF '99 found

- **Magazine archive** [SHOWS-9901]: Abalon showed Dispel at **ECTS 1999** in the Game Promotion Center's joint booth (PC파워진 1999-10 p.242) and at **SICAF '99** in Seoul with public play sessions (넷파워 1999-10 p.51); TGS spring 1999 re-confirmed. Nothing for Milia 1999–2002, TGS autumn 1999–2001, E3 / ECTS 2002.
- **Internet Archive** [SHOWS-IA-2611]: the centre's *Game Infinity* press CD on IA is the **ECTS 2000** one (no Abalon / E2Soft); TGS directories 1999–2000 — nothing; full-text search — E2Soft at ECTS 2000 with its WWII game (*Soft World*, *PC Player*); Acclaim's 1999 and 2000 catalogues — no Dispel.
- **ECTS 2000 and people** [SHOWS-PEOPLE]: the centre's 2000 booth (12 firms; its director 김동현 interviewed); E2Soft's own booth shared with Dream Enterprise, whose CEO 이상균 (born 1971) is most likely Abalon's former planner of the same name and age; a printed photo of the booth (PC파워진 2000-10 p.249).
- **New leads** — the centre's **ECTS 1999 press CD**, and **이상균** ([leads](leads.md)); unreachable sources now tracked in [blocked-access](blocked-access.md).

## 2026-11-25 (dig #41) — Russian and Lithuanian magazine discs, the ECTS 2001 discs of a UK collector — ❌ no Dispel

- **Russian and Lithuanian magazine discs on IA, read file by file** [RU-DISCS-2611]: 128 items (168 images, 197,391 paths) of 2001–2004 — Game.EXE, Igromania, Mega Game, Хакер, Страна Игр, Навигатор Игрового Мира, Мир ПК, PC Игры, *Žaidimų Šalis*, *PC Klubas*, *Kompiuterija* — that the 2026-10-23 sweep did not cover: no Dispel file, no batch demo, no file of the demo's size; homonyms only (*ExcaliBug*, *NetAbalone*, *Worms Forts*). IA's runs are thin in the witness's 2002–2004 window. The two Lithuanian uploaders' other 81 items of 2001–2004 (56 images): no Dispel either.
- **The Retro LAN club** says it has every Igromania disc (and Страна Игр, Навигатор) to 2009; its public disk has the magazine scans only [RU-DISCS-2611].
- **The UK collector's Korean discs** (*Wizard Soft 2001*, *HelbreatH 2001*) are from the ECTS 2001 pavilion, not 1999 — no Dispel [SHOWS-IA-2611].

## 2026-11-25 (dig #42) — repository review: the site relaunch re-dates the demo; release date, E3 1999 roster, patch 1.40 — ✅ four corrections

- **The listing date re-read** [E2-RELAUNCH]: E2Soft reopened its site on 2001-09-24 and filled the new library on 09-25 with files it already had (old demos carry the same date); the first site had offered patches only. The English demo predates September 2001; its window is mid-2000 → 2001-09.
- **Korean release** [KR-RELEASE]: on sale between 2000-04-26 and 05-03 ("recently released" in the press of 05-03).
- **E3 1999** [SHOWS-E3-1999]: the Korean joint booth's roster, read on the scans before and after the show, does not name Abalon — the "inside the pavilion" inference is withdrawn.
- **Patch 1.40** [PATCH140]: real address `/patch/dispel/Patch140.exe`, 556 KB, bug fixes and fast walk, listed 2001-03-30; never captured.
- **Igromania 2001-10 → 2004-12** [RU-DISCS-2611]: contents, disc section and alphabetical game index of all 39 issues read by OCR (468 pages) — no Dispel, Чернокнижник or E2Soft title.
- **KOTRA reports 2000–2003** [KOTRA-2611]: no Dispel licensee or Greek name.
- **Consistency fixes**: show lists, the "Lord of Darkness" note, the beta dossier's two stale items, timeline order, legend of the ⭑ pages.

## 2026-11-25 (dig #43) — PC World Komputer cover CDs, TGS directories, Central Europe — ✅ IDG's `dispel.avi` located

- **PC World Komputer CDs 06/2000 → 12/2001 on IA** [PCWK-DISCS-2611]: the May 2001 discs carry IDG's "coming soon" show with **`dispel.avi` (43,984,978 B — the exact size of the lost file)** and 25 slides; 06/2001/A carries a Polish "Service Patch 1", 8WA/2001 patch 1.43; the jubilee set had four discs. No Dispel demo on any disc.
- **Tokyo Game Show directories** [SHOWS-IA-2611]: spring 2000 — the Korean booth's ten exhibitors, no Abalon or E2Soft; autumn 1999 — no Abalon among the legible names.
- **Central and Eastern European discs** [RU-DISCS-2611]: 250 items, no Dispel.
- **E2Soft's first board** (`www.e2soft.com/e2board`, 1,338 archived posts, 1999-12 → 2002-02) [E2-BOARDS]: a 삼국통일 community; Dispel in three passing mentions; no demo, beta, Colosseum or export talk.
- **DemoLand's first year** [DEMOLAND]: all 1,959 captured game pages of 2000-09-29 → 2001-09 — no Dispel, no E2Soft English demo; other Korean export demos were there.
- **Gamemeca's news, 2000-12-23 → 2001-09-27** [GMECA-NEWS-2611]: 3,309 items read one by one — Dispel only in the two Colosseum notices and a server-company profile; the portal never announced the English demos or the new library.
- **IA cover discs of 2000-05 → 2001-08** [IA-COVER-0008]: 2,217 items, 3,158 disc images, 4.9 million paths — no demo of the batch; homonyms only, and one unopened picture on a French *Joystick* disc. UDF-only images, which the tools could not read before, now have a reader.
- **Running:** the wider IA sweep (bootlegs, demo collections, regional software; about 11,000 items) and the second pass over images without an ISO 9660 volume.

## 2026-11-25 (dig #44) — the dailies' own archives — ✅ fourteen dated facts, ❌ no English demo

- **전자신문, read in full for every name variant** [ETNEWS-ARCH] (site search; 7 + 57 + 43 + 23 + 25 articles): the **earliest press record of Dispel (1998-11-16: "first version" finished)**; the grant's exact tiers (1999-03-31, ₩30 million); **the take-over dated 2000-05-04**; Dispel entered for the May 2000 Game of the Month; E3 1999 arithmetic — 16 + 한빛소프트 = all 17 Korean exhibitors, so **Abalon did not exhibit**; E3 2000 — E2Soft neither in the pavilion nor among the four own booths; ECTS 2000 — the bunker stand, and export talks widening to Poland, Russia, China and Taiwan; E2네트 founded as a company 2000-12; a second "Colosseum", an online game, begun by February 2001; Mirage of Poland buying Droiyan in 1998. **No article links E2Soft or Dispel with Acclaim.**
- **매일경제, 한국경제, 조선일보, 동아일보, 경향신문** [DAILIES-2611]: E2Soft's investor writes that the **Acclaim contract was signed at E3 2000** (매일경제 2000-08-29); Dispel **ninth in the weekly sales chart**, 4th week of May 2000; the investor's ₩500 million; a Japanese joint venture by August 2000; a company 이투아이 registered in October 2000 under the name of Abalon's founder.
- **Nothing in any daily about an English version, an export demo or a release abroad** beyond the Polish and Greek licences already known [ETNEWS-2001].
- **The disclosure register (DART)** [DART-ZEUS]: Zeus Media's audit reports for 2004 and 2005 date the absorption of E2Soft to **2003-12-08** and book E2Soft's equipment and "game development software" as assets taken over. E2Soft itself never filed.

## 2026-11-25 (dig #45) — IDG's promo show secured — ✅ `dispel.avi` recovered

- **Downloaded with the owner's consent** [PCWK-DISCS-2611]: the 28 files of IDG's "coming soon" show from *PC World Komputer* 5A/2001 (55 MB), hashed; the 5B/2001 pressing hashed for comparison — 27 of 28 files identical. `dispel.avi` (43,984,978 B) is IDG's own 2-minute Polish teaser. The slides hold the **first picture of the Korean big box**, photographs of the Korean discs, a **"DISPEL PLAYGUIDE" map of DMAN** in English lettering, the announced date of the jubilee issue (23 April 2001), and screens of a build with English interface art. The launcher expects a second video, `prolog.avi`, which is on neither disc.
- **The *Joystick* picture** [IA-COVER-0008]: `DISPEL_1.JPG` is an abstract wallpaper by a digital artist — a namesake.
- **New tools:** [`ia_extract_folder.py`](../tools/ia_extract_folder.py) (one folder out of a disc image on IA, with hashes) and [`udf_name_scan.py`](../tools/udf_name_scan.py) (UDF-only images).
- The Polish patches on the cover discs were not fetched — the owner knows them.
- **Second pass over images without an ISO 9660 volume** [IA-COVER-0008]: 509 images probed, eleven UDF-only ones read (4,995 names) — nothing; the rest are Macintosh, audio or console images.
- **"Could the demo be older than we assume?" (owner)** — re-examined: English voices are already in the Korean retail build of April 2000 [GMECA-REV], and Abalon's site had an English section from October 1999 that offered only the ad video [AB-CDX]; the English *text*, though, sits on data of late June 2000 [STOREDB-EN]. A new sweep reads IA's cover and demo discs of 1998-11 → 2000-04 (3,413 items).

## 2026-11-25 (dig #46) — what else could be read — ❌ nothing new on the demo

- **Abalon's 1999 site** [AB-CDX]: an English section from October 1999; the only download, in both languages, was the ad video.
- **Browser-only archives**: Naver News Library stays closed to the browser extension; **BIGKinds** froze the browser and refuses scripts — both remain manual tasks ([blocked-access](blocked-access.md)). 동아일보's site search now answers scripts.
- **Japan**: 4Gamer's news indexes of 2000-12 → 2002-06 and a search of the Impress / ITmedia / ASCII sites — no E2Soft, no Dispel, no partner for the joint venture.
- **Taiwan / China**: nothing beyond what T-Time's own site already gave [TTIME-WEB]; ~~E2Soft's Chinese partner of 2001 ("제이제이소프트") is not identified.~~ It is 北京捷径电脑公司, found on 2026-12-24 [JJSOFT-2612]. Archive.org items with the game's names in their titles are the three we know (the Polish and Spanish discs).
- **Gamemeca's news after the library was filled** [GMECA-NEWS-2611]: 2,592 items of 2001-09-27 → 2002-05-14 read — Dispel never named, no word on the English demos; E2Soft's news of those months is 태조 왕건, 엑스칼리버그, boxed 뮤 / 미르의 전설 2 and the end of 월드워 2. One catalogue error corrected on the way: 「태조 왕건: 제국의 아침」 is the game of 2001-11-23 itself, not a 2002 follow-up.
- **Queued**: Chinese-language disc items on IA; the pre-release discs of late 1998 → April 2000; the wide sweep.
- **동아일보 on its own festival, read in the browser** [DIFECA-2000] [DIFECA-2001]: DIFECA 2000 was co-organised by 제우미디어; its game hall showed the 33 entries of a new game contest, stands handed out game CDs, Dispel won no prize (거울전쟁 took the scenario prize). **DIFECA 2001** — an export-themed show run by 제우미디어 in July 2001: 25 exhibited titles, no Dispel.
- **KAMEX 2000 and 2001** [KAMEX-0001]: the two big home expos of December 2000 and 2001, read in the co-host paper — E2Soft and Abalon are not on the printed booth list of 2000 and show no title in 2001.
- **한국경제 finished in the browser** [DAILIES-2611]: all eleven E2Soft items of 1998–2003 and the one "E2소프트" item read — a licence for 무지개요정 통통 (2001-03-12), nothing on Dispel; the title itself has no hit in that paper.
- **The rest of the archived pcworld.pl** [PCW-FTP] (owner's lane — read and listed only): the issue archive is tables of contents without a games section after January 2000 and without cover-disc lists; „Patche i dodatki" is drivers and updates; neither names Dispel. The order form for special issues gives the jubilee issue its own title — **„PC World Komputer 15 Lat"**, 25.00 zł.
- **pcworld.pl's 2001 download catalogue, archived** [PCW-FTP]: IDG's six Dispel files with names, sizes and dates — `prolog.avi` is the 3:07 film "zwiastun filmowy"; the patches came on 2001-05-09, 06-18 and 08-21, and **1.44 is IDG's own**; no playable demo was ever listed.
- **Which build the IDG slides show** [GAMEDATA]: the Korean one — its executable carries the English class names seen on the slides.
- **Drafts** for four doors written into the private drafts file (nothing sent).

## 2026-11-25 (dig #47) — our own files once more, and Gamemeca's members' library — ❌ nothing hidden on the discs

- **Below the file system** [HIDDEN-2611]: six of our disc images walked sector by sector — no unreferenced data, no file slack, nothing beyond the volumes but run-out and CD audio; fifteen original executables hold no demo, trial or beta wording. New tool `disc_hidden_data.py`.
- **Korean release** [KR-RELEASE]: the window tightens to 2000-04-27 → 05-03 — CD1 was mastered at 02:26 on the 27th.
- **Gamemeca's paid members' site, never read before** [GMECA-PRE-2611]: `prewww.gamemeca.com` (16,073 captures) — the staff's 파워업 자료실, the gold-only list, category lists and the request board. No Dispel demo, no English batch demo; the lists are unbroken through the batch's weeks and do carry E2Soft's map editor of 2001-09-29. Found on the way: the first listing of the lost **World War 2 single-player demo** (`ww2.zip`, 114 MB, 2002-02-04). One earlier inference corrected (the "empty week" of the public list).
- **More unread Gamemeca hosts** found by probing names: `powerup.gamemeca.com` (24,193 captures — the same members' library carried on to 2003, nothing new [GMECA-PRE-2611]), `bbs.gamemeca.com` (18,661), `ftp2.`, `media.` (not yet read).
- **The missed `cd-roms` tier finished** [IA-CDROMS-2611]: 6,012 items dated 2000-05 → 2003-12, 5,787 with images, 8.6 million paths — homonyms only. Every Internet Archive sweep opened in dig #46–47 is now closed.
- **Chinese-language discs finished** [IA-CHINESE-2611]: 2,145 items with images, 6.9 million paths — no trial of 神鬼戰將; T-Time's own discs and 軟體世界's archived cover discs carry nothing of Dispel.
- **Gamemeca's later hosts** [GMECA-LIB2-2611] [GMECA-BBS-2611]: `download.gamemeca.com` (old-games uploads: 4,078 more rows and 794 entries) and `community.gamemeca.com` (27 single-game forums of 2003–2005, 7,599 threads) — nothing of Dispel or E2Soft. `ftp2.` and `media.` hold nothing of use.
- **A by-catch of the Chinese-language sweep** [IA-FLYINGSB]: a Taiwanese disc of 「날아라 슈퍼보드」 (February 2000) carries E2Soft's logo video — byte for byte Dispel's `E2Logo.avi`, made 1998-09-17, eight days before the firm existed — and solves the patch codename `kct`.
- **The wide sweep finished** [IA-WIDE-2611]: 10,950 items listed, 6,764 with disc images read (17.5 million paths) — nothing; a Droiyan 2 patch on a Russobit-M disc is the only relative. One corpus query had failed, so the dated `cd-roms` items of 2000-05 → 2003-12 were then read as their own sweep — nothing [IA-CDROMS-2611].
- **Pre-release cover discs, 1998-11 → 2000-04** [IA-COVER-9804]: the sweep started for the owner's question is finished — 3,229 items, 4,682 disc images, eight million paths; nothing of Dispel, Abalon or E2Soft.
- **Gamemeca's own boards** [GMECA-BBS-2611]: the role-playing board held 22,815 posts by April 2001, but only fragments are archived — 15,308 thread titles and 180 posts read; Dispel twice, in April 2001 ("how many CDs?" — two), nothing on Colosseum, an English version or a demo.

## 2026-12-01 (dig #48) — the remaining shows, and demos before 2001 — ❌ nothing new; one source lost

- **Shows** [SHOWS-2012]: 전자신문 on TGS autumn 2000 → autumn 2001, SICAF 2000, Milia 2001, the 2000 Korea Game Awards and SOFTEXPO 2000 — Abalon, E2Soft and Dispel never named; *(for the awards true only of this daily: Dispel was entered [KGA-2000])* Russobit-M's own show pages (E3 2001 → Leipzig 2002) — Чернокнижник never shown.
- **Demos before 2001**: no 1999–2000 article in 전자신문 reports a Dispel demo or trial. The Korean magazine archive (KGMA), our best source for 1999–2000 cover discs, has been redesigned with a new **「부록 CD」** section — but a request of ours hit a crawler trap and **the site blocked the owner's IP**; only the owner can have it lifted ([blocked-access](blocked-access.md)) [KGMA].
- **Taiwan** [TTIME-WEB]: T-Time's own pages name no show or trial for the game, but date the Taiwanese release — **2001-09-13**.
- The owner holds the Spanish disc images himself and has checked them — nothing there.
- **Korean-language items on the Internet Archive** [IA-KOREAN-2612]: 2,406 items not read before, 1,547 with disc images, 7.9 million paths — nothing new; the items naming Dispel are the known Spanish and Polish ones.
- **Markets, 2026-12-01** [MARKETS-2612]: KOBAY, 당근, eBay, Meshok — no Dispel beyond the known retail copies, no Colosseum CD, no staff or press discs; 중고나라 and 번개장터 no longer answer scripts.

## 2026-12-22 / 23 (dig #49) — what is new, a register with deposited copies, a blind spot of ours and a library with the discs — ❌ no demo, no beta; ⭐ two new places to ask, five pictures of a beta-era build

- **Nothing new since 2026-12-01** [DELTA-2612] [MARKETS-2612B]: forty Internet Archive searches by date added, the Wayback Machine, GitHub, the game databases, the forums and boards, YouTube in four languages, the Korean, Russian and eBay markets — no file, post or lot about the demo or a beta. Two pages were edited: Namuwiki (2026-12-02) and MobyGames (2026-12-03).
- **⭐ The Korean register of computer programs** [KR-PROGREG-2612] holds Dispel as no. S-2000-004889, registered 2000-07-24. The law then required a copy of the program with the application, and deposited copies are kept sealed; they can be reproduced for the rights holder or with its consent. It would be the Korean game of summer 2000, not the English demo, and we do not know whether it survives. The register has no entry for a demo, an English version, a beta or Colosseum.
- **⭐ The National Library of Korea has the cover discs** [NLK-DISCS-2612]: its catalogue lists the CDs of ten game and PC magazines one by one, 313 for the issues of 2000-06 → 2002-03. Six of the magazines nobody has read for Dispel, and Net Power's July 2000 discs should, by the cover, carry the lost patch 1.22 or 1.23. They can be used in Seoul on request; nobody has been asked yet. It answers a question that stood on our list: whether the library kept the discs at all.
- **A blind spot in our own sweeps** [IA-PACKED-2612]: a disc image packed inside a ZIP, RAR or 7z file shows only its own name in the Internet Archive's listing, and we had counted such discs as read. Eight earlier entries are corrected; the packed discs were read the same night, all dated cover discs of 1998-11 → 2004-06 that open, without a Dispel — figures and what is left are in that entry.
- **DiscMaster** [DISCMASTER-2612], a file index of 43,935 Internet Archive items, searched by name, size and content: no Dispel. We tested it with 35 file names we knew: 34 found.
- **FTP and old file libraries** [FTP-LIB-2612]: no FTP dump, search engine or Korean shareware library with a file of ours; the archived game lists of **보물섬 (bomul.com)** do show what such libraries carried — among them demos of the family.
- **Russia**: *Игромания* 09/2001 gave the game 6.0 and put three screenshots on its disc [IGROMANIA-0109]; an unknown edition turned up — the three-CD set **«Новогодний боекомплект» RPG**, end of 2002 [INFOREG-RU]; two download pages lead back to the known disc [RU-WEB-2612]. The magazine's own discs of 2000–2004 are close to complete on the Internet Archive and hold no Dispel, so *Игромания* is not the witness's magazine [RU-DISCS-2611].
- **People and private collections** (nobody contacted): a German collector's index of more than 8,000 discs [KULTCDS-2612], a wanted list of lost demos read by collectors [VOGONS-2612], and two former E2Soft circles — the later director of *Lost Ark* and Wemade's 창천 team [STAFF-2612].
- **Registers abroad** [TM-2610] [DELTA-2612]: TMview, the US Copyright Office, the German and US rating boards — no Dispel of ours.
- **Also without a trace** [NLK-DISCS-2612]: Dispel, E2Soft and the sibling games in the library's own disc catalogue; two picture reports from Los Angeles, RPGFan's of E3 2001 (<https://classic.rpgfan.com/features/e32k1pics/25-esofnet.html>) and Game Watch's of the Korean booths at E3 2002 (<https://game.watch.impress.co.jp/docs/20020525/korea.htm>), show eSofnet and others, not E2Soft.
- **Could not be read**: KOCCA's 콘텐츠도서관 (closed to scripts), Ruten and RISS (robot checks), Reddit (closed to the extension; the Arctic Shift archive answered with errors), Redump (connection refused).
- **Second half of the night (2026-12-23)** — ❌ no demo, no beta: packed cover discs of 2000-05 → 2002-06 read [IA-PACKED-2612]; show films and captions on YouTube, with the first moving pictures of the Korean pavilion at E3 2000 [YT-SHOWS-2612]; Gamemeca's database, which names a lost company-visit film of Abalon Studio [GMECA-DB-2612]; Daum cafés of 1999–2005 [DAUM-CAFE-2612]; the Chinese web by the names of the lands: a 2001 walkthrough and a repack of 2026-12-14 [CN-WEB-2612].
- **Morning of 2026-12-23, Chinese portals** — ❌ no demo; ⭐ the beta's face. Sina's demo library of 2000–2003, still online, was read from end to end [SINA-DEMOS-2612]. Sohu previewed the game under the title 封魔志 in January 2001, with five screenshots whose title menu says MULTI PLAY [SOHU-2612]. Of 32 portals 14 answered, and only Sohu had an address naming the game.
- **The closed beta, read properly on the scans** [BETA-2000]: two discs, forty-odd testers, no map, diary or party system. *PC파워진* captions the menu that Sohu shows as the beta's. The picture beside the Acclaim article of July 2000 has the same menu, with the knight instead of Yass Hen. Like Sohu's it lacks the version number that the finished game prints in the corner, so it is a second picture of a pre-release build ~~— possibly of the one Acclaim had; the page does not say~~. *(2026-12-25: it is the testers' build; the same picture was in the issue of March, p. 178 [PRINTS-2612].)*
- **Unused files on our own discs** [DISC-UNUSED]: a multiplayer mode over IPX / LAN and "Battle Net", drawn and never loaded, on the Korean disc and bit for bit on the Polish one; found with the new [`is5_cab_read.py`](../tools/is5_cab_read.py). On release day Abalon's site had promised the multiplayer part as a patch [AB-NEWS-2001].
- **Closed by the owner:** the restorer behind the recreated Abalon site [GH-BUTCH], as Fureksu before. The addresses of the restored pages no longer answer; we cite the archived originals instead [AB-NEWS-2001].
- **⭐ The Korean press, now read as a whole** [BIGKINDS-2612]: BIGKinds opened in the browser. No English version, no demo, no beta disc in 104 papers and broadcasters. It gave the sales figure we had looked for since August (ten thousand-odd copies in the first month), a daily that names Dispel among the demos of SICAF '99, and a portrait of Abalon's founder.
- **The rest of the Korean web, checked for gaps the same morning:** Google, Bing and Daum with the wording of the beta (베타테스터, 베타 CD, 개발 회고) brought up only pages we knew; ZDNet Korea's own search has nothing (its control query answers); Google knows no Dispel page on 게임동아, 게임조선 or gpgstudy. Not read: 오늘의유머, which has a copy of the known history of Korean RPGs, stands behind a robot check; 국민일보, 문화일보, 디지털타임스, 게임동아 and 일간스포츠 close their search pages to scripts, which BIGKinds makes up for except for the last two.
- **Afternoon of 2026-12-23: what else could we think of?** — ❌ no demo, no beta; ⭐ a second blind spot of our sweeps. The Internet Archive files many magazine discs as *data*, *texts* or *image*, and we had asked for *software* [IA-MEDIATYPE-2612]. The largest find is Hungarian: 544 disc images of the game magazines, 2001-06 → 2005-12, no Dispel [HU-DISCS-2612]. Greek *PC Master* discs that we had called unreadable were packed with PowerISO; our reader opens them now, and the magazine is closed from January 2000 to July 2005 [PCMASTER-GR]. Of the other misfiled discs, 395 of 1147 images read, and 85 more from a short list, among them *Game.EXE* complete for 2000–2005; the rest (Spanish discs of the 1990s, collections of modern games, music) left out on purpose.
- **The witness's window moved** to about 2003–2005, through *Spells of Gold*, which the Hungarian *GameStar* gave away in September 2004 [HU-DISCS-2612]. Countries checked through lists, labels and discs: Romania closed [RO-DISCS-2612]; Turkey nearly so, through the pages and discs of its largest game magazine [LEVEL-TR-2612] [TR-DISCS-2612]; Bulgaria without a trace; Slovenia and Ukraine need a person; Israel's two magazines ended too early [CEE-LABELS-2612]. **2026-12-26:** *Spells of Gold* was sold in many countries; it helps with the time only [REDDIT-AS-2611].
- **A third gap, measured:** our queries had named magazines in the languages we knew, and years up to June 2004; a disc filed as software under a Turkish or Slovene title, without a date, or from 2005 never came up. We took the archive's whole list and subtracted what is read [SW-GAP-2612]. 825 of them read, the game magazines of 2000–2005 first: 1163 images, 1,522,579 paths; with them 404 Turkish discs [TR-DISCS-2612]. ❌ No Dispel.
- **A fourth gap, our own mistake:** six earlier sweeps had opened only the first 10 or 12 discs of a collection and counted it as read; 9,674 images and 15,552 packed archives in 310 items were left [IA-CAP-2612]. Much of it cannot matter; of the rest 2489 discs are read, 4,965,154 paths. ❌ No Dispel. The entries of the six sweeps say so now.
- **A fifth gap, the site's listing (2026-12-24):** for a 7z file the Internet Archive names the members only up to the first large one, so a disc image behind it stays unseen; 21 archives we had filed as holding no disc do hold one [IA-PACKED-2612]. We read the 7z headers ourselves now; 267 more images are opened this way, with US, Brazilian and Turkish discs [SW-GAP-2612] [TR-DISCS-2612]. ❌ No Dispel. The rest is being read. The *PC Gamer* UK DVD of December 2001, unread until now, has 386 folders and no Dispel. The restricted FilePlanet save shows by its sizes that it has no 349 MB file from the weeks before 11 November 2001 [FTP-HP-2623].
- **A sixth gap, discs without an ISO image (2026-12-24):** 190,900 large software items, packed or in other image formats, had been read by nobody; nearly all are console games, phones and later games. Chosen from them by title, date and size: 95 items, 157 images, 142,753 paths, and the file trees of 849 dated dumps (1,056,478 paths), among them the British *PC Gamer* of November and December 2001. The game lists of AtomicGamer, a large demo site, read as well. ❌ No Dispel [IA-NOISO-2612].
- **A seventh gap, our own mistake (2026-12-24):** six sweeps had taken their lists from result pages without a sort order, and such pages lose items. 2,863 items of 20 MB and more were missing, 379 of them in the Korean sweep and only 33 among the cover discs of 2000-05 → 2001-08 [IA-PAGING-2612]. Read since: 171 Korean images and 713 others. ❌ No Dispel.
- **Discs of an Acclaim tester (2026-12-24):** collectors publish the CD-Rs one of the company's testers had kept. 18 PC builds so far, all Acclaim's own games, none from the months after the deal with E2Soft. ❌ No Dispel, but people worth asking [ACCLAIM-QA-2612].
- **A Korean portal nobody had named (2026-12-24):** a disc on the Internet Archive led to Shareware Korea, with a demo library and a monthly member CD. 924 titles of the library and the games of seventeen CDs read in the Wayback Machine; the *Mirror War* demo of August 2000 and two of its patches were there, Dispel was not. An unnamed role-playing demo on the CD of August 2001 turned out to be *Arcanum* [INURI-2612].
- **The large Korean libraries, list by list (2026-12-24):** in August we had only searched MyFolder's addresses for the game's name, and addresses there hold nothing but numbers. Read properly now: every entry of the weeks after the demo's listing, the whole role-playing shelf of 1998 → 2002-01, and the download boards of GameSpot Korea and Korilla — no Dispel [KRLIBS-2612]. **Lesson:** a portal is checked only when its lists have been read.
- **A French archive we had never looked at (2026-12-24):** while reopening discs that had failed before, five "discs" of a French magazine turned out to be saved web pages; the pages led to abandonware-magazines.org, which keeps some 1,900 discs of its own and an index of their files [FR-DISCS-2612]. Index and discs: no Dispel. **Lesson:** a failed item deserves a look at its first bytes; and where an uploader names the site he copied from, that site may hold more than he copied.
- **Magazine archives, packs and printed lists (2026-12-24):** a Brazilian archive, 484 discs [DATASSETTE-2612]; Redump's packs, some 3,547 magazine discs that our title queries could not see, 233 of them read, 463 behind a login [REDUMP-PACKS-2612]; the discs of July 2004 → December 2005, 482 images [MAG0405-2612]. Then the other way round: what the magazines themselves say about their discs, in print [MAGTEXT-2612] and on their websites [MAGSITES-2612]. ❌ No Dispel. It closes the Ukrainian *Домашний ПК* and the Lithuanian *PC Klubas* for the witness, and gives us sight of the Russian advertisement of July 2001.
- **A fault in the archive's search (found 2026-12-24):** about noon the Internet Archive's scrape interface began to repeat itself. If two requests have the same `fields` and `count`, the second gets the answer of the first, whatever its question; tested up to 76 seconds later. A `count` changed each time (100, 101, 102 …) gives right answers, and `advancedsearch.php` with a sort order is not affected. We looked at all 39 earlier uses of this session: their totals and pages differ, so the earlier sweeps are sound. **Lesson:** look whether the titles that come back contain the word one asked for.
- **Our own gaps, found the same day:** the full-text search of 2026-12-23 had left out the large Western languages; the sweeps by date had ended in June 2004; packs under a neutral name had not been seen at all. And a network failure in the night had made 99 discs count as unreadable; they were struck from the list and are read again.
- **Western portals, read by their lists (2026-12-24):** the summer's "no entry" for FilePlanet, Avault, Gamer's Hell, 3D Gamers and Download.com rested on addresses that never hold a name. Read properly: FilePlanet's 125 role-playing demos of two years, almost without a gap, the libraries and yearly demo lists of six more portals, and the role-playing news sites, *Worthplaying* day by day — no Dispel, although Korean games are there [RPGSITES-2612]. *GameBanshee* does not want programs like ours; we left it alone.
- **National portals and newsgroups (2026-12-24):** the demo lists of 45 games portals in 20 countries read by letter or whole — no Dispel, though several took demos of 400 MB [NATPORTALS-2612]. The Portuguese web archive asked by full text — nothing [ARQUIVO-PT-2612]. 9.2 million newsgroup messages of Europe, Russia, East Asia, Britain, Australia and Chile — no demo, no beta; six Korean small ads, a Russian player looking for a no-CD patch (13 September 2001) and a Taiwanese pirate list that had the game eleven days after its release [USENET-NAT-2612]. Our August note that Korean messages of 1999–2001 are lost was wrong. Poland was left out at the owner's word: all searched.
- **A ninth gap, whole disc sets (2026-12-24):** the Croatian *Bug*'s own site led to its discs, which we had passed over because of their title; so had we *Joker - CDs* and others. We turned the question round and struck out what cannot hold the demo: 26,162 of 144,714 unread items are left, and they are being read. So far 859 images, 1,647,707 paths, no Dispel [DISC-SETS-2612]. **Lesson:** do not choose by what a title says; leave out only what is certainly too small, too old, too new or for another machine.
- **A tenth gap, lists that break off (2026-12-24, evening):** the Internet Archive's own list of the files in an `.iso` is sometimes cut short without a word; 196 of 7,986 images of our sweeps since 22 December were concerned. Read again with our own readers, one of them new (UDF): 43 discs had more on them than we had seen, none had Dispel [SHORT-LISTS-2612]. The same evening we asked the other way round for the discs that are not filed as software, and found 31 undated cover discs of British computer magazines under coded names: no Dispel either [IA-MEDIATYPE-2612]. 85 more discs lay packed in items that are filed as texts, films or data, the discs of the Croatian games monthly *Hacker* among them: none has it. **Lesson:** check a list you did not make yourself, here by adding up the sizes.
- **China, read on the pages (2026-12-24, late evening):** three games magazines of which we had written that no scans were known are on the Internet Archive, under titles in pinyin or English. Together with three others, 79 million characters of 1999–2002: one page on the game, in *Computer Fan* 19/2000 [CN-MAGS-2612]. Its two pictures lie in the PDF at 320×240 pixels; one is new and shows a developer's test messages, `EVENT(4)` … `setmap` [CFAN-2612]. The same magazines name E2Soft's Chinese partner for *Mirror War*, 北京捷径电脑公司 (JJSoft), and a trial version of that game on a give-away disc of April 2001 [JJSOFT-2612]. Lessons: "we know no scans" needs a date and a list of the titles asked for; and a PDF may hold the pictures of a page as separate files, better than any picture of the whole page.
- **The owner's discs and patches, asked for the messages of a picture (2026-12-25, night):** the picture from *Computer Fan* shows a test console that answers in Korean, and we had written that no program we have does so. The owner suggested searching their own folder for the words, and then the patches too. 17,311 files from eight disc images and all the patches, nine different programs: patch 1.31 has one of the answers, word for word; two rows of the picture are in none [CONSOLE-2612]. The landscape on that picture and on Sohu's no. 3 is older than the finished maps [MAPS-2612]. ⇒ a developers' build from before the release. Lessons: "no program we have" may be written only after opening every program we have; and a picture can be dated by the ground it was taken on.
- **Early pictures on Korean pages, and the scenery left in the files (2026-12-25, night):** nineteen pages of *Net Power* and *PC파워진*, January to May 2000, in Gamemeca's viewer, one in half a minute. Six of the seven pictures known from China were in print in January 2000 [EARLYPICS-2612]. Three places on the pictures of April 2000 are not in the finished Shereg, but their pieces are in its files, unused, with a third of all the ground ever drawn [LEFTOVERS-2612]. Tried without result: to read the number after "Beta Ver." (eighteen ways of writing it, eight fonts) and the coordinates in the title bars: checked on a picture whose place the map gives, the best reading was wrong. Lesson: test a reading on a case whose answer is known before believing it.
- **The year 1999 in pictures, the first English text, and the press disc of ECTS 2000 (2026-12-25, morning):** no demo, no beta. ✅ English dialogue of the game on a maker's screen of 2 October 1999 [ENGLISH-9910-2612]; three older looks of the game, and a film that shows the old Tomb of the Former Popes [PICS-1999-2612]; an English slide of the same autumn and the places of Abalon's seven pictures [SLIDES-1999-2612]; two magazines with a beta of E2Soft's war game from ECTS 2000 [ECTS-PRESS-2612]. ❌ The disc itself; the magazines of the season (all 440 read, 406 of them with a usable text, 386 million characters); 168 Bulgarian, 17 Serbian and 106 Israeli issues, 58 Greek ones read again [OCR-SCRIPT-2612]; eleven more Chinese and Taiwanese portals, Bahamut's news and boards [PORTALS-2612]. **Lessons:** a zero from a scan read in the wrong script is no zero; and before saying that the finished game lacks a thing, run the same test on things that it has.
- **The game's own discs, read for dates and leftovers (2026-12-25, forenoon):** the Korean disc has a date for every file, and 977 of them were made the afternoon before the beta discs were posted, which gives a partial list of the beta with checksums [DISC-DATES-2612]. The five editions laid side by side: both endings lie on the second disc as a fourth map, the Russian and the Taiwanese edition were made from an installed Korean game, and three file names tell a build for abroad [EDITIONS-2612]. The Spanish disc still holds whole English tables, an older table of the maps, the makers' monster editor and three unused monsters [ES-WORKFILES-2612]. All these names were searched in our lists, on DiscMaster and on the web: no other copy.
- **News archives that are still online, in Korea and abroad (2026-12-25, day):** GameChosun, KBench, GameDonga and iNews24 keep their articles of 1998–2003 under bare numbers: 13,138 titles and 9,689 articles of the first, 22,223 items of the others. No demo; E2Soft in the news on the very day of the upload, with *Excalibug*; a second *Colosseum* [KR-LIVE-2612]. No state money for the English version [EXPORT-AID-2001]. GameTime's demo list, unbroken over the weeks that count: nothing [GAMETIME-2612]. The makers of *World War II* page by page, and a promised demo [DREAM-NEWS-2612]. Japan's news sites and Western day pages: nothing [WORLD-NEWS-2612]; rating registers: nothing [RATINGS-2612]; discs never opened before, sizes, 615 magazines: nothing [SIZES-2612]. New uploads to the Internet Archive from 22 to 25 December (3,071 items, looked through by title): none names our games. **A fault of ours, repaired:** readers that stripped HTML tags deleted titles written as `<디스펠>`.
- **E2Soft in English, and a library by size (2026-12-25, noon):** the state's English buyers' guide of 2003, until now unread because its letters are drawings, has a page on E2Soft; it offers only *Vastian* [KGDI-GUIDE-2003]. The older address of Hanaro's file library was archived during the weeks after the upload: by its own lists by size the demo was not there, while E2Soft's Korean *Mirror War* demo was [HANANET-2612].
- **Whose library was whose (2026-12-25, afternoon):** the download pages of the Korean providers and portals opened one by one, after a November check that had only searched their addresses. Daum, Lycos and ZDNet showed Inuri's catalogue, Shinbiro MyFolder's; Unitel, Thrunet, Netsgo and Nownuri let only members in; Hitel's library is open and was new to us. No *Dispel* there, but E2Soft's *Excalibug* demo in two parts [KR-PROVIDERS-2612]. E2Soft's English site for *Vastian* was read [VASTIAN-WEB-2612], and *Dispel*'s advertisements in *Game Power* were looked at: the one of April 2000 shows the menu with MULTI PLAY [GPOWER-ADS-2612]. **Lesson:** a library under a new name is often an old one; look at the footer of its front page before reading it.
- **The Baltic countries, a Russian magazine by its own lists, and a mistake of ours (2026-12-25, late afternoon):** *Dispel* was entered for the Korea Game Awards 2000 after all [KGA-2000]. *Страна Игр* prints the contents of its discs: all 110 lists of June 2001 → December 2005 read, no demo [SI-DISCS-2612]. The Latvian *Spēļu Pasaule* and the Lithuanian *Žaidimų Šalis* were its licensed editions; their sites stood under gameland.lv and gameland.lt; 24 labels, two demo lists and an Estonian file server have no *Dispel* [LV-PRESS-2612] [BALTIC-2612]. Library catalogues show where the unread discs lie, two new hand tasks [BALTIC-LIBS-2612]. Greek shops and games sites: nothing so far [GREECE-2612]. **Lessons:** a printed list of contents is as good as the disc; library catalogues note cover discs; a magazine's site may carry its licensor's name.
- ⭐ **The English demo in pictures (2026-12-25, evening):** Yahoo Korea's old directory led to Gamemeca's page of the game, one of its pictures turned out to be Abalon's press slide no. 1, and the search for the others found three of the big ones on `ns.e2soft.com`. **No. 5 is a screen of an English demo, nos. 4, 6 and 7 bear the same mark** [DEMO-SHOTS-2612]. New tool of ours: the Wayback Machine passes on the server's own "last modified" date of a page (header `x-archive-orig-last-modified`); it dates Abalon's page to 20 September 1999. Two mistakes of ours corrected: the big pictures were not lost, and slide no. 1 shows the castle of Shereg, not of Aesh.
- ⭐ **Pictures one by one, and the Colosseum beta (2026-12-25, night):** the owner asked that screens of the lost builds be kept like those of the demo: 111 printed pictures cut out and saved singly, with a page for each folder [PRINTS-2612]. On the way: "Beta Ver. 0202" or "0207" read; Lawa in Shereg was rebuilt; a picture at GameRepo shows a map of Shereg older than the finished one, 18 April 2000 [GREPO-2612]. Then Abalon's own small pages, which we had listed but never read: **one links to the program of the Colosseum beta** [AB-MULTI-2612]. The dates of our own disc say that little more than the two programs is lost of that beta [COLO-BETA-2612]. Four old misreadings of ours corrected (a file name, a logo, a second disc, a button), and one list: of the 27 pictures of E2Soft's site that we had called saved, 16 were empty of any picture; now 47 are held [IMG-CDX].
- ⭐ **Collectors, and a game channel (2026-12-25, night):** Old-Games.RU's list of 786 wanted Korean games and its interviews with collectors of ten countries; a Taiwanese archive with the contents of some 65 cover discs; no demo, but people whom nobody has asked [OGRU-2612]. The channel Ongamenet looked back at *Dispel* in its column on ill-fated games, August 2001 [ONGAME-2612]. **Our own slip:** four requests to pages that Old-Games.RU closes to programs; the reader of the rules is repaired ([blocked-access](blocked-access.md)). **Sorted out as well:** the collection *KultCDs* on the Internet Archive has 1,749 items, of which we have read 538; the rest are of other years, press pictures and telephone books, except seven that are on our lists [KULTCDS-2612]. Gamemeca's own report from ECTS 2000 has no pictures left on its live site. A second archive, arquivo.pt, has neither `abalonet.com` nor `e2soft.com`.
- ⭐ **The library by shelf, and lists of others (2026-12-25, late):** the National Library of Korea asked by call number instead of by name: thirteen more series of cover discs, 408 discs instead of 313, and the tables of contents of 399 issues, which gave two unread pieces on *Dispel* [NLK-SHELF-2612]. Redump's wiki is back [REDUMP-INFO-2612]; *XtremPC* read [XTREMPC-2612]; lists of full games, demos and trials in Korea and Japan [KR-EXTRAS-2612] [WORLD-NEWS-2612]. No demo, no beta.
- **Discs that our lists had passed over (2026-12-25, night):** items without a date, whole series under titles in other languages, the British dumps of 1999 to 2001: 1313 images, 1,888,648 file names, no Dispel [IA-UNDATED-2612] [IA-SERIES-2612]; some 3,000 names in sorted sets of old releases, none ours [IA-YEARSETS-2612].
- **Abalon's old site, and the demo portals of 1999 (2026-12-26):** all 17 saved addresses of Abalon's first site read with the server's own dates [AB-SITE-2612]: the lost advertising film was ready by 21 September 1999, four place names mark an early build, *Dispel Online* was planned. Games Domain, Happy Puppy and five other portals, by their own lists from autumn 1999 on, have no *Dispel* [DEMO-PORTALS-2612].
- **Films, headlines and the last cover discs (2026-12-26):** Gamemeca's film database asked word by word and its film channel read by title: the visit to Abalon's studio of 1 June 2000 probably still lies in its store [GMECA-FILMS-2612]. 186,733 headlines of the Electronic Times, day by day [ETNEWS-DAYS-2612]. The whole collection of cover discs on the Internet Archive compared with what we have read, and the rest read [IA-UNDATED-2612]; a private set of Greek discs [GREECE-2612]. Web searches limited to markets and communities that these notes had never named (Violity, Skelbiu, Osta, Meshok, Wallapop, Vinted, Etsy, LiveJournal, Pikabu, Habr, 4PDA, Riot Pixels, Facebook, Retromags, Zhihu, Mobile01 and others): the Spanish retail game, no demo.
- **The discs we had put aside as too early (2026-12-26, morning):** since an English demo existed by September 1999, everything that our December sweeps had struck out as older than June 2001 or than 2000 was looked up again and read: 891 images, 97 lists, 1,545,638 names, no *Dispel* [EARLY-DISCS-2612]. **A mistake on the way:** our first list of unread discs had some 170 titles; 160 of them had been read in November, but in result files that the list did not know. All results since October now stand in one table by magazine and month ([coverdisc-corpus.md](coverdisc-corpus.md)). Also read: GameWiz, GameCity, Thrunet, `gamedemo.co.kr`, *Vastian*'s site [KR-SITES-2612] and the Korea Herald of September 1999 to December 2000 [KR-LIVE-2612].
- ⭐ **Two lost patches found in print (2026-12-26, evening):** in a photograph of a lot on Bunjang the case of *Net Power*'s July supplement names patch 1.22; the magazine's own guide gives the path [NETPOWER-0007-2612]. *PC파워진* of the same month has 1.23 [POWERZINE-0007-2612]. Then all guides of *PC파워진* from August 1999 to September 2001 and the guides of *Net Power* were read, and all stored file lists searched [PATCH-DISCS-2612]. Also: 121 mixed offers of old games by photograph, the last sixty in the night of 27 December [MARKETS-2612C], the publisher's own web site [POWERZINE-WEB-2612], two advertisements [POWERZINE-ADS-2612]. **Mistakes on the way:** two of our programs asked the Wayback Machine at the same time and were refused once; since then one, a page every eight seconds. Our sentence that only two magazine discs carry a patch had rested on a text search; the pages themselves say three.
- **Images of the two discs with the patches (2026-12-27):** none anywhere that we can search [DISC-IMAGES-2612]. On the way: the National Library of Korea, which has both discs, takes the data off old game media [NLK-GAMES-2612]; a new index of 109 Korean magazines, asked by hand with 28 questions, names no other disc with a patch or a trial version, but previews of early 1999 that nobody of us has seen [KGDB-2612]; somebody in Korea who opens *Net Power*'s discs; and an archive of the online game *Helbreath* that lacks what lies on the disc of patch 1.22. Two slips of ours: one archived copy of a forum post was read though the forum closes itself to our programs, and five pages of the index were fetched by a program before we knew that it forbids that.
- ⭐ **Which version is which (2026-12-27):** the owner asked what 1.22 and 1.23 were. The number on the title screen, read in all nine programs, answers it: the shops had 1.00; 1.22 and 1.23 are two repairs of May 2000; the *Colosseum* disc has 1.40, so of the "lost" patch 1.40 only the package is missing [BUILDS-2612]. **Our mistake:** since August we had called it lost, though its program had lain on a disc of ours all the time. Read the same day: the two printed guides to the game; Namuwiki's page numbers for the first are right, and the making-of column had two parts, not five [KR-PAGES-2612].
- **Libraries, museums, press kits (2026-12-27):** the owner's idea. The catalogues of thirteen countries, among them Korea's union catalogue; the titles of all French discs of 1999 to 2003; six museums and games archives; the press kits on the Internet Archive: no *Dispel*, nothing of Abalon [LIBCAT-2612] [MUSEUMS-2612]. E2Soft's first game stands in Berlin and in Busan; Paris keeps a Korean firm's press kit from ECTS 2001; the Game Promotion Center had a monthly of its own that we did not know. **A slip:** two questions to Japan's interface, which is closed to programs; our reader of the rules had cut the list short and is replaced.
- **E2Soft's first game abroad (2026-12-26):** a photo from the owner led to 퇴마전설 and to the firms that sold it in Germany, the United States and Taiwan. Their old websites know no *Dispel* [TOEMA-2612].
- **Our own lists checked against the archive (2026-12-26 and 27):** 41,312 items, 71,575 files. A sweep of October had opened only the four largest images of an item, and items stood as read when only the outside of an archive had answered. 1,008 images read since: nothing [AUDIT-2612]. The discs of June 2001 to December 2005 are now counted by magazine and month [LATER-DISCS-2612].
- **The magazines' own databases, CD titles, copies of the web (2026-12-26 and 27):** 42 databases on the discs themselves answer for years at a time; Sweden is closed by one of them [DISCDB-2612]. freedb and CDDB [CDDB-2612], eight collections of web text [WEBTEXT-2612], 58 more websites of magazines [MAGWEB-2612], archives of unreleased games [PROTO-ARCHIVES-2612], a private archive of 14,858 game patches [PATCH-ARCHIVE-2612], some 163,000 release notes of the pirate scene [NFO-2612], 794 scanned issues of magazines whose discs are lost [SCANS-2612], three old lists of torrents with 23.6 million entries [P2P-2608]: no demo and no beta. **New name for the searches:** *101 PC Games*, a British magazine of 2002 and the years after that was nothing but demos; three of its volumes are read, six are missing [PC101-2612]. **A second one, found in the evening:** *PC Games Addict*, an Australian magazine of August 2002 to 2006 [PCGA-2612].
- ⭐ **A shelf never walked along, and a magazine that came only on discs (2026-12-27):** the general shelf of the Internet Archive has 38,832 discs, and 34,661 of them we had never read; 1,047 chosen ones are read, nothing [SHELF-2612]. The Korean *eGamez* of March and April 2001 comes from the only months in which the package of patch 1.40 can lie; an image of its first number has been offered online, in a place closed to our programs [EGAMEZ-2612].
- ⭐ **Discs that answer by their records, and the old lists of file sharing (2026-12-27):** Redump's records name the contents of many discs; 182 read, and the American *Computer Games* has no unknown disc left. The owner asked the register's own search form for our words, and it names no disc of ours [REDUMP-DISCS-2612]. The printed faces of 55 German discs answer for months that nobody has put online [DISC-FACES-2612]. The catalogue TOSEC has nothing [TOSEC-2612]. Saved lists of VeryCD, isoHunt, RuTracker, TNTVillage and others, and of the DHT with 4.6 million torrents down to the single file [P2P-2608] and a census of the open FTP servers of 2018, 79 million files [FTP-IA-2611]: no demo, no beta, no patch. A Russian disc of unknown make, `Dispel [Аноним]`, came up in the DHT and was explained the same evening: a pirate's copy of the first pressing, equal to our own image [PIPER-2612]. 61 English newsgroups under `alt.` with 2.7 million messages have one player who wants cheats [USENET-PC].
- **The magazines' own lists, languages not asked before, and a person in Korea (evening of 2026-12-27):** the Slovenian *Joker* answers for 26 months of February 2002 to December 2005 by its saved pages, the French *Joystick* by its lists of all demos; single pages of ten more magazines name no *Dispel* either [MAGWEB-2612]. Fourteen whole issues of the Italian *Giochi per il Mio Computer*, November 1999 to Christmas 2000, read as text [SCANS-2612]. Search engines asked in Thai, Vietnamese and Persian, small search machines, ten Korean words over every kind of item on the Internet Archive, and its uploads of 20 to 27 December: nothing of ours. A thread on VOGONS that a search engine ties to *Dispel* is about *Crusader: No Remorse*. ⭐ **New: a player in Korea** who found the first demo of *Arcturus* on a magazine's disc at home and writes English [CCFORUM-2612].
- ⭐ **The disc with the first film (night of 2026-12-27):** the owner asked whether the magazine disc with the trailer is for sale too. The guide of *PC파워진* of September 1999 names the full games on its two discs, and under these names the set stands on Bunjang twice [POWERZINE-9909-2612]. **Learned:** sellers name such discs by the games, hardly ever by the magazine. Searched the same way, the sets of spring 2001 show no patch 1.40 [MARKETS-2612C]. **Mistake on the way:** since August our notes had the wrong program and page for the film; nobody had read the page itself.
- ⭐ **Korea and the shows (night of 2026-12-28):** the owner's direction: Korea and the trade shows, not Russia or Taiwan. Abalon's own news page dates the event for the release of *Dispel* to 5 May 2000, which nobody of us had noticed since July; that day Seoul Game Expo 2000 was open in Yeouido, a show missing from all our notes [GAMEEXPO-2000]. Its site, its newspaper scans, an English report by CNET and the news of the time are read: no stand of E2Soft is named. Wanted now: the guide book and the television reports. Eleven other Korean shows [SHOWS-KR-2612], the Korean stands in Tokyo in photographs of 1999 and 2000 and on film [SHOWS-JP-2612], the site of the export agent Aozora [AOZORA-2612]: no *Dispel*. In BIGKinds an article of August 1999 that we had passed over: Abalon was in the developers' association [BIGKINDS-2612]. New too: a shop at Yongsan with games to try, where E2Soft had a stand from June 2000 [SEGOZONE-2612]. **Learned:** read the dates on a page, not only the sentence one came for; and look at every hit of a short list.
- **A collector's page from Taiwan (the owner's link, 2026-12-28):** it calls the Taiwanese edition version 1.43. We drew the number as the program does: on a Taiwanese Windows its last digit falls off the screen, and what is left fits a 2 better than a 3. So most likely it is our 1.42 [TW-VER-2612]. **Learned:** a number that contradicts our own disc must be checked at once, not only written down.
- ⭐ **Korea and the shows, second part (2026-12-28):** the forgotten web site of DIFECA 2000 lists E2Soft and Abalon Studio together as stand no. 24, and Gamemeca names *Dispel* as the exhibit [DIFECA-SITE-2612]. Every exhibitor had to have a page in the guide book, so we asked libraries for books on shows: the catalogues of DIFECA 2000 and SICAF '99 exist, the first in 37 Korean libraries [SHOWBOOKS-2612]. Five more Korean shows of 1998 to 2000 [SHOWS-KR-2612] and the official news site of ECTS 1999 and 2000 [ECTS-WEB-2612] have nothing of ours. SEK's own site has no list of the firms of 1999, and two web searches for a guide or pamphlet of the Tokyo Game Show of spring 1999 bring only reports. No demo, no beta. **Learned:** the site of a show may lie under the newspaper that held it; and a library may have the book of a show even if nobody sells it.
- ⭐ **Korea and the shows, third part (2026-12-28):** the organiser of the Tokyo Game Show names *Dispel* itself, first of nine titles in the Korean booth of 19 to 21 March 1999, and its plan shows where the booth stood; in September 1999 the game was not there [TGS99S-2612]. How Korean show demos got out [SHOWDEMOS-2612], E2Soft's press release on the take-over of Abalon [GAMEILBO-2612], the games library of the state's centre, today in Naju [KOCCA-LIB-2612], the date of the English master in *Aha! gamer* [AHAGAMER-2612], shelves that only the newspapers name [JOYWORLD-2612], and 72 more sites with demos, of which 18 answered [DEMOSITES-2612]: no demo, no beta. The article index of the National Library of Korea covers two more game magazines; one report on Tokyo we could read elsewhere, and it does not name *Dispel*; others on Tokyo and London 1999 are unread [NLK-HOWPC]. **Learned:** ask the organiser of a show for its own list before the press; ask the newspapers of the time for the kind of site; and look whose house an abbreviation is, `kosa.or.kr` makes steel.
- ⭐ **Korea and the shows, fourth part (2026-12-28):** the picture archive of the Korean press has the game hall of DIFECA 2000 from above; in front is a joint stand with the letters KGCA [NEWSBANK-2612]. They are those of the association of the makers of PC games, and by the show's list of stands no. 24 with *Dispel* most likely was part of it [KGCA-2612]. The game cannot be made out on the preview. No other picture of our shows, and none with our names. Read to the end as well: the shop game119, the games pages of 국민일보, which have the full Korean list for Tokyo in autumn 1999, and 250 pages of Enzone [JOYWORLD-2612]; Sonnori's own page on the players of its leaked show demo, some of them on the network 나우누리 [SHOWDEMOS-2612]. New on the Internet Archive from 24 to 28 December 2026: 3,571 programs and data items looked through by title, nothing of ours. No demo, no beta. **Learned:** a list of stands with numbers and one photograph explain each other; and letters on a sign are worth a search of their own.
- ⭐ **Korea and the shows, fifth part (2026-12-28):** the project owner looked into the catalogue of the library in Naju for the first time, and only briefly: it has the state centre's own video of E3 2000 and an electronic press kit from ECTS 2000 [KOCCA-LIB-2612]. So the shelf we had only inferred is real; the next visit has better words. A disc series that both earlier rounds in the National Library had missed, the monthly *Disse*, prints its contents: no *Dispel* [DISSE-2612]. In a browser we went through three films from Tokyo, one from ECTS 1999, one from COMDEX Korea '99 and the Korean pavilion at E3 2000, stopping every few seconds [SHOWS-JP-2612] [YT-SHOWS-2612]: no *Dispel*. No Japanese market had the guide of March 1999 [TGS99S-2612]. Bunjang, the National Archives and the saved pages of 일간스포츠, once more or for the first time: nothing of ours [MARKETS-2612C] [NAK-2612] [DAILIES-2611]. No demo, no beta, no patch. **Learned:** a magazine for beginners can stand on the computer shelf and still carry games; and an agent's site can show what the market itself hides from Europe.
- ⭐⭐ **Korea and the shows, sixth part (2026-12-28):** the index KGDB, asked by hand in the owner's browser, some sixty questions, every hit for 디스펠 from November 1998 to June 2001 [KGDB-2612]. The pages of *PC파워진* and *Net Power* that it named and we did not know were read in the Internet Archive's scans. **The base game had a second beta test, about March 2000** [BETA-2000]; until today our notes said that there was no trace of it. *PC Player* lists Abalon with *Dispel* on the Korean stand in London in September 1999 [SHOWS-9901]. The advertisement of June 1999 has the subtitle *Lord of Darkness*, which was dropped by August [POWERZINE-ADS-2612]. One more picture of a test build is saved, 66 in all [PRINTS-2612]. No demo, no disc, no patch.
- ⭐⭐ **Korea and the shows, seventh part (2026-12-28):** the National Library of Korea once more, and KGDB asked for DISPEL in Latin letters, for the studio's telephone number and its web address. **The first two advertisements of the game**, January and May 1999; the second one says that it was shown in Tokyo [POWERZINE-ADS-2612]. **The oldest preview**, 게임마니아 no. 1, out on 11 November 1998, five days before the announcement, is scanned whole; so are 게임매거진 and *Gamepia* with their reports on Tokyo, Los Angeles and London [NLK-SHELF-2612]. Exact pages of the reports in *PC Player*, and a list of Korean titles at E3 1999 that is still to be read [SHOWS-E3-1999]. **Two entries of ours corrected:** p. 185 of *PC Player*, June 1999, is on E3 and not on Tokyo, and the reports of April 1999 were written before the show [SHOWS-9901]. The games centre's own page in 게임파워 of June 1999, a booklet for game makers of April 1999 and a disc for the shows were looked for: no demo CD is named.
- ⭐ **Web directories, a road we had not thought of (2026-12-25, evening):** Yahoo Korea and Naver listed pages by the title of the game. *Dispel*'s own category led to Gamerpolis and GameBee [KR-DIRS-2612] [GPOLIS-2612] [GAMEBEE-2612], a list of download sites of 9 September 2001 to the places where the demo could have been offered besides E2Soft: read as far as saved, all but one, and nothing found [KR-SITES-2612]. Gamemeca's pages of the game, five states up to April 2003, never had the demo [GMECA-GAME-2612]. One line in Gamerpolis led to a Czech magazine: GameNet wrote about *Dispel* on 28 November 2000 [GAMENET-CZ-2612]. The text searches of the national libraries that let programs in: nothing, but the Norwegian one is a good tool [LIBTEXT-2612]. Lesson: one source of the time names the next; ask them for the game's neighbours too.
- ⭐ **Pages looked at, not only counted (2026-12-25, night):** some 130 magazine pages that we had known as hits of a search [KR-PAGES-2612]. Nine new pictures; the oldest one goes back to December 1998. The menu of July 2000 turned out to be the beta's of March: a picture may be older than its issue. Two screens of Abalon's next game. E2Soft's trouble with Iron Crosses at ECTS 2000. The search for *Dispel*'s own file names over all disc lists: nothing, with a control that works. Lesson: short news items carry pictures; open the page, do not only read the hit.
- **Taiwan, read on the pages (2026-12-24):** what the text recognition had garbled in July is plain on the scans. The game was announced in Taiwan on 20 December 1999 by 會宇多媒體 (Smec), Acclaim's agent there, and carried in the schedule of *軟體世界* until the end of 2000, from summer on as 封魔誌; then the rights went to T-Time [SMEC-TW-2612]. A banner on Smec's shop led to **GameBase**, the large Taiwanese site we had written off as unreachable: 636 trials, 2000-09-13 → 2002-04-29, no Dispel [GAMEBASE-2612]. Lesson: a site that numbers its pages must be read by its lists; a search for the game's name in its addresses proves nothing. **In the evening** the site's calendar of releases gave the game's number, 3632, and with it its page (no file for download in any state), its players' board of 2001–2004 and links to two more sites, 遊戲狂 and 遊戲頻道: no trial, no patch, but E2Soft's press pictures with English captions at full size and a second source for the subtitle *Lord of Darkness* [GAMEBASE-2612] [GAMEMAD-2612].
- **⭐ Chinese print, two new sources:** the weekly 电脑报 previews the game in No. 36/2001 as 《神鬼战将》 (Dispel), the earliest mainland text under the final title that we know, without a demo or a mainland publisher; its texts through 2002 say nothing more [DNB-2001]. 大众软件 has no article on the game in 54 issues, and its discs of autumn 2001 no demo [POPSOFT-2612].
- **Unofficial CD sets of 2000–2005:** *Twilight*, *Crazy Bytes*, *Best of Warez*, *Neo* and others lay on the Internet Archive unread by us and by DiscMaster; 181 items, 449 images, 555,550 paths, and since their file names are abbreviated or mere numbers, the contents lists of their menus as well; the catalogue of the *Twilight* series asked by its search. ❌ No Dispel [WAREZ-CD-2612].
- **A Korean IT company directory of 2002:** 3,859 firms, no E2Soft, no Abalon [IT-DIR-2002]. By-product: Dream Enterprise was founded on 1 June 1999, right after the last interviews with Abalon's planning director of the same name as its head [SHOWS-PEOPLE].
- **Asked and answered no:** checksum databases and Windows' own list of old programs [HASH-LOOKUP-2612]; the state portal GITISS, where Dispel is product no. 778 [GITISS-2612]. **Two Korean places with something in them:** the Netmarble Game Museum, whose inventory runs only on a screen inside [NMUSEUM-2612], and the National Archives, which list seven files of the 1999 production grants [NAK-2612]. **Two more the same afternoon:** the full text of the archive's scanned magazines, one language at a time — 688 hits for *Dispel*, all spells and dictionaries [IA-FTS-2612]; and the export portals where a Korean firm could have shown an English demo to buyers — no page of E2Soft's by its address [TRADE-2612].

## Not yet reachable (needs a human with a browser/account)

- **r/DispelRPG** — readable since 2026-11-14 through the Arctic Shift archive, nothing on the demo [REDDIT-AS-2611]; only *posting* an ask stays human. The Dispel **Discord** (`discord.gg/XCNrwvdV6R`) — blocked to automated tools; **highest‑probability holders**.
- **DCInside / Naver cafe** interactive search; **chomikuj / old‑games.ru** logged‑in search for `Dispel_Eng_Demo`.
- Korean **packaged‑game** magazine cover‑CD dumps (PC파워진, PC챔프, **게임피아/GamePia**, **PCGM**, V챔프), ~mid/late 2001 — corpus & plan in [`coverdisc-corpus.md`](coverdisc-corpus.md). (넷파워/Net Power ruled out — online‑games only.)

> When adding results, paste **exact URLs** and mark present / partial / absent. Never invent a link.

## Citation links

[AB-BOARD]: sources.md#ab-board
[E2-BOARDS]: sources.md#e2-boards
[AB-BETA]: sources.md#ab-beta
[AD-VIDEO]: sources.md#ad-video
[GMECA-ECTS]: sources.md#gmeca-ects
[GMECA-LIB]: sources.md#gmeca-lib
[E2-CDX]: sources.md#e2-cdx
[ANAKIN-DISCORD]: sources.md#anakin-discord
[E2-ENG]: sources.md#e2-eng
[E2-LIST-0310]: sources.md#e2-list-0310
[REDUMP]: sources.md#redump
[OG-RU]: sources.md#og-ru
[HELLES]: sources.md#helles
[HELLES-DL]: sources.md#helles-dl
[HELLES-13QA]: sources.md#helles-13qa
[HELLES-ROSTER]: sources.md#helles-roster
[DIFECA-2000]: sources.md#difeca-2000
[INEWS-MERGER]: sources.md#inews-merger
[LNK-MW]: sources.md#lnk-mw
[WEBRATE]: sources.md#webrate
[SWM]: sources.md#swm
[PTT-MEGA]: sources.md#ptt-mega
[CANG-247]: sources.md#cang-247
[ALI213]: sources.md#ali213
[IDG-CYBERJOY]: sources.md#idg-cyberjoy
[E2-ENG-KR]: sources.md#e2-eng-kr
[RUTEN]: sources.md#ruten
[RDR-COLO]: sources.md#rdr-colo
[ETNEWS-PARK]: sources.md#etnews-park
[KEVINO]: sources.md#kevino
[ANAKIN-BLOG]: sources.md#anakin-blog
[INST-ARCH]: sources.md#inst-arch
[ECTS-IA]: sources.md#ects-ia
[ACCLAIM-CORP]: sources.md#acclaim-corp
[GMECA-5150]: sources.md#gmeca-5150
[GH-RESZY]: sources.md#gh-reszy
[LOG]: sources.md#log
[WB-KEYWORD]: sources.md#wb-keyword
[DC-GALLERIES]: sources.md#dc-galleries
[RULIWEB-BETACD]: sources.md#ruliweb-betacd
[ANAKIN-LIVE]: sources.md#anakin-live
[BIHON-XML]: sources.md#bihon-xml
[E2-OPENDIR]: sources.md#e2-opendir
[GAMEDATA]: sources.md#gamedata
[YT-MINE]: sources.md#yt-mine
[DOBLAJE-ES]: sources.md#doblaje-es
[ABSOC]: sources.md#absoc
[PCMASTER-GR]: sources.md#pcmaster-gr
[PCGURU-HU]: sources.md#pcguru-hu
[E2-HIS]: sources.md#e2-his
[KGMA]: sources.md#kgma
[OWNER]: sources.md#owner
[PATCH140]: sources.md#patch140
[E2-PATCHES]: sources.md#e2-patches
[DISCS]: sources.md#discs
[E2-LIST-0206]: sources.md#e2-list-0206
[E2-LIST-CURVE]: sources.md#e2-list-curve
[E2-DL-LISTS]: sources.md#e2-dl-lists
[IA-SIBLINGS]: sources.md#ia-siblings
[GOL]: sources.md#gol
[PCWK-MAST]: sources.md#pcwk-mast
[DISPELRPG-TISTORY]: sources.md#dispelrpg-tistory
[NP-VASTIAN]: sources.md#np-vastian
[GMECA-5646]: sources.md#gmeca-5646
[IA-VAST]: sources.md#ia-vast
[PL-DUB]: sources.md#pl-dub
[YT-TRAILERS]: sources.md#yt-trailers
[CDA-ARCH]: sources.md#cda-arch
[SI-111]: sources.md#si-111
[NAMU]: sources.md#namu
[PCW-FTP]: sources.md#pcw-ftp
[KR-PRINT]: sources.md#kr-print
[INEWS-ACCLAIM]: sources.md#inews-acclaim
[AB-NEWS-EN]: sources.md#ab-news-en
[IA-DPL]: sources.md#ia-dpl

## Template for new entries

```
## YYYY‑MM‑DD — <source or engine> — <✅/⚠️/❌>
- Query: `...`
- Result: present / partial / absent — <what you saw: filename, size, screenshot?>
- Link(s): <exact URL(s)>
- Next: <follow‑up>
```
[SWEEP-2608]: sources.md#sweep-2608
[RUSSOBIT-NEWS]: sources.md#russobit-news
[ZETA-ISBN]: sources.md#zeta-isbn
[GMECA-ADMIN]: sources.md#gmeca-admin
[GMECA-DIFECA-PRIZE]: sources.md#gmeca-difeca-prize
[RU-PATCH101]: sources.md#ru-patch101
[KG-REVIEW]: sources.md#kg-review
[IA-CANG-ISO]: sources.md#ia-cang-iso
[IA-CNK]: sources.md#ia-cnk
[IA-SWEEP-2608]: sources.md#ia-sweep-2608
[RULIWEB-4213]: sources.md#ruliweb-4213
[P2P-2608]: sources.md#p2p-2608
[ABSOC-2]: sources.md#absoc-2
[BAHA]: sources.md#baha
[DELTA-2610]: sources.md#delta-2610
[GRAC-RATING]: sources.md#grac-rating
[MARKETS-2610]: sources.md#markets-2610
[STOREDB-EN]: sources.md#storedb-en
[IA-ES]: sources.md#ia-es
[ETNEWS-2001]: sources.md#etnews-2001
[SEC-ACCLAIM]: sources.md#sec-acclaim
[TM-2610]: sources.md#tm-2610
[E2-NONPAGE]: sources.md#e2-nonpage
[ZETA-WEB]: sources.md#zeta-web
[TTIME-WEB]: sources.md#ttime-web
[ACCLAIM-REGIONAL]: sources.md#acclaim-regional
[IA-FTS-2610]: sources.md#ia-fts-2610
[USENET-PC]: sources.md#usenet-pc
[DAUM-2000]: sources.md#daum-2000
[WEB-2610]: sources.md#web-2610
[KOCCA-WP]: sources.md#kocca-wp
[SCENE-DB]: sources.md#scene-db
[ACCLAIM-DISCS]: sources.md#acclaim-discs
[ECTS-2001]: sources.md#ects-2001
[ESOFNET-WEB]: sources.md#esofnet-web
[DREAM-WEB]: sources.md#dream-web
[CJK-OCR]: sources.md#cjk-ocr
[DAUM-CHROME]: sources.md#daum-chrome
[DEMOLAND]: sources.md#demoland
[IA-COVERDISCS]: sources.md#ia-coverdiscs
[GAMEBEST]: sources.md#gamebest
[MARKETS-2623]: sources.md#markets-2623
[IA-FULLLIST]: sources.md#ia-fulllist
[FTP-HP-2623]: sources.md#ftp-hp-2623
[DELTA-2611]: sources.md#delta-2611
[MARKETS-2611]: sources.md#markets-2611
[FTP-KR-2611]: sources.md#ftp-kr-2611
[NLK-HOWPC]: sources.md#nlk-howpc
[VGHF-E3]: sources.md#vghf-e3
[PRESS-IA-2611]: sources.md#press-ia-2611
[FTP-IA-2611]: sources.md#ftp-ia-2611
[KGPC-2611]: sources.md#kgpc-2611
[ZH-IA-2611]: sources.md#zh-ia-2611
[REDDIT-AS-2611]: sources.md#reddit-as-2611
[WEBARCH-ALT-2611]: sources.md#webarch-alt-2611
[NAVER-M-2611]: sources.md#naver-m-2611
[HANAFOS-PDS-2611]: sources.md#hanafos-pds-2611
[GMECA-LIB2-2611]: sources.md#gmeca-lib2-2611
[MARKETS-2611B]: sources.md#markets-2611b
[DELTA-2611B]: sources.md#delta-2611b
[SHOWS-9901]: sources.md#shows-9901
[SHOWS-IA-2611]: sources.md#shows-ia-2611
[SHOWS-PEOPLE]: sources.md#shows-people
[RU-DISCS-2611]: sources.md#ru-discs-2611
[E2-RELAUNCH]: sources.md#e2-relaunch
[KR-RELEASE]: sources.md#kr-release
[SHOWS-E3-1999]: sources.md#shows-e3-1999
[KOTRA-2611]: sources.md#kotra-2611
[PCWK-DISCS-2611]: sources.md#pcwk-discs-2611
[ETNEWS-ARCH]: sources.md#etnews-arch
[DAILIES-2611]: sources.md#dailies-2611
[DART-ZEUS]: sources.md#dart-zeus
[GMECA-NEWS-2611]: sources.md#gmeca-news-2611
[IA-COVER-0008]: sources.md#ia-cover-0008
[GMECA-REV]: sources.md#gmeca-rev
[AB-CDX]: sources.md#ab-cdx
[DIFECA-2001]: sources.md#difeca-2001
[KAMEX-0001]: sources.md#kamex-0001
[HIDDEN-2611]: sources.md#hidden-2611
[GMECA-PRE-2611]: sources.md#gmeca-pre-2611
[GMECA-BBS-2611]: sources.md#gmeca-bbs-2611
[IA-COVER-9804]: sources.md#ia-cover-9804
[IA-WIDE-2611]: sources.md#ia-wide-2611
[IA-FLYINGSB]: sources.md#ia-flyingsb
[IA-CHINESE-2611]: sources.md#ia-chinese-2611
[IA-CDROMS-2611]: sources.md#ia-cdroms-2611
[SHOWS-2012]: sources.md#shows-2012
[MARKETS-2612]: sources.md#markets-2612
[IA-KOREAN-2612]: sources.md#ia-korean-2612
[DELTA-2612]: sources.md#delta-2612
[MARKETS-2612B]: sources.md#markets-2612b
[KR-PROGREG-2612]: sources.md#kr-progreg-2612
[IA-PACKED-2612]: sources.md#ia-packed-2612
[DISCMASTER-2612]: sources.md#discmaster-2612
[FTP-LIB-2612]: sources.md#ftp-lib-2612
[IGROMANIA-0109]: sources.md#igromania-0109
[INFOREG-RU]: sources.md#inforeg-ru
[RU-WEB-2612]: sources.md#ru-web-2612
[KULTCDS-2612]: sources.md#kultcds-2612
[VOGONS-2612]: sources.md#vogons-2612
[STAFF-2612]: sources.md#staff-2612
[NLK-DISCS-2612]: sources.md#nlk-discs-2612
[CN-WEB-2612]: sources.md#cn-web-2612
[YT-SHOWS-2612]: sources.md#yt-shows-2612
[GMECA-DB-2612]: sources.md#gmeca-db-2612
[DAUM-CAFE-2612]: sources.md#daum-cafe-2612
[SINA-DEMOS-2612]: sources.md#sina-demos-2612
[SOHU-2612]: sources.md#sohu-2612
[BETA-2000]: sources.md#beta-2000
[DISC-UNUSED]: sources.md#disc-unused
[AB-NEWS-2001]: sources.md#ab-news-2001
[GH-BUTCH]: sources.md#gh-butch
[BIGKINDS-2612]: sources.md#bigkinds-2612
[IA-MEDIATYPE-2612]: sources.md#ia-mediatype-2612
[HU-DISCS-2612]: sources.md#hu-discs-2612
[RO-DISCS-2612]: sources.md#ro-discs-2612
[CEE-LABELS-2612]: sources.md#cee-labels-2612
[HASH-LOOKUP-2612]: sources.md#hash-lookup-2612
[GITISS-2612]: sources.md#gitiss-2612
[NMUSEUM-2612]: sources.md#nmuseum-2612
[NAK-2612]: sources.md#nak-2612
[IA-FTS-2612]: sources.md#ia-fts-2612
[TRADE-2612]: sources.md#trade-2612
[LEVEL-TR-2612]: sources.md#level-tr-2612
[TR-DISCS-2612]: sources.md#tr-discs-2612
[SW-GAP-2612]: sources.md#sw-gap-2612
[IA-CAP-2612]: sources.md#ia-cap-2612
[DNB-2001]: sources.md#dnb-2001
[POPSOFT-2612]: sources.md#popsoft-2612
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
[CN-MAGS-2612]: sources.md#cn-mags-2612
[CFAN-2612]: sources.md#cfan-2612
[JJSOFT-2612]: sources.md#jjsoft-2612
[CONSOLE-2612]: sources.md#console-2612
[MAPS-2612]: sources.md#maps-2612
[EARLYPICS-2612]: sources.md#earlypics-2612
[LEFTOVERS-2612]: sources.md#leftovers-2612
[PICS-1999-2612]: sources.md#pics-1999-2612
[ENGLISH-9910-2612]: sources.md#english-9910-2612
[SLIDES-1999-2612]: sources.md#slides-1999-2612
[ECTS-PRESS-2612]: sources.md#ects-press-2612
[OCR-SCRIPT-2612]: sources.md#ocr-script-2612
[PORTALS-2612]: sources.md#portals-2612
[DISC-DATES-2612]: sources.md#disc-dates-2612
[EDITIONS-2612]: sources.md#editions-2612
[ES-WORKFILES-2612]: sources.md#es-workfiles-2612
[KR-LIVE-2612]: sources.md#kr-live-2612
[EXPORT-AID-2001]: sources.md#export-aid-2001
[GAMETIME-2612]: sources.md#gametime-2612
[DREAM-NEWS-2612]: sources.md#dream-news-2612
[WORLD-NEWS-2612]: sources.md#world-news-2612
[RATINGS-2612]: sources.md#ratings-2612
[SIZES-2612]: sources.md#sizes-2612
[KGDI-GUIDE-2003]: sources.md#kgdi-guide-2003
[HANANET-2612]: sources.md#hananet-2612
[KR-PROVIDERS-2612]: sources.md#kr-providers-2612
[VASTIAN-WEB-2612]: sources.md#vastian-web-2612
[GPOWER-ADS-2612]: sources.md#gpower-ads-2612
[KGA-2000]: sources.md#kga-2000
[SI-DISCS-2612]: sources.md#si-discs-2612
[BALTIC-2612]: sources.md#baltic-2612
[BALTIC-LIBS-2612]: sources.md#baltic-libs-2612
[GREECE-2612]: sources.md#greece-2612
[LV-PRESS-2612]: sources.md#lv-press-2612
[DEMO-SHOTS-2612]: sources.md#demo-shots-2612
[PRINTS-2612]: sources.md#prints-2612
[GREPO-2612]: sources.md#grepo-2612
[COLO-BETA-2612]: sources.md#colo-beta-2612
[AB-MULTI-2612]: sources.md#ab-multi-2612
[IMG-CDX]: sources.md#img-cdx
[KR-DIRS-2612]: sources.md#kr-dirs-2612
[GAMEBEE-2612]: sources.md#gamebee-2612
[GPOLIS-2612]: sources.md#gpolis-2612
[GMECA-GAME-2612]: sources.md#gmeca-game-2612
[KR-SITES-2612]: sources.md#kr-sites-2612
[GAMENET-CZ-2612]: sources.md#gamenet-cz-2612
[LIBTEXT-2612]: sources.md#libtext-2612
[KR-PAGES-2612]: sources.md#kr-pages-2612
[OGRU-2612]: sources.md#ogru-2612
[ONGAME-2612]: sources.md#ongame-2612
[NLK-SHELF-2612]: sources.md#nlk-shelf-2612
[REDUMP-INFO-2612]: sources.md#redump-info-2612
[XTREMPC-2612]: sources.md#xtrempc-2612
[KR-EXTRAS-2612]: sources.md#kr-extras-2612
[IA-UNDATED-2612]: sources.md#ia-undated-2612
[IA-SERIES-2612]: sources.md#ia-series-2612
[IA-YEARSETS-2612]: sources.md#ia-yearsets-2612
[AB-SITE-2612]: sources.md#ab-site-2612
[DEMO-PORTALS-2612]: sources.md#demo-portals-2612
[GMECA-FILMS-2612]: sources.md#gmeca-films-2612
[ETNEWS-DAYS-2612]: sources.md#etnews-days-2612
[EARLY-DISCS-2612]: sources.md#early-discs-2612
[NETPOWER-0007-2612]: sources.md#netpower-0007-2612
[POWERZINE-0007-2612]: sources.md#powerzine-0007-2612
[PATCH-DISCS-2612]: sources.md#patch-discs-2612
[POWERZINE-WEB-2612]: sources.md#powerzine-web-2612
[MARKETS-2612C]: sources.md#markets-2612c
[POWERZINE-ADS-2612]: sources.md#powerzine-ads-2612
[DISC-IMAGES-2612]: sources.md#disc-images-2612
[KGDB-2612]: sources.md#kgdb-2612
[NLK-GAMES-2612]: sources.md#nlk-games-2612
[BUILDS-2612]: sources.md#builds-2612
[LIBCAT-2612]: sources.md#libcat-2612
[MUSEUMS-2612]: sources.md#museums-2612
[AUDIT-2612]: sources.md#audit-2612
[SHELF-2612]: sources.md#shelf-2612
[EGAMEZ-2612]: sources.md#egamez-2612
[DISCDB-2612]: sources.md#discdb-2612
[LATER-DISCS-2612]: sources.md#later-discs-2612
[CDDB-2612]: sources.md#cddb-2612
[WEBTEXT-2612]: sources.md#webtext-2612
[MAGWEB-2612]: sources.md#magweb-2612
[PROTO-ARCHIVES-2612]: sources.md#proto-archives-2612
[TOEMA-2612]: sources.md#toema-2612
[PATCH-ARCHIVE-2612]: sources.md#patch-archive-2612
[NFO-2612]: sources.md#nfo-2612
[SCANS-2612]: sources.md#scans-2612
[PC101-2612]: sources.md#pc101-2612
[REDUMP-DISCS-2612]: sources.md#redump-discs-2612
[PCGA-2612]: sources.md#pcga-2612
[TOSEC-2612]: sources.md#tosec-2612
[DISC-FACES-2612]: sources.md#disc-faces-2612
[PIPER-2612]: sources.md#piper-2612
[CCFORUM-2612]: sources.md#ccforum-2612
[POWERZINE-9909-2612]: sources.md#powerzine-9909-2612
[GAMEEXPO-2000]: sources.md#gameexpo-2000
[SHOWS-KR-2612]: sources.md#shows-kr-2612
[SHOWS-JP-2612]: sources.md#shows-jp-2612
[AOZORA-2612]: sources.md#aozora-2612
[SEGOZONE-2612]: sources.md#segozone-2612
[TW-VER-2612]: sources.md#tw-ver-2612
[DIFECA-SITE-2612]: sources.md#difeca-site-2612
[SHOWBOOKS-2612]: sources.md#showbooks-2612
[ECTS-WEB-2612]: sources.md#ects-web-2612
[TGS99S-2612]: sources.md#tgs99s-2612
[SHOWDEMOS-2612]: sources.md#showdemos-2612
[GAMEILBO-2612]: sources.md#gameilbo-2612
[KOCCA-LIB-2612]: sources.md#kocca-lib-2612
[AHAGAMER-2612]: sources.md#ahagamer-2612
[JOYWORLD-2612]: sources.md#joyworld-2612
[DEMOSITES-2612]: sources.md#demosites-2612
[NEWSBANK-2612]: sources.md#newsbank-2612
[KGCA-2612]: sources.md#kgca-2612
[DISSE-2612]: sources.md#disse-2612
