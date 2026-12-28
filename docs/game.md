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
| Korean release | **2000** — on sale between 26 April and 3 May; review 24 Jun 2000 | C [KR-RELEASE] [GMECA-REV] |
| In development since | **1998** — the studio announced on 1998-11-16 that a first version was finished; magazine preview Feb 1999 | C [ETNEWS-ARCH] [NAMU] |
| Trade shows | **TGS spring 1999** · **SICAF '99** · **ECTS 1999** · **Seoul Game Expo 2000** (event for the release, 5 May 2000; the show is our inference [GAMEEXPO-2000]) · **DIFECA 2000 (Seoul)**; **E3 1999 and 2000** by the developers' own account (in neither year as an exhibitor [ETNEWS-ARCH]); **ECTS 2000** = E2Soft company booth (Dispel's presence unconfirmed) | C [AB-NEWS-2000] [E2-HIS] [DIFECA-2000] [SHOWS-9901] — details in [`exhibitions.md`](exhibitions.md) |
| Multiplayer expansion | **Dispel Colosseum** (디스펠 콜로세움), free patch + mail-out CDs ~2001; era news lists **a multiplayer-only dungeon** among its additions ⭑ [KGMA] | C [NAMU] [ANAKIN] |
| Recognition | **대상 (grand prize)**, Ministry of Culture & Tourism game pre-production support program (게임사전지원제) [AB-NEWS-2000] [KGMA]; separately, a **정통부 (MIC)** pre-production-support selected title [E2-HIS]. The grant in figures: one of three top-tier works at ₩30 million each (1999-03-31) [ETNEWS-ARCH]. Entered for the May 2000 Game of the Month (not chosen) [ETNEWS-ARCH]; **9th** in the weekly sales chart, 4th week of May 2000 [DAILIES-2611], but outside the top twenty of the year 2000 [GMECA-NEWS-2611] | C |
| System requirements | Win 95/98, Pentium MMX 233+, 64 MB RAM+, SVGA, 4× CD-ROM, **DirectX 7.0** per the KR site [E2-SITE] *(the English mini-site, Mar 2001, lists DirectX 6.0 [E2-ENG-KR] — discrepancy noted)* | C |
| English subtitle **"Lord of Darkness"** | **primary source found 2026-08-05**: printed under the logo in PC게임매거진 1999-05 p.152 [KGMA] ([press timeline](../research/press-timeline.md)) — an **era pre-release subtitle**, absent from the shipped game/packaging. **A second source, 2026-12-24:** the Taiwanese games site 遊戲頻道 heads its record of the game 神鬼戰將 *Dispel: Lord of Darkness*; the record was opened in December 2000 under the first Chinese title [GAMEBASE-2612]. *OCR reads "LORD OF DARKNES[S]" (final letter clipped in OCR — visual confirmation of the scan pending)*. ⭐ **2026-12-28:** seen whole in the advertisement of June and July 1999, together with the Korean form 암흑의 군주; the advertisement of August 1999 no longer has it, and those of January and May 1999 do not have it yet [POWERZINE-ADS-2612] | C (existence) / spelling per OCR [KGMA] |

The official product pages survive on the Internet Archive under both `e2soft.com/dispel/html/` [E2-SITE] and `abalonet.com/dispel/` [AB-SITE] — direct links in [`found-media/wayback-recoverable.md`](../found-media/wayback-recoverable.md).

## Setting & story — source: official prologue & scenario pages [E2-SITE]

**World:** the continent **DMAN**, divided into four kingdoms — **DAEMONLON, AESH, YAEM, SHEREG** *(official English spellings vary across E2Soft's own pages: DEAMONLON/DAEMONON, YAEM/YAMM [E2-ENG])*.

**Mythology (from the official prologue; © E2Soft/Abalon, paraphrased):** the gods created DMAN and its people, who turned to war. The destruction-god **Haras** (하라스) descended to slaughter humanity; the creation-god **Bara** (바라) opposed him and the gods split into warring camps. The power-god **Gid** (기드) forged colossal stone giants, the **Galgadol** (갈가돌); in answer **Hallom** (할롬), Bara's son and god of dreams, created **dragons**. Riding a white dragon, Hallom felled Haras, who was **sealed** on DMAN. Mourning the dead, Bara raised the paradise **Elohim** (엘로힘) and departed — but Haras foretold his return when mankind again filled the world.

**Main plot:** the hero — **named "Adon" (아돈) in the pre-release materials, but in the shipped game the player names the character at creation** [OWNER]; the name occurs nowhere in the retail data files [GAMEDATA] — of Daemonlon rises against a tyrannical **Pope** who declares mass heresy, allying with the resistance leader and dragon-summoner **Shem** (쉠). The **final boss is Pope Piachi** (교황 피아치). *(Foreign localizations garble these names — the Russian description renders them "Piatstsi", "DVAN(E)", "DIMONLON" [OG-RU]; the Spanish thread spells the continent "Dman" [ABSOC]; the Korean spellings above are canonical.)*

Story chapters on the site are titled e.g. **여명** ("Dawn") and a chapter set in the **Papal court** (교황청).

## Gameplay systems (confirmed) — sources: [E2-SITE] [NAMU]

- **Morality ("Moral") system** — quest choices shift the hero good↔evil; good unlocks stronger **light magic**, evil stronger **dark magic**. **Spell count is disputed**: the design/marketing total printed from 1999 on is **120 (~80 light / ~40 dark)**, while E2Soft's own English feature page says *"over 40"* and post-release sources count **~41 implemented** [E2-ENG] [SWM] ⇒ read 120 as the plan, the 40-odd figure as what shipped. (Story impact is modest.)
- **Character creation** — **name** (the hero is player-named; "Adon" was only the pre-release/marketing name [E2-ENG] [GAMEDATA]), gender / hair / class.
- **Weapon & armor "editor"** — an enhancement system: insert catalysts to upgrade gear; attempts can **fail and destroy the item**.
- **Party / companions** — a fallen companion drops a **Soul Gem** (소울젬), revived at a **Resurrection Altar** (부활의 제단), one per nation.
- **Adventure skills** — Pickpocket, Haggle, Lockpick, Perception, Trapdisarm; town-to-town **commerce** with variable prices.
- **Attributes** — STR / CON / WIS / AGI.
- **Magic** uses a real-time **casting-time** mechanic.

*(Unused spells, a debug console, and a hidden developer message in retail are documented on TCRF [TCRF] — see [`../lost-media/03-beta.md`](../lost-media/03-beta.md).)*

**Cheat/debug strings inside the retail `Dispel.exe`** (read first-hand 2026-08-19 [GAMEDATA]): `Cheat Enabled`, `Show me the monkey`, `Too cruel`, `Not enough blood`, `Pupil of archmage`, `Avatar comes`, `Turn off the light`. The binary also carries the internal skill/stat vocabulary (`PICKPOCKET`, `LOCKPICK`, `HAGGLE`, `DISARMTRAP`, `DETECTTRAP`, `WIZARDRY`, `HOLYMAGIC`, `DARKMAGIC`, `POLEARM`, `ARCHERY`, `EDGEDWEAPON`, `BLUNTEDWEAPON`, `MORAL`) and English spell symbols beside the localized names — useful both for documentation and for identifying any build.

**The first Korean release has other phrases** (read out of the program of 2000-04-26 on 2026-12-24 [GAMEDATA]): `Cheat Enabled`, then `그래도멋있는말로해야되지않나요` ("shouldn't it be something that sounds good, though?"), `치트키는대충정하지뭐` ("let's just pick any cheat codes"), `자기야너무어두워` ("darling, it's too dark"), `불좀꺼줘` ("turn off the light") and `Show me the Monkey`. The English ones came with a later program. The console with `EVENT`, `TELEPORT` and `GETITEM` is not in it either; it came with patch 1.31, though a picture printed in autumn 2000 shows an older developers' build that had one [CFAN-2612] [CONSOLE-2612].

**Patch 1.31 of June 2000 brings the console back** (read 2026-12-25 [CONSOLE-2612]): 26 commands, answers in Korean, and the phrases `너무잔인해` ("too cruel"), `피가부족해` ("not enough blood"), `Pupil of Archmage`, `Avatar comes`, `자기야너무어두워`, `불좀꺼줘` and `Show me the Monkey`. The programs of 2001 answer in English, "Event executed."

**A third of the ground drawn for the game is never seen** (2026-12-25 [LEFTOVERS-2612]): 18,435 of 55,155 different ground tiles stand on none of its 33 maps. Put together again, they show burnt-out houses, a hall with columns and a stepped pyramid in Shereg, an older forest in Yam, rocks and lava in Aesh. The pyramid, and a tree stump that was replaced, can be seen on pictures of a test build printed in April 2000 [EARLYPICS-2612]. Pictures: [`../assets/beta-build/`](../assets/beta-build/).

**The Tomb of the Former Popes was built twice** (2026-12-25 [PICS-1999-2612]). The film on a magazine's disc of September 1999 and a picture in that issue show it with a great flight of steps and gothic colonnades. The finished tomb has neither, but all the pieces are still in its files. **The English demo of 1999** had a dungeon of the same old pieces: its platform in the shape of a cross, with four posts, lies unused in `dun03.gtl` [DEMO-SHOTS-2612] ([picture](../assets/early-1999/demo_dungeon_1999.jpg)).

**Three looks in one year** (2026-12-25 [PICS-1999-2612]). In February 1999 the screen had a frame of bones and no panel; in May a panel of dark stone with five round slots; from July nearly the panel of the finished game. The words on the screen were English at first: the game was meant for America and Europe before it was meant for Korea, and its dialogue existed in English by 2 October 1999 [ENGLISH-9910-2612]. Pictures: [`../assets/early-1999/`](../assets/early-1999/).

**The two endings are hidden on the second disc** (2026-12-25 [EDITIONS-2612]). The folder `MAP` seems to have a fourth map; two of its three files, `MAP4.BTL` and `MAP4.GTL`, are films. By our reading the first is the good ending (37 s), the second the evil one (48 s). A copy renamed to `.avi` plays in any player. Stills: [`../assets/hidden-on-the-discs/`](../assets/hidden-on-the-discs/).

**When its files were finished** (2026-12-25 [DISC-DATES-2612]). The Korean disc keeps a date for each of the 2,624 files. A quarter were in their last state when Abalon went to London in September 1999, nearly half in January 2000; the events of the side quests were written between 16 February and 5 March 2000, and all maps were saved again in the last nine days of April.

**Localization is baked into the executable**: display strings are hard-coded, so **each language version is a separate build** (PL binary = Polish labels, RU = Russian) [GAMEDATA]. The four classes appear in the PL build as *Rycerz / Wojownik / Łucznik / Mag*. Data files carry text too, localised by overwriting strings in place — which is why the Taiwanese and Spanish copies of the shop and inn database `STORE.DB` still hold leftovers of an **English** version [STOREDB-EN].

**Cross-build evidence (2026-09-14):** the Polish 1.4x executable runs the Spanish data files with only GUI strings changing language [ABSOC-2] — the builds are one engine line differing in string tables; the ES copy-protection check sits at 0x1E18–0x1E21. The KR and TW retail **title / character-creation screens render in English** [OPCSTORY] [RUTEN], so an English title screen is not proof of the English build — look for English in-game dialogue and the vocabulary in [`../lost-media/01-english-demo.md`](../lost-media/01-english-demo.md).

**Guides (added 2026-12-27).** The magazine *PC파워진* printed two guides, in Korean and with pictures of the finished game: [June 2000](https://www.gamemeca.com/magazine/view.php?mgz=pcchamp&ym=2000_6&p=433), twelve pages, 17 missions, the shortest way to the ending for the good and for the evil side; [July 2000](https://www.gamemeca.com/magazine/view.php?mgz=pcchamp&ym=2000_7&p=311), four pages, the same way in 54 small screens [KR-PAGES-2612]. The guide of the HelleS guild, July 2000, is kept [in this repo](../found-media/recovered/helles-stage-guide.md); its first part is lost.

## Cut content (developer-confirmed)

- **The kingdom of DAEMONLON as a playable area.** *(Confirmed from the files themselves 2026-08-06: the string `DAEMONLON` occurs nowhere in the shipped game data; the playable lands are **Aesh, Shereg and Yam**. Note that **NAHASHI — Daemonlon's capital in the pre-release lore — DOES appear in the retail data** as a town name, so Nahashi alone is not a pre-release discriminator [GAMEDATA].)* The official **English feature page** describes it as the *first* area: *"first area called 'Daemonlon' Section contains dark and poisonous swamps take about 20 hours playtime"*, and the story page names **NAHASHI, "capital of DAEMONON"**, as hero Adon's destination [E2-ENG]. ~~Era Korean press (May 1999) had described the same region as the humid poison-rainforest of the **final battle** — so the region migrated from *last* to *first* in the plans before being cut entirely.~~ **Corrected on the page 2026-12-25:** *PC파워진* of May 1999 calls Daemonlon, a wet and poisonous rain forest, the **first** of four planned "Sections", already made at that time; the final battle belongs to the story in the next column (our earlier reading had mixed the two) [PICS-1999-2612]. **So the first country the studio built is the one that was cut.** The shipped game's playable lands are **Aesh, Shereg and Yam** [OWNER] [E2-SITE]. *(A build containing a playable **Daemonlon area**, or the strings `DAEMONLON`/`ADON`, would be a pre-release find of the first order.)*
- **The plan of September 1999** *(found 2026-12-26)* [AB-SITE-2612]. Abalon's own page of features still had five classes, with a **thief** and a **summoner** beside warrior, mage and archer; elves, dwarves, centaurs and halflings; some 120 spells; a hero built down to hair, build and ornaments; network play for 16. In the story Daemonlon had a capital NAHASHI and a port HARLOM; in the finished game NAHASHI is a village of Yam, and its fishermen's village HARL is probably the old port: **two towns of the dropped country seem to live on in Yam** (inference). TERAS in Daemonlon and ANAN in Yam left no trace; JAKALE may have become JAKEN, the capital of Aesh.
- **The 1998–99 proto-lore.** The first previews describe a different world: **"Satanas" (사타나스), five continents**, villain **Cloud Moss of the kingdom Bama**, 120 planned spells — all replaced by the shipped Dman/Harass cosmology by Feb 2000 [KGMA] ([press timeline](../research/press-timeline.md)).
- **The story of spring 1999** *(found 2026-12-26)* [POWERZINE-WEB-2612]. By then the world was already Dman, but the plot was another one. The black stones 지안트, made to help mankind, are turned by 히드러, the god of destruction. Valkyries lock him into four medals of water, fire, air and earth. Five thousand years later the mage 타로 deceives the king to get them; the hero 아돈, the mage 카시케 and the archer 하일 find two. They hear of it from 프뉴마, a mage under a curse. The finished game keeps only names: the town Pneuma and one Medal of the Earth [PICS-1999-2612].
- **Sylph's Wing (실프의 날개)** — an item the developers *"wanted to put in, but couldn't due to circumstances"* — confirmed by Abalon staff themselves in a fan-recorded Q&A, Aug 2000 [HELLES-13QA].
- **"Yam's Spooky Corn" event** — deleted per the official Patch 1.31 release notes [E2-PATCHES].
- **A separate online-only edition.** Era news (Apr 1999): Abalon planned to ship Dispel *"패키지와 온라인게임 2가지 버전"* — a retail package **and** an online-only version [KGMA] ([press index](../research/press-coverage.md)). Only the package shipped; the online ambition survived as the E2넷 battle-server plan and, eventually, Colosseum.
- In the same Q&A the team also described the planned multiplayer as **Battle.net-style, 8 players per room, with multiplayer-only maps (~6-floor dungeons) and server-side character storage** run by an external server company — useful as the design baseline the eventual **Colosseum** shipped against; and stated **Dispel 2 was "thought about, not planned"** [HELLES-13QA].
- **A built-in multiplayer mode over IPX / LAN and "Battle Net"** *(found 2026-12-23)*. The closed beta's title menu offers MULTI PLAY [BETA-2000]; the finished game shows CREDIT in its place. Eight sprites made for the mode stayed on the Korean disc of April 2000 and on the Polish one of 2001, and the program never loads them: a title picture with *IPX / LAN*, *BATTLE NET* and *EXIT MULTI PLAYER*, a character list, a game list, a screen for creating a game, and buttons [DISC-UNUSED]. On release day Abalon said the multiplayer part would follow as a patch [AB-NEWS-2001]; it came as Colosseum, with art of its own. Pictures: [`../assets/beta-build/`](../assets/beta-build/).
- **Three monsters** *(found 2026-12-25)*: another goblin king, another red dragon and another minotaur lie on the Spanish disc of 2002 and are used by no edition [ES-WORKFILES-2612]. Whether they are older than the ones in the game or drafts for Colosseum we cannot tell. Pictures: [`../assets/hidden-on-the-discs/`](../assets/hidden-on-the-discs/).

## Reception (period)

Gamemeca's 24 Jun 2000 review [GMECA-REV] praised the magic and morality systems but criticized frequent **crashes**, dark visuals, awkward animation, and the odd mix of "Korean text with English voice effects."

**Market and sales traces (added 2026-09-14):** on Gamemeca's own auction board two retail copies hammered at **26,000원 and 20,000원** in mid-October 2000 (Diablo II 36–39k the same week) — normal mid-tier value five months after release [GMECA-ADMIN]. **Sales:** 경향신문 of 2000-06-13 reports ten thousand-odd copies sold within a month of the release (found 2026-12-23) [BIGKINDS-2612]. This is most likely the source of the **"1만장 이상"** (10,000+ copies) in a 2011 Korean game-history post, which names no article [DC-CHRONO]. A viewer recalls the game being *"advertised enormously as the Korean Ultima"* [YT-MINE]. The Russian retail build shipped **without multiplayer** although the publisher advertised 8-player IPX/TCP play [RUSSOBIT-NEWS] [KG-REVIEW]; a Taiwanese player reported a progression-blocking bug at the hut NW of Fetae after delivering the king's letter [PTT-MEGA].

## Related / sibling games (disambiguation) — source: [E2-CDX]

E2Soft/Abalon siblings include **Droiyan / Droiyan 2** (드로이얀), **Samguk Tongil** (삼국통일), **War of Mirror** (거울전쟁), **Excalibug** (엑스칼리버그) and **Taejo Wanggun** (태조왕건). See [`e2soft-catalog.md`](e2soft-catalog.md). Do **not** confuse Dispel with the unrelated western studio *AbalonSoft*, the modern Steam game "Dispel", or the "Dispel" OT-security company [LOG].

<!-- Citations — registry: ../research/sources.md -->
[HELLES-13QA]: ../research/sources.md#helles-13qa
[E2-PATCHES]: ../research/sources.md#e2-patches
[E2-ENG]: ../research/sources.md#e2-eng
[KGMA]: ../research/sources.md#kgma
[OWNER]: ../research/sources.md#owner
[GAMEDATA]: ../research/sources.md#gamedata
[SWM]: ../research/sources.md#swm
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
[ABSOC-2]: ../research/sources.md#absoc-2
[OPCSTORY]: ../research/sources.md#opcstory
[RUTEN]: ../research/sources.md#ruten
[GMECA-ADMIN]: ../research/sources.md#gmeca-admin
[DC-CHRONO]: ../research/sources.md#dc-chrono
[YT-MINE]: ../research/sources.md#yt-mine
[RUSSOBIT-NEWS]: ../research/sources.md#russobit-news
[KG-REVIEW]: ../research/sources.md#kg-review
[PTT-MEGA]: ../research/sources.md#ptt-mega
[STOREDB-EN]: ../research/sources.md#storedb-en
[KR-RELEASE]: ../research/sources.md#kr-release
[SHOWS-9901]: ../research/sources.md#shows-9901
[ETNEWS-ARCH]: ../research/sources.md#etnews-arch
[DAILIES-2611]: ../research/sources.md#dailies-2611
[GMECA-NEWS-2611]: ../research/sources.md#gmeca-news-2611
[BETA-2000]: ../research/sources.md#beta-2000
[DISC-UNUSED]: ../research/sources.md#disc-unused
[AB-NEWS-2001]: ../research/sources.md#ab-news-2001
[BIGKINDS-2612]: ../research/sources.md#bigkinds-2612
[GAMEBASE-2612]: ../research/sources.md#gamebase-2612
[CFAN-2612]: ../research/sources.md#cfan-2612
[CONSOLE-2612]: ../research/sources.md#console-2612
[EARLYPICS-2612]: ../research/sources.md#earlypics-2612
[LEFTOVERS-2612]: ../research/sources.md#leftovers-2612
[PICS-1999-2612]: ../research/sources.md#pics-1999-2612
[ENGLISH-9910-2612]: ../research/sources.md#english-9910-2612
[DISC-DATES-2612]: ../research/sources.md#disc-dates-2612
[EDITIONS-2612]: ../research/sources.md#editions-2612
[ES-WORKFILES-2612]: ../research/sources.md#es-workfiles-2612
[DEMO-SHOTS-2612]: ../research/sources.md#demo-shots-2612
[AB-SITE-2612]: ../research/sources.md#ab-site-2612
[POWERZINE-WEB-2612]: ../research/sources.md#powerzine-web-2612
[KR-PAGES-2612]: ../research/sources.md#kr-pages-2612
[GAMEEXPO-2000]: ../research/sources.md#gameexpo-2000
[POWERZINE-ADS-2612]: ../research/sources.md#powerzine-ads-2612
