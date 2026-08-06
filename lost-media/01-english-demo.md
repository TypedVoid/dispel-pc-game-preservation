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

1. The download went through `download.html`, which **required a logged-in E2Soft membership** — the archived handler is a 377-byte JavaScript alert: *"회원으로 로그인을 해 주십시요"* ("Please log in as a member") [E2-GATE].
2. The Wayback crawler could therefore never follow the link to the file.
3. The only direct captures of `/kr/download/demo/…exe` URLs are **HTTP 404** — `demo00013_*.exe` was never captured at all [E2-DEMO404].

⇒ The 349 MB demo binary was **never archived** and must be recovered from a **third party**. Full evidence chain: [`../research/wayback-e2soft.md`](../research/wayback-e2soft.md).

## Why an English demo exists at all — the Acclaim deal [E2-HIS]

E2Soft's own company history lists a **Dispel export contract with Acclaim** and export contracts for **Greece, Poland, Russia, Spain, China, Taiwan**. The 2001-09-25 upload batch (Dispel + Droiyan 2 + War of Mirror, all "영문 데모" [E2-LIST-0202]) is best read as the **international/export promo wave**. The Western release never shipped — which makes the demo **very likely the only English build ever produced** [OG-RU]. That both raises its historical value and points the hunt West.

## Cross-corroborated negatives (July 2026 sweeps) — [LOG]

Multiple independent sweeps (Korean web; file-search/FTP/Polish; China/Taiwan/Russia; Western mirrors/coverdisc/P2P; two agent deep-dives) all concluded: **the demo is on no indexable source**. Exact strings `demo00013` and `Dispel_Eng_Demo` return **zero** hits anywhere. Specifically ruled out:

- **archive.org** — only full-game items (PL/ES) [IA-DPL] [IA-ES]; coverdisc collections: 0 hits; the only "e2soft" item is Vastian Online [IA-VAST].
- **Era download mirrors** (3D Gamers, FilePlanet, download.com, GamersHell, Worthplaying, FileFront…) — no Dispel entry in their Wayback CDX [LOG].
- **Korean coverdisc corpus on archive.org** — ISO directory triage of every **PCGM + GamePia** disc 2001-09→2002-02: **no `DISPEL` folder** ([`../research/coverdisc-corpus.md`](../research/coverdisc-corpus.md)); 넷파워/Net Power ruled out (online-games-only) [IA-COVERDISCS].
- **Redump** — no Dispel disc of any kind (Russian retail Чернокнижник is catalogued, no demo) [REDUMP].
- **r/DispelRPG wiki** — catalogues every release/patch/tool [RDR-WIKI], runs its own lost-media hunts [RDR-COLO], lists **no demo**.
- The English host `abalonet.com` — its "download" banner pointed to `dispel_ad4.zip`, captured only as 404 (identified 2026-08-04 as the official **13 MB ad video** [AD-VIDEO], not the demo) [AB-CDX].

## Where it might still exist (search plan, ordered by estimated likelihood)

