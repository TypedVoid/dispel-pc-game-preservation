# Dispel Colosseum (multiplayer expansion) — HAVE

**Dispel Colosseum** (Korean **디스펠 콜로세움**) is the multiplayer component/expansion of *Dispel*. **We have a copy**, contributed by the collector **Anakin** [ANAKIN]. Source IDs resolve in the [source registry](../research/sources.md).

> 🎉 **This may be a significant preservation win.** Multiplayer ("E2-NET" battle-server play) was promised before launch [NAMU] — E2넷 was announced Oct 1999 as E2Soft's own Battle.net-style service (up to 100 concurrent; Dispel rooms planned 4→8 players) [KGMA] — and the battle server was still "being finalized" at the May-2000 merger [PRESS-DAILY]; the game shipped single-player only. About a year later Abalon released Colosseum as a **free patch and mailed free CDs to registered owners** (adding 3 monsters, 3 spells, and a fast-walk/속보 move) [NAMU]. **Print corroboration recovered 2026-08-05** [KGMA]: the era review (PC파워진 2001-04, by 신경민) notes the patch **exceeded 400 MB** — which is *why* it shipped as a mailed CD; the official ads (2001-01/02) are branded **E2NET**, instruct owners to mail the 고객 등록카드, and state *"따로 팔지 않습니다"* (never sold separately). Because it was a mail-out to registered users, its survival rate is presumably low and the community itself hunts Colosseum-related lost media [RDR-WIKI] — so our copy could be one of few surviving. **Documenting and checksumming it is a priority.**

## Status

| Field | Value | Source |
|---|---|---|
| Item | Dispel Colosseum (디스펠 콜로세움) | [NAMU] |
| Source | Contributed by **Anakin** | [ANAKIN] |
| Held | ✅ Yes — we have it | [OWNER] |
| Fully documented here | ✅ **Yes** — MD5 manifest (901 files) + contents documented 2026-08-02 | [DISCS] |

## Documented from our disc (2026-08-02) — [DISCS]

