# LOST: Dispel English Demo (`demo00013`) — PRIMARY TARGET

The single most-wanted artifact of this project: the official **English playable demo** of *Dispel*, distributed from E2Soft's website in 2001 — very likely produced for the **Acclaim** Western-publishing deal [E2-HIS]. Source IDs resolve in the [source registry](../research/sources.md).

## Identification (from the archived E2Soft download listing) — [E2-LIST-0202]

| Field | Value |
|---|---|
| Listing title | **디스펠 영문 데모버젼** — "Dispel English demo version" |
| Displayed filename | `Dispel_Eng_D...` (truncated in the table) → **`Dispel_Eng_Demo.exe`** (inferred; `.exe` vs `.zip` unconfirmed — the info page was also login-gated) |
| File size | **349 MB** |
| Upload date | **2001-09-25** |
| Download count | **174** (2001-12) → 484 → 681 → 947 → 997 → 1,066 → **1,093** (2003-10) — all 7 archived snapshots [E2-LIST-CURVE]; fastest uptake Dec-2001→Feb-2002; **over a thousand potential holders** |
| E2Soft internal ID | **`demo00013`** (seq 12, category `down01`) |
| Original download gate | `http://www.e2soft.com/kr/download/download.html?id=demo00013&seq=12&sub_code=down01` |
| Original file path (pattern) | `http://www.e2soft.com/kr/download/demo/demo00013_<slug>.exe` |

Sibling files confirm the naming scheme: `demo00016_setup.exe`, `demo00017_excalibug.exe` [E2-DEMO404]. So Dispel's physical file was almost certainly `demo00013_dispel.exe` (or similar slug), while the **user-facing** name was `Dispel_Eng_Demo.exe`. The ID↔title mapping is anchored by `demo00017_excalibug.exe` (see [`../research/wayback-e2soft.md`](../research/wayback-e2soft.md)).

## Why it is lost (and not on the Internet Archive)

1. The download went through `download.html`, which **required a logged-in E2Soft membership** — the archived handler is a 182-byte JavaScript alert: *"회원으로 로그인을 해 주십시요"* ("Please log in as a member") [E2-GATE].
2. The Wayback crawler could therefore never follow the link to the file.
3. The only direct captures of `/kr/download/demo/…exe` URLs are **HTTP 404** — `demo00013_*.exe` was never captured at all [E2-DEMO404].

⇒ The 349 MB demo binary was **never archived** and must be recovered from a **third party**. Full evidence chain: [`../research/wayback-e2soft.md`](../research/wayback-e2soft.md).

## Why an English demo exists at all — the Acclaim deal [E2-HIS]

E2Soft's own company history lists a **Dispel export contract with Acclaim** and export contracts for **Greece, Poland, Russia, Spain, China, Taiwan**. The 2001-09-25 upload batch (Dispel + Droiyan 2 + War of Mirror, all "영문 데모" [E2-LIST-0202]) is best read as the **international/export promo wave**. The Western release never shipped — which makes the demo **very likely the only English build ever produced** [OG-RU]. *(Nuance, 2026-10-07: English game **text** — at least the shop and inn database — was produced and handed to the Taiwanese and Spanish licensees [STOREDB-EN]; whether a complete English build existed besides the demo is open.)* That both raises its historical value and points the hunt West. *(2026-10-08: E2Soft did **not** exhibit at ECTS 2001, three weeks before the upload; Mirror War and a Droiyan title were shown there by other Korean firms [ECTS-2001].)* *(2026-10-21: nor at E3 2001 [ECTS-2001] — E2Soft had no show presence in 2001, so the September batch was not booth material.)*

## English game data existed — and travelled (2026-10-07) — [STOREDB-EN]

The Taiwanese (Aug 2001) and Spanish (2002) localisers both translated over an **English** `STORE.DB`, the shop and inn database. Their leftovers agree byte for byte and give back **105 English lines** ([`../found-media/recovered/store-db-english-remnants.tsv`](../found-media/recovered/store-db-english-remnants.tsv)). The Polish and Russian translators still worked from Korean. What follows for the hunt:

