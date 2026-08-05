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

> ⚠ **2000-era nuance (found 2026-08-05, from the magazines' own covers [KGMA])**: *earlier* 부록 CDs were mixed-content — **BOTH July-2000 cover-CDs (넷파워 2000-07 AND PC파워진 2000-07) advertise "디스펠 최신 패치"** on the disc — in the **1.22/1.23 era**, making them the best-known candidate carriers of the **lost 1.2x patches**; the **2000-09 covers (넷파워 + 게임파워) carried Patch 1.31** ([press index](press-coverage.md), [press timeline](press-timeline.md)). The demo-era (2001-09+) verdict above stands, but those four **2000 discs are print-confirmed carriers of E2Soft binaries** — top grab-targets if dumps ever surface.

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

## Status

- [x] Corpus identified; Net Power ruled out; PCGM/GamePia flagged as priority.
- [ ] Triage PCGM/GamePia per-disc scans for a printed **디스펠** demo entry.
- [ ] Email IA user mirubackup1 (P4).
- ~~Locate PC파워진 / PC챔프 2001–2002 issues~~ *(deprioritized 2026-08-05 per the owner)*.

<!-- Citations — registry: sources.md -->
[KGMA]: sources.md#kgma