- [x] **Media**: the public **mail-out** CD (pressed; sent free to registered owners, never sold [KGMA]), volume label "Colosseum" (CDFS, 601,491,456 B), autorun `Patch.exe` (built 2001-03-04). ~~Mastered ~2001-03-04~~ The disc itself was made on **10 March 2001, 21:10 Korean time**, by the date in its volume record, two days before the service opened [COLO-BETA-2612].
- [x] **Build dates**: `DispelMulti.exe` 2001-02-26 (417,792 B); `Dispel.exe` in patch trees 2001-03-02 (692,224 B); `Patch.txt` notes 2001-02-21. **All dates sorted, 2026-12-25: 863 of 901 files are of 15 January 2001 or older,** so they were there before the beta CDs went out; only 21 different files are younger [COLO-BETA-2612].
- [x] ⭐ **It carries version 1.40 of the game (2026-12-27).** `Patch555\Dispel.exe` and `Patch565\Dispel.exe` are one and the same file, and its title screen says 1.40, the patch that we had called lost. The package `Patch140.exe` with its installer and read-me is still missing [BUILDS-2612].
- [x] **Manifest with MD5**: [`manifests/colosseum-cd.tsv`](manifests/colosseum-cd.tsv) — **901 files**.
- [x] **Structure — the twin-trees riddle SOLVED (2026-08-05)**: the two parallel patch trees **`Patch555/` + `Patch565/`** are **pixel-format asset variants, not two patch versions**. Evidence chain: (a) an MD5 diff of our manifest shows **124 of 445 shared files differ** (Map 86 · Inter 22 · MonsterInGame 8 · MagicInGame 5 — incl. the new Colosseum spells — CloseInGame 2 · CharacterInGame 1) while `Dispel.exe`/`DispelMulti.exe` are **byte-identical** and every differing pair has **equal file sizes** [DISCS]; (b) the base-game patches **1.31/1.41/1.42 all ship the same scheme in miniature** — `Sprite\Ev_Sky555.spr`+`Ev_Sky565.spr`+`Ev_Earth555/565.spr`, with installer strings mapping the chosen variant onto the suffix-less `Inter\item_consumption\Ev_*.spr` [E2-PATCHES]; (c) all four variant sprites from patch 1.31 are **MD5-identical to the corresponding files in the CD's two trees** (555→`Patch555`, 565→`Patch565`) [DISCS] [E2-PATCHES]; (d) the engine's `.spr` format is 16-bit **RGB555** per community format docs [GH-RESZY]. ⇒ **"555"/"565" = RGB555 vs RGB565 — now CONFIRMED by the disc's own installer config**: `Dispel.lst` (read from our disc 2026-08-05) organizes the copy list under sections literally named **`[COLOR_555]` and `[COLOR_565]`** — the trees are color-mode variants by the installer's own vocabulary, no inference needed. Bonus from the PATCH section of `Initial.ini`: **`PATCH_NAME=DISPEL MULTI,1.30`** — the public Colosseum patch self-identifies as **Multi v1.30** (matching the title screen's "Version 1.3"; the beta was v1.0); `PLAY_FILE=DispelMulti.exe`, patch targets an install found via `SEARCH_FILE=Dispel.exe`. `DispelMulti.exe` strings show Winsock + "E2 Net" UI text but **no hard-coded server hostname** (address came from config/registry — the E2NET endpoint remains undocumented) *(found 2026-12-25: the installer's `Initial.ini` writes `Server=dispel.e2soft.com` into the registry [COLO-BETA-2612])*. Only asymmetry: **`Map\dun09.(btl|gtl|map)` exists only in Patch555** (unexplained packing detail).
- [x] **Language**: Korean.
- [x] **Requires base game**: yes (patch installs over Dispel; disc check on launch [ANAKIN-BLOG]).
- [x] **Contents documented in `Patch.txt`**: run-with-Alt (속보); monsters Lizardman/Cyclops/Specter; new spells (Infra-Vision, Windy Armor, Concentration…).
- [x] **The five multiplayer maps by name** (`Map\Multi\map.ini`, 2026-12-25): Scattered Shelter, Abandoned Realm, Underworld Retreat, Frozen Labyrinth, Crimson Ashes; the same list stands on the only printed screen, [April 2001](../assets/colosseum/) [COLO-BETA-2612].
- [x] **Bonus: full official credits on disc** (`credits.lst` + `credits_01-03.img`) → [`../docs/credits.md`](../docs/credits.md).
- [x] **No tester list in `credits.lst`** (checked 2026-10-07) — the beta-tester roll is in the base game's `Credit.avi` instead (36 names, January–February 2000 SP beta) [DISCS].
- [x] **Link to the Polish edition**: the PL covermount's installer screen (2001-03-09) reads *"DISPEL COLOSSEUM SINGLE EDITION"* [DISCS] — the Polish build was prepared from the Colosseum-era line, without multiplayer.
- [x] **Screenshots of it running** — ✅ already available: Anakin's 2008 photo set includes the **public mail-out v1.3** title screen ("Version 1.3", menu E2 NET / CREDITS / EXIT MULTI PLAYER) and the installer prompt, i.e. running-software documentation of *this very edition* ([`../assets/anakin-beta-cd/`](../assets/anakin-beta-cd/), photos `_05`/`_08`; identified 2026-08-05). Our own screenshots would still be welcome (fresh capture, no © question).
- [ ] Raw disc image (redump-grade) — recommended while the disc reads cleanly.
- [x] **Press claim tested 2026-10-07 — confirmed.** PC파워진 2001-04 p.164 (read on the scan) says the patch added *"멀티플레이 전용의 새로운 던전"*, a **multiplayer-only dungeon** [KGMA]. Our disc has it: `Map\Multi\` holds the map sets **QD1–QD5** (dungeons of several levels each), **QS1–QS5** and **QUEST1** [DISCS]. So this is content of the public v1.3 edition, not something only the v1.0 beta had.

## Why it's still useful to the demo hunt

As an expansion patch installed over the base game (installation requires Dispel present [ANAKIN-BLOG]), Colosseum shares engine/assets with it *(inference by construction)*. Its files can help:

- Confirm the **file/version naming conventions** used by Abalon/E2Soft,
- Provide reference assets to **verify** any candidate demo/beta is genuine (formats documented by the community [GH-RESZY] [GH-DIMS]),
- Cross-check against the recoverable **patches** (1.31–1.42 [E2-PATCHES]) for versioning.

*Note: the base-game language versions we already hold should be catalogued the same way — see [`README.md`](README.md).*

<!-- Citations — registry: ../research/sources.md -->
[ANAKIN]: ../research/sources.md#anakin
[OWNER]: ../research/sources.md#owner
[NAMU]: ../research/sources.md#namu
[KGMA]: ../research/sources.md#kgma
[RDR-WIKI]: ../research/sources.md#rdr-wiki
[PRESS-DAILY]: ../research/sources.md#press-daily
[GH-RESZY]: ../research/sources.md#gh-reszy
[DISCS]: ../research/sources.md#discs
[ANAKIN-BLOG]: ../research/sources.md#anakin-blog
[GH-DIMS]: ../research/sources.md#gh-dims
[E2-PATCHES]: ../research/sources.md#e2-patches
[COLO-BETA-2612]: ../research/sources.md#colo-beta-2612
[BUILDS-2612]: ../research/sources.md#builds-2612