**Extended 2026-10-08:** a three-layer comparison against the Korean original shows the English layer in **33 fixed-record data files**, not one: shop and inn lines, NPC names and roles (*woodcutter*, *owner of weapon shop*, *herb collector*, *minstrel*, *Shereg King*), weapons and armour, quest and healing items, map objects (signboards, locked doors, statues, gates) — 564 more fragments in [`../found-media/recovered/english-data-remnants.tsv`](../found-media/recovered/english-data-remnants.tsv) [STOREDB-EN]. So the licensees received a **fully English database**. The dialogue scripts are plain text files rewritten whole, so whether they existed in English cannot be tested this way. **Dated:** the English layer sits on 1.31-era data (June 2000 or later), the window of the English master delivered to Acclaim; the Polish and Russian files never had it; a field-by-field concordance (English fragment beside the Korean, Polish, Spanish and Chinese string) is in [`../found-media/recovered/english-data-concordance.tsv`](../found-media/recovered/english-data-concordance.tsv) [STOREDB-EN].

1. English data was **in licensees' hands by August 2001**, a month before the demo went online — at least two licensees, probably three (the Greek licensee was to be supplied from July 2001 [ETNEWS-2001]). Each localisation team is a possible holder of English text files or an English build (search plan 2b/2c below).
2. **New identification keys.** A genuine English build or demo must contain these lines in full, e.g. *"…there is a room at 23GOLD. How's that?"* or *"…may the Goddess of Fortune be with you."* A hit on them in anything other than the TW/ES game files points to the English data line.
3. **Unchanged:** the demo's executable and its English UI sprites are not recoverable from anything we hold.

## Cross-corroborated negatives (July 2026 sweeps) — [LOG]

**Western footprint, re-checked 2026-10-08:** Acclaim's regional sites (331 archived pages) [ACCLAIM-REGIONAL], English-language Usenet `comp.sys.ibm.pc.games.*` (~987k messages, 1993–2013) [USENET-PC], magazine OCR on archive.org [IA-FTS-2610] and the open web for the recovered English lines [WEB-2610] — no trace of Dispel as an Acclaim title or of anyone who played the English build. Also negative: Acclaim's own press media of 2000–02 [ACCLAIM-DISCS], the scene release databases [SCENE-DB] and the Korea Game White Papers [KOCCA-WP]. Also negative: E2Soft's Western PR (WWII only, Spain included) [IA-FTS-2610], and the sites of eSofnet and of Dream Enterprise [ESOFNET-WEB] [DREAM-WEB]. **Asia, 2026-10-21:** Taiwanese (Soft World 2001) and mainland (CFAN 2000) magazine OCR, read with spaced characters, shows previews and release blurbs but no trial on any disc [CJK-OCR]; Daum cafes and blogs have no trace of the English demo [DAUM-CHROME]. **Korea's main demo mirror, 2026-10-21:** DemoLand did not carry the English demo between September 2001 and February 2002, although it carried Korean demos of 150–235 MB [DEMOLAND]; the English E3 2001 demo of *Arcturus*, by contrast, reached Softpedia — Wizardsoft exhibited at E3 2001, E2Soft did not [WEB-2610].

Multiple independent sweeps (Korean web; file-search/FTP/Polish; China/Taiwan/Russia; Western mirrors/coverdisc/P2P; two agent deep-dives) all concluded: **the demo is on no indexable source**. Exact strings `demo00013` and `Dispel_Eng_Demo` return **zero** hits anywhere. Specifically ruled out:

- **archive.org** — only full-game items (PL/ES) [IA-DPL] [IA-ES]; coverdisc collections: 0 hits; the only "e2soft" item is Vastian Online [IA-VAST]. **2026-10-23:** 11,604 disc images / archives in 6,280 IA items (cover discs 2001–04, undated items, Korean software incl. the full Gamepia and PCGM runs, demo discs) read file by file — no batch file by name or by size [IA-FULLLIST].
- **Era download mirrors** (3D Gamers, FilePlanet, download.com, GamersHell, Worthplaying, FileFront…) — no Dispel entry in their Wayback CDX [LOG].
- **PC파워진 cover discs Oct 2001 → Feb 2002** — disc guides read on the scans (2026-10-08): no Dispel or English demo; the only E2Soft demo is the Korean Excalibug trial (Dec 2001) [KGMA].
- **Korean coverdisc corpus on archive.org** — ISO directory triage of every PCGM + GamePia issue held in the corpus for **Oct 2001 → Feb 2002** (16 discs; GamePia Sep-2001 closed via printed scans, PCGM has no Sep-2001 item): **no `DISPEL` folder** ([`../research/coverdisc-corpus.md`](../research/coverdisc-corpus.md)); 넷파워/Net Power ruled out (online-games-only) [IA-COVERDISCS].
- **Redump** — catalogues the **Spanish retail 2-CD set** (discs 127429/127430) and the Russian *Чернокнижник* retail disc, but **no demo of any kind** [REDUMP].
- **r/DispelRPG wiki** — catalogues every release/patch/tool [RDR-WIKI], runs its own lost-media hunts [RDR-COLO], lists **no demo**.
- The English host `abalonet.com` — its "download" banner pointed to `dispel_ad4.zip`, captured only as 404 (identified 2026-08-04 as the official **13 MB ad video** [AD-VIDEO], not the demo) [AB-CDX].

