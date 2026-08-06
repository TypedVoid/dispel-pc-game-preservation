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
  - **Soft World 軟體世界 (TW)**: Dispel 中文版 announced **Apr/May 2000** under the **宇多媒體** distributor block; scheduled **Jan/Feb 2001**; released as 神鬼戰將 with coverage in **#150 (Oct 2001)** printing `www.e2soft.com` [SWM]. → TW publisher candidate identified; possible early alternate Chinese title (garbled OCR — verify against scan pages).
  - **CD-Action 5/99 (PL)**: demo column covers **Lamentation Sword** — "udostępniają ją … E2Soft i Trigger Soft" [CDA-ARCH] → maps patch codename `trigger` → **Trigger Soft**; proves E2Soft demos reached Polish coverdiscs in 1999. **CDA 2000–2002 = zero Dispel/E2Soft** (meaningful negative).
  - **Страна игр #111 (RU)**: E2Soft hit = **Droiyan** review (Russobit-M) [SI-111] — sibling context only.
  - "daemonlon" full-text = only 19th-century OCR noise; negative.
- **Wayback CDX**: `acclaim.com`/`acclaim.net` have **zero** dispel-named URLs (URL-level check only — page-text can't be CDX-searched); softking/toget TW portals: 0 (files behind numeric IDs — weak negative).
- **Chrome pass**: namu.wiki article read in full (adds: KR package bonus = 2 character art sheets + world map; no demo/beta mention) [NAMU]; **Naver blocked by extension policy**; Daum 디스펠 데모 = empty; DCInside 디스펠 아발론 = unrelated noise.
- **6-agent workflow sweep** (lore-terms, KR, PL/RU warez archives, FTP/open-dir, CJK, Western press) launched — results pending.

## 2026-07-27 — 6-agent workflow, part 2 (lore-EN + Korean finders returned) — ✅✅ major recoveries

- **✅ RECOVERED: the PC파워진 1999-09 cover-CD trailer** — on YouTube as *"Dispel - First Trailer - PC POWER ZINE September 1999"* (Fureksu Clips) [YT-TRAILERS]. **✅ RECOVERED: the Polish "Prolog" cinematic trailer** (PC World Komputer jubilee 2001; 2 independent uploads; first-party trace = PC World's dead `ftp/pobierz/gry/928.html` page [PCW-FTP]).
- **Beta identified**: Anakin's own 2008 blog documents his **Dispel multiplayer beta CD v1.0** with photos + provenance (E2Soft acquaintance; test CDs to selected owners; retail v1.3 "completely reprogrammed") [ANAKIN-BLOG]; he also holds a **Mirror War: Silver Woman beta CD**. Print corroboration of an *earlier single-player* closed beta: PC파워진 2000-03 "1차 베타 테스트 총정리" [KR-PRINT].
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
- **wiki.redump.org is defunct** (Apache 404 on all paths) — the PC Zone (UK) coverdisc list is gone from there; retry via Wayback or forum.redump.org someday.
- Bottom line of the whole 22-agent sweep: **zero Western-side footprint of the Acclaim deal** (Korean-side sources remain the only documentation) and **zero trace of the demo bytes on the indexable web** — the demo hunt now rests on humans (Fureksu Clips, mirubackup1, Discord/butcherabsol, KGMA curator, Doogi, danny5417, 怀旧藏经阁, the dispel.cba.pl maintainer (P6)) and dormant servers (IDG `download.idg.pl` — poll for `dispel.avi`).

## 2026-07-31 — deep dig #6: KR auctions (big box / Colosseum beta), Anakin re-read, ex-staff leads — mostly ❌ market, ✅ leads

- **Korean auctions for the KR big box: negative across the board** — KOBAY live search 0 (both categories), Bunjang 0, Google sweeps show no sale traces; 중고나라 web domain dead (cafe needs Naver account). Watch-list + big-box ID checklist added to [`marketplaces.md`](marketplaces.md). Wayback is a weak vector here (auction titles don't live in URLs; listings JS-rendered).
- **Colosseum beta CD: no second copy ever documented/sold.** The r/DispelRPG wiki *already runs* "SEARCH FOR LOST MEDIA: Dispel Colosseum BETA" (beta 01/2001, public 04/2001) and asks for exactly the disc Anakin holds [RDR-COLO].
- **Anakin's post re-read in full** [ANAKIN-BLOG]: the beta CD **still installed and ran in 2008** (v1.0 title screen) → current "damaged" = ongoing disc rot → **imaging is time-critical** *(⚠️ superseded 2026-08-05: recovery declined by the holder; disc no longer reads — see [ANAKIN-DISCORD])*. Photos document 4 discs (2 game + retail multi v1.3 + beta v1.0). He "spoke with the maker's side" back then → the acquaintance trace runs through Anakin himself. Comments incl. a 2023 Polish "Można odkupić?" comment *(commenter → private P7)*.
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

- **Fureksu Clips closed as a lead** — owner's call (context → private P8); nothing more to obtain beyond the already-recovered videos.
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
- Also closed this day (logged above/dead-ends): OASIS (0 for everything), Usenet han.rec.games (coverage starts 2003), KR/TW/CN portal URL-sweeps, base-game beta board (401-only [AB-BETA]), E2Net client binaries (never archived).

**Net read:** era Dispel conversation lived in exactly three places — **abalonet's koinboard** [AB-BOARD], the **HelleS guild ecosystem** [HELLES], and print [KGMA] — and all three are now fully mined. Community archaeology is **done**; everything further runs through people (outreach) and backups (Zeus/KOCCA).

## 2026-08-05 — deep dig #16: build forensics, the base-game beta dossier, 신경민, photo analysis, paper-trail OSINT — ✅ multiple *(ran concurrently with #15's miners)*

- **Patch build forensics** (ZIP internals of our mirrored SFX archives): 1.31 content freeze **2000-06-26** (files 05-09→06-26 ⇒ ~Jul-4 release, closing the triangle with the 자료실 upload); **1.41 built 2001-03-29** (adds `MonsterInGame/`); **1.42 built 2001-05-17** (7 months before its first capture); e2soft ≡ HelleS copies identical down to internal timestamps [E2-PATCHES]. Full patch file-inventory recorded (Event\*.scr quest scripts, dialogs, DBs) as verification reference.
- **The base game's closed beta (1차 베타) fully dossiered** [AB-BETA] [KGMA]: recruitment **1999-12-27** (homepage), test window **2000-01-21→02-13**, "98% of system bugs fixed", bug pipeline = the **password-protected `/beta/` board** (sole Wayback trace = a 401 capture, 2000-05-06); the wrap-up article (PC파워진 2000-03 pp.166-167) prints **screens of the beta build** — its only known imagery. Both betas (SP + Colosseum CD-R) now share one dossier and one witness circle ([`../lost-media/03-beta.md`](../lost-media/03-beta.md)).
- **달팽이 identified: 신경민 (Shin Kyung-min)** — PC파워진's Colosseum review byline (2001-04 p.260) matches his board e-mail; a multi-year 파워진 writer (5 issues 2001–2004) [KGMA] [AB-BOARD]. The review also records the multiplayer patch **exceeded 400 MB** (why it shipped as a CD).
- **Colosseum/E2넷 print pack** [KGMA]: official ads branded **E2NET** (2001-01, phone 02-3142-6886) + the mail-out ad (*"따로 팔지 않습니다"*, distribution from Jan 2001); E2넷 service history from Oct-1999 announcements (own server, 100 concurrent, Dispel rooms 4→8). **E2소프트 spelling sweep** (200-hit cap): brand "E2 소프트" vs legal (주)이투소프트; earliest print mention pushed to **PC챔프 1998-12** ("신생업체 아발론… 디스펠").
- **Photo forensics of the beta set** (all 8 images read visually; README rewritten): the patcher installs to `C:\Program Files\Dispel\Map\Multi\`; **v1.0 vs v1.3 title screens side by side**; the beta disc is **factory-printed-looking** while a separate hand-labelled green CD-R appears — media question 1.8c for Anakin; photos `_05`/`_08` = **our own retail edition running** (documentation win); `_07` unrelated. Fraps on the taskbar ⇒ a 2008 **video recording** of the beta may exist (ask).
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
- **Western-channel sweep — decisive negative with one calibration** [LOG] [IA-SIBLINGS]: 3DGamers (`/games/dispel/` = no such dir), GamersHell, Avault, DemoNews, ed2k-era link sites (jigle/ShareReactor/FileMirrors; FileDonkey `search/dispel` = 302-only), the Western "Game Patches D" archive (Droiyan yes, **Dispel no**), and **Blue's News' full 1996→2026 archive: 30 "Dispel" hits, all the English verb, zero the game** — *calibration: "Droiyan" also scores 0 there, so Blue's ignored the KR-import scene generally*. FilePlanet/MegaGames domains too big for CDX regex (method limit), but IA's FilePlanet mirror collection has **0 dispel items**. GameFAQs: KR-only entry, empty board. **Conclusion hardened: the English demo was never distributed through any Western channel — e2soft.com member-downloads only ⇒ holders are Korean (+ the era's individual downloaders); outreach priority stays KR + co-travellers.**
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
- **Round 3 battery** [LOG] [GMECA-5646]: (a) **Gamemeca's LIVE era-article archive works** (`search.php?q=…&mode=all`; era gids resolve) — recovered the **Colosseum beta-start news (2001-01-22): beta CDs already mailed ≤01-22, E2Net beta service from 01-29** ⇒ precise dating written into [`../lost-media/03-beta.md`](../lost-media/03-beta.md) + master timeline; also live: the 2000-04-15 preview crediting 이상균 as production lead. (b) A **Gamemeca 숨은힌트 Dispel walkthrough section** (9 pages, `sumhint/…/dispel_*.htm`, 2003 captures) — same text family as the PC파워진 guide; recoverable, low priority. (c) **KGMA roster check**: `PC플레이어` and `게임정보` ARE in the corpus — their zero 디스펠 hits mean unscanned issues or no coverage (lead corrected). (d) **ftp.e2soft.com / ftp.abalonet.com / pds|file|download.e2soft.com: zero captures ever** (dead-ends). (e) **Redump PC dat grep** (no login needed, 13.8 MB): full verified **Droiyan (Germany) 12-track dump exists**; no Dispel entry. (f) Host-guess round 2: only modern homonyms.
- **COLOR_555/565 — closed as disc-documented fact** [DISCS]: reading our Colosseum CD's configs directly (drive F:) — `Dispel.lst` sections are literally **`[COLOR_555]` / `[COLOR_565]`** (the twin trees are color-mode variants by the installer's own naming; the RGB reading is no longer an inference) and `Initial.ini` gives **`PATCH_NAME=DISPEL MULTI,1.30`** (retail Colosseum = Multi v1.30 ⇒ explains the title screen's "Version 1.3" vs the beta's 1.0). `DispelMulti.exe` strings: Winsock + "E2 Net" but **no hard-coded server host** — the E2NET endpoint stays unknown.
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

## Not yet reachable (needs a human with a browser/account)

- **r/DispelRPG** + the Dispel **Discord** (`discord.gg/XCNrwvdV6R`) — blocked to automated tools; **highest‑probability holders**.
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
[ANAKIN-BLOG]: sources.md#anakin-blog
[IA-VAST]: sources.md#ia-vast
[PL-DUB]: sources.md#pl-dub
[YT-TRAILERS]: sources.md#yt-trailers
[CDA-ARCH]: sources.md#cda-arch
[SI-111]: sources.md#si-111
[NAMU]: sources.md#namu
[YT-TRAILERS]: sources.md#yt-trailers
[PCW-FTP]: sources.md#pcw-ftp
[ANAKIN-BLOG]: sources.md#anakin-blog
[KR-PRINT]: sources.md#kr-print
[INEWS-ACCLAIM]: sources.md#inews-acclaim
[AB-NEWS-EN]: sources.md#ab-news-en
[PL-DUB]: sources.md#pl-dub
[IA-DPL]: sources.md#ia-dpl

## Template for new entries

```
## YYYY‑MM‑DD — <source or engine> — <✅/⚠️/❌>
- Query: `...`
- Result: present / partial / absent — <what you saw: filename, size, screenshot?>
- Link(s): <exact URL(s)>
- Next: <follow‑up>
```
