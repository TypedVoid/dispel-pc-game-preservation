# Dispel — game overview

> **C** = confirmed from a primary/archived source or corroborated across sources; **U** = unverified / single weak source. Source IDs resolve in the [source registry](../research/sources.md).

## Identity

| Field | Value | Conf. / Source |
|---|---|---|
| Title | **Dispel** (Korean **디스펠**) | C [E2-SITE] |
| Genre | Isometric **action-RPG** (Diablo-like), billed as "a new meeting of authentic RPG and action RPG" (정통 RPG와 액션 RPG의 새로운 만남) | C [E2-SITE] |
| Engine | Custom **Abalon engine** — pre-rendered 3D art, alpha-blending/reflection effects, sprites in **RGB555 `.spr`**, sounds in `.snf`, **DirectX 7** | C [E2-SITE] [TCRF] [GH-RESZY] |
| Platform | Windows 95/98 PC | C [E2-SITE] |
| Developer | **Abalon Entertainment** → **Abalon Studio** (아발론) | C [MOBY] [PRESS-DAILY] |
| Publisher / distributor (KR) | **E2Soft** (이투소프트), `www.e2soft.com`; Abalon's own site `www.abalonet.com` | C [E2-CDX] [AB-CDX] |
| **Western publisher (signed)** | **Acclaim** — export contract; a Western release **never shipped**, only the English demo | C [E2-HIS] |
| Korean release | **2000** (~Q2; review 24 Jun 2000) | C [GMECA-REV] |
| In development since | at least early **1999** (PC Champ preview, Feb 1999) | C [NAMU] |
| Trade shows | **TGS (March)** · **E3 (May, LA — twice)** · **DIFECA 2000 (Seoul)**; **ECTS 2000** = E2Soft company booth (Dispel's presence unconfirmed) | C [AB-NEWS-2000] [E2-HIS] [DIFECA-2000] — details in [`exhibitions.md`](exhibitions.md) |
| Multiplayer expansion | **Dispel Colosseum** (디스펠 콜로세움), free patch + mail-out CDs ~2001 | C [NAMU] [ANAKIN] |
| Recognition | **대상 (grand prize)**, Ministry of Culture & Tourism game pre-production support program (게임사전지원제) [AB-NEWS-2000] [KGMA]; separately, a **정통부 (MIC)** pre-production-support selected title [E2-HIS] | C |
| System requirements | Win 95/98, Pentium MMX 233+, 64 MB RAM+, SVGA, 4× CD-ROM, **DirectX 7.0** per the KR site [E2-SITE] *(the English mini-site, Mar 2001, lists DirectX 6.0 [E2-ENG-KR] — discrepancy noted)* | C |
| English subtitle **"Lord of Darkness"** | **primary source found 2026-08-05**: printed under the logo in PC게임매거진 1999-05 p.152 [KGMA] ([press timeline](../research/press-timeline.md)) — an **era pre-release subtitle**, absent from the shipped game/packaging. *OCR reads "LORD OF DARKNES[S]" (final letter clipped in OCR — visual confirmation of the scan pending)* | C (existence) / spelling per OCR [KGMA] |

The official product pages survive on the Internet Archive under both `e2soft.com/dispel/html/` [E2-SITE] and `abalonet.com/dispel/` [AB-SITE] — direct links in [`found-media/wayback-recoverable.md`](../found-media/wayback-recoverable.md).

## Setting & story — source: official prologue & scenario pages [E2-SITE]

**World:** the continent **DMAN**, divided into four kingdoms — **DAEMONLON, AESH, YAEM, SHEREG** *(official English spellings vary across E2Soft's own pages: DEAMONLON/DAEMONON, YAEM/YAMM [E2-ENG])*.

**Mythology (from the official prologue; © E2Soft/Abalon, paraphrased):** the gods created DMAN and its people, who turned to war. The destruction-god **Harass** (하라스) descended to slaughter humanity; the creation-god **Bara** (바라) opposed him and the gods split into warring camps. The power-god **Gid** (기드) forged colossal stone giants, the **Galgadol** (갈가돌); in answer **Hallom** (할롬), Bara's son and god of dreams, created **dragons**. Riding a white dragon, Hallom felled Harass, who was **sealed** on DMAN. Mourning the dead, Bara raised the paradise **Elohim** (엘로힘) and departed — but Harass foretold his return when mankind again filled the world.

**Main plot:** the hero — **named "Adon" (아돈) in the pre-release materials, but in the shipped game the player names the character at creation** [OWNER]; the name occurs nowhere in the retail data files [GAMEDATA] — of Daemonlon rises against a tyrannical **Pope** who declares mass heresy, allying with the resistance leader and dragon-summoner **Shem** (쉠). The **final boss is Pope Piachi** (교황 피아치). *(Foreign localizations garble these names — the Russian description renders them "Piatstsi", "DVAN(E)", "DIMONLON" [OG-RU]; the Spanish thread spells the continent "Dman" [ABSOC]; the Korean spellings above are canonical.)*

Story chapters on the site are titled e.g. **여명** ("Dawn") and a chapter set in the **Papal court** (교황청).

## Gameplay systems (confirmed) — sources: [E2-SITE] [NAMU]

- **Morality ("Moral") system** — quest choices shift the hero good↔evil; good unlocks stronger **light magic**, evil stronger **dark magic**. Roughly **120 spells** total (~80 light, ~40 dark). (Story impact is modest.)
- **Character creation** — **name** (the hero is player-named; "Adon" was only the pre-release/marketing name [E2-ENG] [GAMEDATA]), gender / hair / class.
- **Weapon & armor "editor"** — an enhancement system: insert catalysts to upgrade gear; attempts can **fail and destroy the item**.
- **Party / companions** — a fallen companion drops a **Soul Gem** (소울젬), revived at a **Resurrection Altar** (부활의 제단), one per nation.
- **Adventure skills** — Pickpocket, Haggle, Lockpick, Perception, Trapdisarm; town-to-town **commerce** with variable prices.
- **Attributes** — STR / CON / WIS / AGI.
- **Magic** uses a real-time **casting-time** mechanic.

*(Unused spells, a debug console, and a hidden developer message in retail are documented on TCRF [TCRF] — see [`../lost-media/03-beta.md`](../lost-media/03-beta.md).)*

## Cut content (developer-confirmed)

- **The kingdom of DAEMONLON as a playable area.** *(Confirmed from the files themselves 2026-08-06: the string `DAEMONLON` occurs nowhere in the shipped game data — only `Aesh`, `Shereg`, `Yam` and their towns do [GAMEDATA].)* The official **English feature page** describes it as the *first* area: *"first area called 'Daemonlon' Section contains dark and poisonous swamps take about 20 hours playtime"*, and the story page names **NAHASHI, "capital of DAEMONON"**, as hero Adon's destination [E2-ENG]. Era Korean press (May 1999) had described the same region as the humid poison-rainforest of the **final battle**, one of 4 planned "Sections" [KGMA] ([press timeline](../research/press-timeline.md)) — so the region migrated from *last* to *first* in the plans before being cut entirely. The shipped game's playable lands are **Aesh, Shereg and Yam** [OWNER] [E2-SITE]. *(Any build containing a Daemonlon/Nahashi area would be a pre-release find of the first order.)*
- **The 1998–99 proto-lore.** The first previews describe a different world: **"Satanas" (사타나스), five continents**, villain **Cloud Moss of the kingdom Bama**, 120 planned spells — all replaced by the shipped Dman/Harass cosmology by Feb 2000 [KGMA] ([press timeline](../research/press-timeline.md)).
- **Sylph's Wing (실프의 날개)** — an item the developers *"wanted to put in, but couldn't due to circumstances"* — confirmed by Abalon staff themselves in a fan-recorded Q&A, Aug 2000 [HELLES-13QA].
- **"Yam's Spooky Corn" event** — deleted per the official Patch 1.31 release notes [E2-PATCHES].
- **A separate online-only edition.** Era news (Apr 1999): Abalon planned to ship Dispel *"패키지와 온라인게임 2가지 버전"* — a retail package **and** an online-only version [KGMA] ([press index](../research/press-coverage.md)). Only the package shipped; the online ambition survived as the E2넷 battle-server plan and, eventually, Colosseum.
- In the same Q&A the team also described the planned multiplayer as **Battle.net-style, 8 players per room, with multiplayer-only maps (~6-floor dungeons) and server-side character storage** run by an external server company — useful as the design baseline the eventual **Colosseum** shipped against; and stated **Dispel 2 was "thought about, not planned"** [HELLES-13QA].

## Reception (period)

Gamemeca's 24 Jun 2000 review [GMECA-REV] praised the magic and morality systems but criticized frequent **crashes**, dark visuals, awkward animation, and the odd mix of "Korean text with English voice effects."

## Related / sibling games (disambiguation) — source: [E2-CDX]

E2Soft/Abalon siblings include **Droiyan / Droiyan 2** (드로이얀), **Samguk Tongil** (삼국통일), **War of Mirror** (거울전쟁), **Excalibug** (엑스칼리버그) and **Taejo Wanggun** (태조왕건). See [`e2soft-catalog.md`](e2soft-catalog.md). Do **not** confuse Dispel with the unrelated western studio *AbalonSoft*, the modern Steam game "Dispel", or the "Dispel" OT-security company [LOG].

<!-- Citations — registry: ../research/sources.md -->
[HELLES-13QA]: ../research/sources.md#helles-13qa
[E2-PATCHES]: ../research/sources.md#e2-patches
[E2-ENG]: ../research/sources.md#e2-eng
[KGMA]: ../research/sources.md#kgma
[OWNER]: ../research/sources.md#owner
[GAMEDATA]: ../research/sources.md#gamedata
[DIFECA-2000]: ../research/sources.md#difeca-2000
[E2-SITE]: ../research/sources.md#e2-site
[AB-SITE]: ../research/sources.md#ab-site
[E2-CDX]: ../research/sources.md#e2-cdx
[AB-CDX]: ../research/sources.md#ab-cdx
[E2-HIS]: ../research/sources.md#e2-his
[AB-NEWS-2000]: ../research/sources.md#ab-news-2000
[GMECA-REV]: ../research/sources.md#gmeca-rev
[PRESS-DAILY]: ../research/sources.md#press-daily
[MOBY]: ../research/sources.md#moby
[NAMU]: ../research/sources.md#namu
[TCRF]: ../research/sources.md#tcrf
[GH-RESZY]: ../research/sources.md#gh-reszy
[ANAKIN]: ../research/sources.md#anakin
[ABSOC]: ../research/sources.md#absoc
[E2-ENG-KR]: ../research/sources.md#e2-eng-kr
[OG-RU]: ../research/sources.md#og-ru
[LOG]: ../research/sources.md#log