0. **The preservation community (highest probability).** The people who already saved the patches, ISOs and sites — see **[`../research/community.md`](../research/community.md)**: the Dispel **Discord** (the community's de-facto file stash [RDR-WIKI]), **butcherabsol** [GH-BUTCH], the Korean preservationist **mirubackup1** [IA-MIRU], **Doogi** [DOOGI], old-games.ru collectors [OG-RU]. Post a precise request citing `demo00013` / `Dispel_Eng_Demo.exe` / 349 MB / 2001-09-25.
1. **Personal/collector storage** — ~484 downloads happened [E2-LIST-0202]; old HDDs, CD-Rs, backups. Korean retro communities are the door (DCInside lost-media gallery, cafes).
2. **Magazine cover discs.** (a) **Korean**: the un-archived **PC파워진** 2001 cover-CDs — the one magazine that demonstrably covered Dispel [KGMA]; (b) **European, Acclaim-era angle** [E2-HIS]: UK/PL/ES/**GR** discs 2001–2004 — **the archived IA coverdisc corpus is now probed negative on both sides of the release window**: 256 items for 2001-09→2002-06 (2026-08-05) plus **170 items for 2002-07→2004-06, incl. 51 Spanish-language discs around the March-2003 ES release** (2026-08-06); 19 packed items unprobeable — [tool](../tools/ia_coverdisc_triage.py). This sub-lane therefore lives only in **discs IA doesn't hold** and physical collections. The archived PCGM/GamePia corpus was already negative earlier [LOG].
3. **ECTS / E3 / TGS press kits & preview discs** — shows confirmed [AB-NEWS-2000] [E2-HIS]; Acclaim-era promo may carry the build or a trailer. Hunt auctions ([`../research/marketplaces.md`](../research/marketplaces.md)).
4. **Split multi-part uploads** — 349 MB was huge for 2001; it may have been re-hosted split into RAR parts (`.rar/.r00…` or 50–100 MB `.001` chunks) on one-click hosts and linked from forums. No trace found yet [LOG].
5. **Korean shareware/PDS mirrors & webhards** — 자료실 archives that mirrored E2Soft demos. Direct search is effectively impossible today (closed, login/본인인증-gated) — reachable only via Korean community members [LOG].
6. **Foreign-language releases** — a Russian *Чернокнижник* or Taiwan *神鬼戰將* disc may contain related promo material; the Taiwan release is now preserved (we hold an ISO; live mirrors exist [PTT-MEGA]) — check its discs for promo extras.
7. **Co-traveller demos** — the Droiyan 2 (`demo00012`) and War of Mirror (`demo00015`) English demos were uploaded the same day [E2-LIST-0202]; a collection containing one likely contains Dispel.

## Identification vocabulary — the demo's expected English strings [E2-ENG]

Recovered 2026-08-05 from E2Soft's own English marketing site (built Aug 2000 for the export push): the **official English romanizations** any genuine English build would carry. Useful two ways — (a) grep a candidate file's strings, (b) search the web for pages that could only have come from someone who *played* it:

> Kingdoms **DEAMONLON / DAEMONLON / DAEMONON** (all three spellings official), **AESH**, **YAMM/YAEM**, **SHEREG**, continent **DMAN**, capital **NAHASHI**; hero **ADON** *(pre-release name only — the shipped game lets the player name the hero)*, resistance leader **SHEM**, god **Haras**; characters **Shyas Hearon, Unkus Toom, Hera Toom, Haren Galluc, Jin Monan, Hak Millian, Bandal Pronto, Parchen Mute, Fredric Aesh, Kasra Aesh, Ronin Galluc, Yass Hen, Razkel**.

**Second spelling family — the in-game one (added 2026-08-06)** [GAMEDATA]: the retail data files carry their own romanizations, which differ from the marketing site's. Grep candidates for **both**: *Casra Aesh · Palchen Mute · Gin Monen · Hak Milan · Hara Tume · Haren Galuc · Bandal Frondo* (plus, identical in both: *Fredric Aesh, Yass Hen, Nahashi, Aesh, Shereg, Dman, Shem, Haras*).

**Two discriminators worth knowing when a candidate build appears** [GAMEDATA]:
1. **`DAEMONLON` and `ADON` appear nowhere in retail data** — a build containing either is *pre-release by construction*, not a copy of the shipped game.
2. **The UI is sprite-based** (`LOAD.spr`, `QUIT.spr`, `Menu\Loading.spr`, `inter\button\*`), so a genuine English build must carry **English UI sprites** — art that survives in no other release. Comparing those sprites against our KR/PL/RU/TW copies is the fastest authenticity test, and it is also why the English demo is not reconstructible from what we hold.

**Web-footprint check (2026-08-05): every one of these unique strings returns *zero* results across indexed search** — no review, forum post, readme dump or listing describing the English build's contents has ever existed on the surviving web [LOG]. The demo's content vocabulary survives *only* on the developer's archived pages — which also means any future hit on these strings is a near-certain lead.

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
```

## Verification checklist (when a candidate file appears)

- [ ] Filename plausibly matches (`Dispel*`, `demo00013*`).
- [ ] Size in the right ballpark (~349 MB total; a part will be smaller).
- [ ] It actually installs/extracts to a **Dispel** build (screenshots match archived art [E2-SITE], sprites/sounds match known formats [GH-RESZY]).
- [ ] Record **exact byte size + MD5/SHA-1** and provenance before anything else.
- [ ] If damaged, **keep it anyway** — partial data may be repairable or fill gaps.

## Current status

**❌ Not yet located** [LOG]. Active searches: [`../research/search-log.md`](../research/search-log.md); open leads: [`../research/leads.md`](../research/leads.md).

<!-- Citations — registry: ../research/sources.md -->
[E2-ENG]: ../research/sources.md#e2-eng
[GAMEDATA]: ../research/sources.md#gamedata
[AD-VIDEO]: ../research/sources.md#ad-video
[E2-LIST-0202]: ../research/sources.md#e2-list-0202
[E2-LIST-0310]: ../research/sources.md#e2-list-0310
[E2-LIST-0206]: ../research/sources.md#e2-list-0206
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
[BAHA]: ../research/sources.md#baha
[RUTEN]: ../research/sources.md#ruten
[LOG]: ../research/sources.md#log
