# Magazine coverdisc corpus — the strongest untapped vector

An **English 349 MB demo from Sept 2001** was, by the conventions of the era, almost certainly pressed onto **PC-gaming magazine coverdiscs** (Korean *and* possibly European, given the export releases). Coverdiscs are also the best-*preserved* vector, because collectors dump whole magazine CDs. This page tracks that corpus.

## 🔑 Key contact / corpus: IA user `mirubackup1` *(address + profile link → [`../private/contacts.md`](../private/contacts.md) P4)*

Discovered 2026-07-21 by tracing who uploaded E2Soft software to the Internet Archive. Searching `e2soft` on archive.org returns **exactly one** item — **not** Dispel, but E2Soft's MMORPG **Vastian Online** (open-beta client, [`Vastian-OB-Installer-20030410`](https://archive.org/details/Vastian-OB-Installer-20030410)). Its uploader is a **prolific Korean game preservationist** with **186 uploads**, including:

- **E2Soft software** (the Vastian client) — proves they collect this developer.
- **Korean PC-magazine coverdisc dumps**, most relevantly:
  - **넷파워 / Net Power** — monthly CDs, ~1999-12 → 2004-07 (near-complete run).
  - **PCGM (PC 게임 매거진)** — [`pcgm-cd-dump`](https://archive.org/details/pcgm-cd-dump) (~60 disc images).
  - **게임피아 / GamePia** — [`GAMEPIA_cd_dump`](https://archive.org/details/GAMEPIA_cd_dump) (~100 disc images).

**Why this is the top lead:** they are simultaneously (a) the **single most likely person** to already have, or be able to source, the Dispel demo, and (b) the keeper of an **in-hand, browsable corpus** of exactly the right era's Korean game-magazine discs.

**Action:** email IA user mirubackup1 *(address → private P4; draft ready in `../private/outreach-drafts.md`)* — courteous, specific (`demo00013` / `Dispel_Eng_Demo.exe` / 349 MB / 2001-09-25 / E2Soft·Abalon). Ask whether any Dispel demo (English **or** Korean 시연판) appears on a disc they hold, and whether they'd image it.

## Which magazine? — Net Power is the WRONG one

Verified 2026-07-21 by reading the **Net Power 2001-11** disc scan ([item](https://archive.org/details/netpower_cd_2001_11)): it is an **online-games-only** "Special CD-ROM Edition" — Lineage Episode IX, 바람의나라(Kingdom of the Winds), Metin(메틴), ApplePie, Elancia(일랜시아), Survival Bomb, Yahoo! Korea games, Heine. **Dispel is a packaged single-player ARPG, so it will never be on Net Power.** Do not spend download budget on Net Power.

> ⚠ **2000-era carriers — resolved 2026-09-14** [KGMA] [SWEEP-2608] [LOG]. Earlier 부록 CDs were mixed-content, and we had read four 2000 covers as print-confirmed patch carriers. A targeted re-read of the snippets shows only **two** are the magazines' own disc listings: **넷파워 2000-07** (its own cover: *"디스펠 최신 패치"* — the 1.22/1.23 era, so a candidate carrier of the **lost 1.2x patches**) and **PC파워진 2000-08**, the 창간 5주년 two-disc issue, whose disc guide (p.191) gives the exact path **`2번 CD\Patch\Patch131.exe`** (*"디스펠의 버그를 대부분 잡은 최신 패치"*). The other three lines — 게임파워 2000-09 p.104, 넷파워 2000-09 p.39 and PC파워진 2000-07 p.97 — are **cross-magazine ads** (they quote PC파워진's "창간 5주년 … 8,500원" and 넷파워's own masthead line). That is why our 2026-08-29 probe of **both 넷파워 2000-09 discs** on IA (`netpower_cd_2000_09`, `Net01.iso`/`Net2.iso`, Latin + Korean signatures) found only online games and utilities: **the disc never carried the patch, and the print never claimed it did** — the "contradiction" was our misreading. **All five pages read on the full-resolution scans 2026-10-07:** the p.191 path and the three ads are as described [KGMA]. Still true: print mentions of disc contents are claims to verify. The demo-era (2001-09+) verdict above stands. Grab-targets now: **PC파워진 2000년 8월호 (2 discs)** and **넷파워 2000년 7월호** — neither is on IA. *(Other Korean magazine discs on IA and probed clean 2026-08-29: 넷파워 2000-02, 2000-11, 2001-02, 2001-12 and `PCPOWERZINE` = PC파워진 2001-05; 넷파워 2001-08 / 2001-11 images would not parse remotely — retry. The 2026-08-29 sweep then read **61 further images** — all 13 Net Power discs 1999-12→2002-12, 21 PCGM 2000-01→2001-04, 27 GamePia No.52→72 — zero Dispel/E2Soft signatures [IA-SWEEP-2608].)*

**Right vector = packaged-game magazines.** Prioritise:

| Magazine | Korean | In mirubackup1's corpus? |
|---|---|---|
| PC Game Magazine (PCGM) | PC 게임 매거진 | ✅ [`pcgm-cd-dump`](https://archive.org/details/pcgm-cd-dump) |
| GamePia | 게임피아 | ✅ [`GAMEPIA_cd_dump`](https://archive.org/details/GAMEPIA_cd_dump) |
| PC Power Zine | PC파워진 | ❌ hunt elsewhere |
| PC Champ | PC챔프 | ❌ |
| V-Champ | V챔프 | ❌ |
| Game Line / Game World | 게임라인 / 게임월드 | ❌ |

Documented Dispel magazine coverage already found: **PC Champ 2/1999** and **PC Power Zine 6/2000** (per Namuwiki — [NAMU](sources.md#namu)) — those issues' discs are worth locating too.

## How to actually search these discs

The dumps are stored as **raw CloneCD / Alcohol / BIN-CUE images** (`.img+.ccd`, `.mdf+.mds`, `.bin+.cue`), *not* plain ISO — so archive.org's "view contents" trick does **not** work and filenames reveal nothing about what's inside. Options, cheapest first:

1. **Remote ISO9660 directory read (best — no full download).** The disc's volume descriptors, path table and root directory live in the **first few MB** of the image. Fetch only that with an HTTP `Range: bytes=0-…` request, auto-detect the sector geometry (2048 / 2352 / 2448-byte sectors — magazine discs use all three), and parse the ISO9660 path table to **list every folder and top-level file** — enough to see a `DISPEL`/`DEMO` folder — for ~12 MB per disc instead of ~650 MB. This is how the triage below was done. (A reusable script lives in `tools/`.)
2. **Read the per-disc scan images** — each item bundles PNG/JPG scans of the disc labels/booklets that print the demo list. Only a few 2001-era issues have scans (GamePia **No.71**=2001-09, **No.64**=2001-02), so this alone can't cover the decisive Oct/Nov discs.
3. **Ask the uploader** (see above) — fastest if they answer.
4. **Targeted download + mount** of a specific issue once steps 1–2 flag it — then scan the mounted filesystem and record checksums. Heavy (~500–650 MB/disc) — a last step, not a blind bulk fetch.

> ⚠️ A full disc image is **many hundred MB of binary**. Step 1 avoids that for triage; only step 4 downloads a whole disc, and only for a flagged issue.

## Triage results (ISO directory read, 2026-07-21)

Scanned the ISO9660 directory tree of **16 disc images** covering **every PCGM + GamePia issue available in the corpus from Oct 2001 to Feb 2002**, reading only ~12 MB per disc. *(Coverage note: GamePia's Sep-2001 issue No.71 was checked via its printed scans instead — its two games are Atelier Marie + Close Combat V; PCGM has **no** Sep-2001 item in the corpus at all.)*

| Issue (both CDs each) | Demo content on the disc | `DISPEL` folder? |
|---|---|---|
| GamePia No.72 (2001-10) | ApplePie, Arcanum, IBob, BraveDwarf; X-Tank, White… | ❌ |
| GamePia No.73 (2001-11) | DEMO/, Online, Program | ❌ |
| GamePia No.74 (2001-12) | Ragnarok, T-Giant + DEMO/ | ❌ |
| GamePia No.75 (2002-01) | Marie (Marico2) + DEMO/ | ❌ |
| PCGM 2001-10 | DEMO/, Grandia, Play, Anims | ❌ |
| PCGM 2001-11 | Summoner (WADEMO) | ❌ |
| PCGM 2001-12 | Majesty + DEMO/ | ❌ |
| PCGM 2002-01 | Battle Realms, Comanche 4, Dokyusei, Pearl Harbor + DEMO/ | ❌ |
| PCGM 2002-02 | DEMO/ (both CDs) | ❌ |

**Result: no `DISPEL` directory on any disc.** Caveat: the path-table read enumerates every **folder** + root files; a demo stored as a **loose file** inside a generic `DEMO\` folder (e.g. `DEMO\dispel.exe`) rather than its own folder would not be caught — but a 349 MB demo is almost always its own folder. Combined with the fact that Korean discs would carry a *Korean* demo (and E2Soft only ever listed the **English** `demo00013`), the coverdisc corpus on archive.org very likely does **not** contain it.

## Korea Game Magazines Archive — the OCR resource (use this next)

**<https://koreagamemagazinesarchive.org>** full-text-searches OCR'd Korean game magazines. JSON API: `https://koreagamemagazinesarchive.org/api/search?q=<term>`. Findings (2026-07-21):

- **PC파워진 (PC Power Zine) is the magazine that covered Dispel** — by far the most hits for `디스펠` (1999→2003), incl. the 1999-09 issue whose cover-CD page describes a Dispel **gameplay video/preview** (played via the disc's `EYE.exe`, path `CDROM\DEMO\DISPEL\DISPEL_…` [KGMA]). **PC파워진's discs are NOT in the archived corpus above** — *but per the owner's call (2026-08-05) the KR press/scanning scene has already been through this vector; treat it as deprioritized, not as an open lead.*
- ⚠️ The `디스펠 시연판` ("Dispel playable demo") hits are a **false OCR co-occurrence**: on shared cover-CD index pages the "시연판" belongs to *other* games (삼국지7, MDK2), with 디스펠 elsewhere on the page; one hit is a 2004 nostalgia article. **No OCR evidence of the 2001 English demo being bundled on a specific disc** was found — text mentions ≠ disc bundling.
- ~~Action: ask the archive's curator to surface PC파워진/게임챔프 2001 cover-CDs~~ *(deprioritized 2026-08-05 per the owner — scene already covered it).*
- **Corpus census 2026-08-29** [KGMA] [SWEEP-2608]: 84 locally hosted issues, **no ingest since 2026-04-13**; the Gamemeca-side index is exactly pcchamp / gamechamp / netpower. Queries for a Dispel 체험판/데모/시연판 on any cover CD return **nothing** ⇒ for the indexed print record, the answer to "did a Korean cover CD ever carry the game or a demo" is **no** — only patches (넷파워 2000-07, PC파워진 2000-08) and the 1999-09 video. A full-game covermount, if one existed, was on a magazine KGMA does not index (PC플레이어, 게임피아 1999–2002, PC게임매거진 2000–02, 컴퓨터게임).

## Status

- [x] Corpus identified; Net Power ruled out; PCGM/GamePia flagged as priority.
- [x] **2000 patch carriers pinned to two discs** (넷파워 2000-07 · PC파워진 2000-08 CD2 `\Patch\Patch131.exe`) — 2026-09-14; the three "carrier" ads struck.
- [x] 61 further KR magazine-disc images on IA read remotely — clean (2026-08-29) [IA-SWEEP-2608].
- [ ] Triage PCGM/GamePia per-disc scans for a printed **디스펠** demo entry.
- [ ] Email IA user mirubackup1 (P4).
- ~~Locate PC파워진 / PC챔프 2001–2002 issues~~ *(deprioritized 2026-08-05 per the owner)*.

> **PC파워진 cover discs after the demo upload — read 2026-10-08** [KGMA]: the disc guides of the 2001-10, 2001-11, 2001-12, 2002-01 and 2002-02 issues (full games Jagged Alliance 2 UB / Heroes III SoD / 임진록 2 / 신조협려 / Ys II; bonus discs with patches, utilities, online clients and a few demos) list **no Dispel item and no English demo**. The December 2001 disc does carry **E2Soft's Korean Excalibug trial** (`CD\DEMO\SETUP.EXE`) — the distributor did use this channel for its own demos. The 2001-09 issue went to press before the 2001-09-25 upload.

<!-- Citations — registry: sources.md -->
[KGMA]: sources.md#kgma
[SWEEP-2608]: sources.md#sweep-2608
[LOG]: sources.md#log
[IA-SWEEP-2608]: sources.md#ia-sweep-2608