## Where it might still exist (search plan, ordered by estimated likelihood)

0. **The preservation community (highest probability).** The people who already saved the patches, ISOs and sites — see **[`../research/community.md`](../research/community.md)**: the Dispel **Discord** (the community's de-facto file stash [RDR-WIKI]), **butcherabsol** [GH-BUTCH], the Korean preservationist **mirubackup1** [IA-MIRU], **Doogi** [DOOGI], old-games.ru collectors [OG-RU]. Post a precise request citing `demo00013` / `Dispel_Eng_Demo.exe` / 349 MB / 2001-09-25.
1. **Personal/collector storage** — **1,093 downloads happened** by Oct 2003 [E2-LIST-CURVE] (484 of them by Feb 2002 [E2-LIST-0202]); old HDDs, CD-Rs, backups. Korean retro communities are the door (DCInside lost-media gallery, cafes).
2. **Magazine cover discs.** (a) **Korean**: the un-archived **PC파워진** 2001 cover-CDs — the one magazine that demonstrably covered Dispel [KGMA]; (b) **European, Acclaim-era angle** [E2-HIS]: UK/PL/ES/**GR** discs 2001–2004 — **the archived IA coverdisc corpus is now probed negative on both sides of the release window**: 256 items for 2001-09→2002-06 (2026-08-05) plus **170 items for 2002-07→2004-06, incl. 51 Spanish-language discs around the March-2003 ES release** (2026-08-06); 19 packed items unprobeable — [tool](../tools/ia_coverdisc_triage.py). This sub-lane therefore lives only in **discs IA doesn't hold** and physical collections. The archived PCGM/GamePia corpus was already negative earlier [LOG].
2b. **The Spanish licensee (new 2026-09-14).** Zeta Multimedia's TITANIUM line = exactly the three games of the English-demo batch (Dispel, Mirror War, Droiyan II; published 01-04-2003) [ZETA-ISBN]. A licensee evaluating three Korean titles in 2001–02 was sent English builds or demos; former Zeta multimedia staff (named in [DOBLAJE-ES]) and the Spanish localisation chain are a **non-Korean door** to an English master or demo ([`../research/manual-tasks.md`](../research/manual-tasks.md) 1.13/1.15/1.23). **Confirmed 2026-10-07:** Zeta's translator worked over the English `STORE.DB` [STOREDB-EN].
2c. **The Taiwanese and Greek licensees (new 2026-10-07).** 光譜資訊 also translated from the English data [STOREDB-EN]; its 2001 localisation staff are a second non-Korean door (manual-tasks 1.24). The Greek licensee 벤더스인터액티브, to be supplied from July 2001 [ETNEWS-2001], would have received the same package.
3. **ECTS / E3 / TGS press kits & preview discs** — shows confirmed [AB-NEWS-2000] [E2-HIS]; Acclaim-era promo may carry the build or a trailer. Hunt auctions ([`../research/marketplaces.md`](../research/marketplaces.md)).
4. **Split multi-part uploads** — 349 MB was huge for 2001; it may have been re-hosted split into RAR parts (`.rar/.r00…` or 50–100 MB `.001` chunks) on one-click hosts and linked from forums. No trace found yet [LOG].
5. **Korean shareware/PDS mirrors & webhards** — 자료실 archives that mirrored E2Soft demos. Direct search is effectively impossible today (closed, login/본인인증-gated) — reachable only via Korean community members [LOG].
6. **Foreign-language releases** — a Russian *Чернокнижник* or Taiwan *神鬼戰將* disc may contain related promo material; the Taiwan release is now preserved (we hold an ISO; live mirrors exist [PTT-MEGA]) — check its discs for promo extras.
7. **Co-traveller demos** — the Droiyan 2 (`demo00012`) and War of Mirror (`demo00015`) English demos were uploaded the same day [E2-LIST-0202]; a collection containing one likely contains Dispel. **2026-10-08:** Mirror War's sequel went to **eSofnet** (Korea 2001-12, Germany 2002) [ESOFNET-WEB] [IA-FTS-2610], so English Mirror War material may also have passed through eSofnet (inference). **2026-10-21:** the batch *was* mirrored by a third party — Game Best listed its Korean Mirror War demo on 2001-09-26, one day after the upload — but Game Best, which mirrored E2Soft's Korean demos as they appeared (Mirror War 2001-09-26, Taejo Wanggun 2002-04-12, Vastian 2002-12), never listed Dispel or any English demo of the batch, and DemoLand carried neither [GAMEBEST] [DEMOLAND].

## Identification vocabulary — the demo's expected English strings [E2-ENG]

Recovered 2026-08-05 from E2Soft's own English marketing site (built Aug 2000 for the export push): the **official English romanizations** any genuine English build would carry. Useful two ways — (a) grep a candidate file's strings, (b) search the web for pages that could only have come from someone who *played* it:

> Kingdoms **DEAMONLON / DAEMONLON / DAEMONON** (all three spellings official), **AESH**, **YAMM/YAEM**, **SHEREG**, continent **DMAN**, capital **NAHASHI**; hero **ADON** *(pre-release name only — the shipped game lets the player name the hero)*, resistance leader **SHEM**, god **Haras**; characters **Shyas Hearon, Unkus Toom, Hera Toom, Haren Galluc, Jin Monan, Hak Millian, Bandal Pronto, Parchen Mute, Fredric Aesh, Kasra Aesh, Ronin Galluc, Yass Hen, Razkel**.

**Second spelling family — the in-game one (added 2026-08-06)** [GAMEDATA]: the retail data files carry their own romanizations, which differ from the marketing site's. Grep candidates for **both**: *Casra Aesh · Palchen Mute · Gin Monen · Hak Milan · Hara Tume · Haren Galuc · Bandal Frondo* (plus, identical in both: *Fredric Aesh, Yass Hen, Nahashi, Aesh, Shereg, Dman, Shem, Haras*).

**Two discriminators worth knowing when a candidate build appears** [GAMEDATA]:
1. **`DAEMONLON` and `ADON` appear nowhere in retail data** — a build containing either is *pre-release by construction*, not a copy of the shipped game.
2. **The build's `Dispel.exe` is language-specific.** Display strings are hard-coded, so **every locale is a separate binary** [GAMEDATA] — the PL retail exe carries `Czary zwykłe`/`OGNISTA KULA`/`Rycerz`, the RU one `Архимаг`/`Берсеркер`. A genuine English build therefore contains an **exe that exists in no other release**, with English spell/class labels beside the language-neutral symbols (`HEALING`, `CHAINLIGHTNING`, `JUDGMENT`, `TURNUNDEAD`, `PICKPOCKET`, `MORAL`…). Practical test on any candidate: dump its strings — Dispel-ness is proven by the neutral symbols and sprite paths (`inter\item_consumption_fireball.spr`), Englishness by the display labels. This also means the demo's binary is **not reconstructible** from anything we hold.
3. **The UI is sprite-based** (`LOAD.spr`, `QUIT.spr`, `Menu\Loading.spr`, `inter\button\*`), so a genuine English build must carry **English UI sprites** — art that survives in no other release. Comparing those sprites against our KR/PL/RU/TW copies is the fastest authenticity test, and it is also why the English demo is not reconstructible from what we hold.

**Web-footprint check (2026-08-05): every one of these unique strings returns *zero* results across indexed search** — no review, forum post, readme dump or listing describing the English build's contents has ever existed on the surviving web [LOG]. The demo's content vocabulary survives *only* on the developer's archived pages — which also means any future hit on these strings is a near-certain lead.

⚠ **Not evidence of an English build (2026-09-14):** the KR and TW retail *title and character-creation screens are in English* [OPCSTORY] — a Taiwanese repro seller's thumbnail shows an English menu with "Ver 1.4" [RUTEN] — and the KR build carries English NPC voice clips and English prologue narration [JAMPURI] [YT-MINE]. A candidate must show English **dialogue text** and the vocabulary above. Likewise, English fragments inside TW or ES data files are translation leftovers, not an English build [STOREDB-EN].

## Search strings (copy-paste) — full registry: [`../research/keywords.md`](../research/keywords.md)

```
Dispel_Eng_Demo.exe
Dispel_Eng_D
demo00013
디스펠 영문 데모
디스펠 데모 다운로드
Dispel demo Abalon
Dispel demo E2Soft
Dispel Acclaim
Чернокнижник demo
神鬼戰將 試玩
"index of" Dispel
Daemonlon / Deamonlon / Nahashi
"Unkus Toom" / "Shyas Hearon" / "Kasra Aesh"
"room at 23GOLD" / "Goddess of Fortune be with you"
```

## Verification checklist (when a candidate file appears)

- [ ] Filename plausibly matches (`Dispel*`, `demo00013*`).
- [ ] Size in the right ballpark (~349 MB total; a part will be smaller).
- [ ] It actually installs/extracts to a **Dispel** build (screenshots match archived art [E2-SITE], sprites/sounds match known formats [GH-RESZY]).
- [ ] Record **exact byte size + MD5/SHA-1** and provenance before anything else.
- [ ] If damaged, **keep it anyway** — partial data may be repairable or fill gaps.

## Current status

**❌ Not yet located** [LOG]. Latest sweep integrated 2026-09-14 — no trace of the bytes; new doors: Zeta Multimedia, the Gamemeca storage map for the Zeus ask, a dead 2019 Korean torrent hash [SWEEP-2608]. 2026-10-07: 105 lines of the English shop and inn text recovered from the TW and ES data [STOREDB-EN]; still no trace of the demo bytes. Active searches: [`../research/search-log.md`](../research/search-log.md); open leads: [`../research/leads.md`](../research/leads.md).

<!-- Citations — registry: ../research/sources.md -->
[E2-ENG]: ../research/sources.md#e2-eng
[GAMEDATA]: ../research/sources.md#gamedata
[AD-VIDEO]: ../research/sources.md#ad-video
[E2-LIST-0202]: ../research/sources.md#e2-list-0202
[E2-LIST-CURVE]: ../research/sources.md#e2-list-curve
[E2-GATE]: ../research/sources.md#e2-gate
[E2-DEMO404]: ../research/sources.md#e2-demo404
[E2-HIS]: ../research/sources.md#e2-his
[E2-SITE]: ../research/sources.md#e2-site
[AB-CDX]: ../research/sources.md#ab-cdx
[AB-NEWS-2000]: ../research/sources.md#ab-news-2000
[OG-RU]: ../research/sources.md#og-ru
[IA-DPL]: ../research/sources.md#ia-dpl
[IA-ES]: ../research/sources.md#ia-es
[IA-VAST]: ../research/sources.md#ia-vast
[IA-MIRU]: ../research/sources.md#ia-miru
[IA-COVERDISCS]: ../research/sources.md#ia-coverdiscs
[REDUMP]: ../research/sources.md#redump
[RDR-WIKI]: ../research/sources.md#rdr-wiki
[RDR-COLO]: ../research/sources.md#rdr-colo
[PTT-MEGA]: ../research/sources.md#ptt-mega
[GH-BUTCH]: ../research/sources.md#gh-butch
[GH-RESZY]: ../research/sources.md#gh-reszy
[DOOGI]: ../research/sources.md#doogi
[KGMA]: ../research/sources.md#kgma
[RUTEN]: ../research/sources.md#ruten
[LOG]: ../research/sources.md#log
[ZETA-ISBN]: ../research/sources.md#zeta-isbn
[DOBLAJE-ES]: ../research/sources.md#doblaje-es
[OPCSTORY]: ../research/sources.md#opcstory
[JAMPURI]: ../research/sources.md#jampuri
[YT-MINE]: ../research/sources.md#yt-mine
[SWEEP-2608]: ../research/sources.md#sweep-2608
[STOREDB-EN]: ../research/sources.md#storedb-en
[ETNEWS-2001]: ../research/sources.md#etnews-2001
[ACCLAIM-REGIONAL]: ../research/sources.md#acclaim-regional
[USENET-PC]: ../research/sources.md#usenet-pc
[IA-FTS-2610]: ../research/sources.md#ia-fts-2610
[WEB-2610]: ../research/sources.md#web-2610
[ACCLAIM-DISCS]: ../research/sources.md#acclaim-discs
[SCENE-DB]: ../research/sources.md#scene-db
[KOCCA-WP]: ../research/sources.md#kocca-wp
[ECTS-2001]: ../research/sources.md#ects-2001
[ESOFNET-WEB]: ../research/sources.md#esofnet-web
[DREAM-WEB]: ../research/sources.md#dream-web
[CJK-OCR]: ../research/sources.md#cjk-ocr
[DAUM-CHROME]: ../research/sources.md#daum-chrome
[DEMOLAND]: ../research/sources.md#demoland
[GAMEBEST]: ../research/sources.md#gamebest
[IA-FULLLIST]: ../research/sources.md#ia-fulllist
