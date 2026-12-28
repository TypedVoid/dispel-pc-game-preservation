# LOST: Dispel English Demo (`demo00013`) — PRIMARY TARGET

The single most-wanted artifact of this project: the official **English playable demo** of *Dispel*, distributed from E2Soft's website from September 2001 — and made earlier, very likely for the export push around the **Acclaim** deal [E2-HIS] [E2-RELAUNCH]. Source IDs resolve in the [source registry](../research/sources.md).

## Identification (from the archived E2Soft download listing) — [E2-LIST-0202]

| Field | Value |
|---|---|
| Listing title | **디스펠 영문 데모버젼** — "Dispel English demo version" |
| Displayed filename | `Dispel_Eng_D...` (truncated in the table) → **`Dispel_Eng_Demo.exe`** (inferred; `.exe` vs `.zip` unconfirmed — the info page was also login-gated) |
| File size | **349 MB** |
| Date in the listing | **2001-09-25** — the day E2Soft filled its **relaunched** download library (the site reopened on 09-24 with the library still empty; older files carry the same date). **It is not the demo's creation date**, ~~which lies between mid-2000 and this day~~ [E2-RELAUNCH]: **an English demo existed by 2 May 2000, very probably by 20 September 1999** [DEMO-SHOTS-2612] |
| Download count | **174** (2001-12) → 484 → 681 → 947 → 997 → 1,066 → **1,093** (2003-10) — all 7 archived snapshots [E2-LIST-CURVE]; fastest uptake Dec-2001→Feb-2002; **over a thousand downloads**, all through the Korean members-only library |
| E2Soft internal ID | **`demo00013`** (seq 12, category `down01`) |
| Original download gate | `http://www.e2soft.com/kr/download/download.html?id=demo00013&seq=12&sub_code=down01` |
| Original file path (pattern) | `http://www.e2soft.com/kr/download/demo/demo00013_Dispel_Eng_D….exe` — the id plus the original file name |

Sibling files confirm the naming scheme: `demo00016_setup.exe`, `demo00017_excalibug.exe` [E2-DEMO404]. The stored name was the id plus the original file name — 하나포스 mirrored the Korean Mirror War demo as `demo00014_MirrorWarDemo.exe` [HANAFOS-PDS-2611] — so Dispel's file was **`demo00013_Dispel_Eng_D….exe`**, most likely `demo00013_Dispel_Eng_Demo.exe`. The ID↔title mapping is anchored by `demo00017_excalibug.exe` (see [`../research/wayback-e2soft.md`](../research/wayback-e2soft.md)).

## ⭐ What it looks like: the first pictures (2026-12-25) — [DEMO-SHOTS-2612]

![A whole screen of the English demo: a street in the capital of Aesh, the words of a man called Kain in English, and the mark DISPEL DEMO in the upper right corner](../assets/early-1999/demo_game5-b.gif)

One of Abalon's press pictures is a whole screen of an English demo; above it is the original file, 640×480 ([source](https://web.archive.org/web/20030705090248/http://ns.e2soft.com:80/dispel/img/steelbig/game5-b.gif)); three more, of which only small copies survive, bear the same mark ([all seven on E2Soft's page](https://web.archive.org/web/20030424164745/http://ns.e2soft.com:80/dispel/html/screenshot.htm)). More pictures and the places they show: [`../assets/early-1999/`](../assets/early-1999/).

**A copy can be known by:**

- the mark **DISPEL DEMO**, white Gothic letters on two lines, in the upper right corner during play;
- the speaker's name in blue square brackets, `[Kain ]`, the text in orange, English words broken at the end of a line;
- `AESH`, `DMAN` in capital letters; the capital of Aesh, almost exactly as in the finished game;
- an old dungeon with spindle-shaped columns and a platform like a cross, which the finished game does not have.

**Its age:** Abalon's page with these pictures was last changed on **20 September 1999**, two weeks after ECTS 1999 in London; E2Soft copied the files on 2 May 2000. So an English demo is older than the Korean release. Whether the file of 349 MB that E2Soft listed in September 2001 is this demo or a newer one, we do not know.

## Why it is lost (and not on the Internet Archive)

1. The download went through `download.html`, which **required a logged-in E2Soft membership** — the archived handler is a 182-byte JavaScript alert: *"회원으로 로그인을 해 주십시요"* ("Please log in as a member") [E2-GATE].
2. The Wayback crawler could therefore never follow the link to the file.
3. The only direct captures of `/kr/download/demo/…exe` URLs are **HTTP 404** — `demo00013_*.exe` was never captured at all [E2-DEMO404].

⇒ The 349 MB demo binary was **never archived** and must be recovered from a **third party**. Full evidence chain: [`../research/wayback-e2soft.md`](../research/wayback-e2soft.md).

## Why an English demo exists at all — the Acclaim deal [E2-HIS]

E2Soft's own company history lists a **Dispel export contract with Acclaim** and export contracts for **Greece, Poland, Russia, Spain, China, Taiwan**. The three English demos entered on 2001-09-25 (Dispel, Droiyan 2, War of Mirror, all "영문 데모" [E2-LIST-0202]) are E2Soft's **export promo set** — but that date is only the day the relaunched site's library was filled; the demos existed before and had no online home until then [E2-RELAUNCH]. The Western release never shipped — which makes the demo **very likely the only English build ever produced** [OG-RU]. *(Nuance, 2026-10-07: English game **text** — at least the shop and inn database — was produced and handed to the Taiwanese and Spanish licensees [STOREDB-EN]; whether a complete English build existed besides the demo is open.)* That both raises its historical value and points the hunt West. *(2026-10-08: E2Soft did **not** exhibit at ECTS 2001, three weeks before the upload; Mirror War and a Droiyan title were shown there by other Korean firms [ECTS-2001].)* *(2026-10-21: nor at E3 2001 [ECTS-2001] — E2Soft had no show presence in 2001, so the September batch was not booth material.)*

## The date re-read: the demo is older than its listing (2026-11-25) — [E2-RELAUNCH]

Until now we read 2001-09-25 as the day E2Soft released a batch of English demos. The archive says otherwise:

- E2Soft's first site (to September 2001) offered **patches only** — no demo of any game, in any of the five archived versions of its library page.
- The site **reopened in a new version on 2001-09-24** ("이투소프트가 새롭게 개장하였습니다"), with member accounts; that day its download lists were still empty.
- On **2001-09-25** the library was filled. The same date stands on the English demos **and on old files**: the Korean Mirror War demo (a Korean Mirror War demo had already been on a magazine disc a year earlier), the demo of Samguk Tongil, a game of 1999–2000, and a World War II movie.

So the date marks the upload into the new library, nothing more. What this changes:

1. **The demo's age.** It was made between mid-2000 and September 2001. **Corrected 2026-12-25:** an English demo is older than that, see the pictures above; for the file of 2001 both are possible. The earlier end is the likelier one (inference): a beta version of Dispel was handed to Acclaim at E3 in May 2000 (its language is not stated), and the "export English master" was due that summer [KGMA]; and the English data handed to the Taiwanese and Spanish licensees was frozen on mid-2000 data and never revised [STOREDB-EN].
2. **Where it lived first.** Not online. Three CD-sized English demos (349, 394 and 110 MB) and a movie look like a promo kit burned for buyers and licensees. **ECTS 2000** (September 2000) is the first known occasion: E2Soft's first own booth, an English site built days before [E2-ENG], Spanish and Polish producers at the booth [GMECA-ECTS] — the later licensees.
3. **The search window.** Cover discs and mirrors must be read from **mid-2000**, not from September 2001. **Since 2026-12-25: from September 1999** [DEMO-SHOTS-2612]. Our file-level sweep of the Internet Archive's cover discs began at 2001-09 [IA-FULLLIST]; the discs of 2000-05 → 2001-08 were read on 2026-11-25 — no demo [IA-COVER-0008]. **2026-12-26:** those of September 1999 → May 2001 that later sweeps had put aside are read as well, no demo; a [table](../research/coverdisc-corpus.md) shows which months of which magazine are still missing [EARLY-DISCS-2612].
4. **The 1,093 downloads** were downloads by members of a Korean members-only library. Copies abroad travelled another way.

**What the widened window has given so far (2026-11-25):**

- **DemoLand, the main Korean demo site, read for its whole first year** (1,959 game pages, September 2000 → September 2001): no Dispel in any language — although the site did post other Korean publishers' export demos in English, and files of 250 MB and more [DEMOLAND].
- **The daily press** — 전자신문 read in full for every spelling of the game, studio and publisher, and five more dailies by site search: **no English version, no export demo, no release abroad** is ever mentioned; the paper trail of the Acclaim deal gains one voice, E2Soft's investor, who writes in August 2000 that the supply contract was signed at E3 2000 [ETNEWS-ARCH] [DAILIES-2611].
- **ECTS 2000 as the starting point is now better founded:** the Korean game agency reported that export talks widened at that show to Poland, Russia, China and Taiwan — four of the countries Dispel was later licensed to (Taiwan had a publisher for it already in December 1999 [SMEC-TW-2612]) — and E2Soft's chief himself credited the show for his European contracts [ETNEWS-ARCH] [ETNEWS-2001].
- **E2Soft's own first board** (1,338 archived posts) and **PC World Komputer's cover discs of 2000–2001** hold no demo either [E2-BOARDS] [PCWK-DISCS-2611].
- **The Internet Archive's cover discs of 2000-05 → 2001-08**: 2,217 items and 3,158 disc images read file by file — no demo of the batch [IA-COVER-0008].
- **Gamemeca's own news**, every item from December 2000 to May 2002 (5,901 of them): the publisher's portal never announced the English demos — not before the library was filled and not in the eight months after; in that time its E2Soft news is all 태조 왕건 [GMECA-NEWS-2611].
- **Gamemeca's paid members' library**, found 2026-11-25 on a separate host: the staff's list is numbered without a gap through the fortnight around 2001-09-25 and carries E2Soft's own map editor of 09-29 — but none of the three English demos [GMECA-PRE-2611].
- **The home show of July 2001**: DIFECA 2001, organised by E2Soft's sister firm under the theme of Korean games going abroad, with a day for foreign buyers — the organiser's list of 25 exhibited titles has no Dispel; E2Soft's circle showed only 태조왕건 [DIFECA-2001].
- **The wide sweep** — Russian bootlegs and compilations, demo collections of any date, software in Russian and in the languages of the neighbouring countries: 6,764 items with disc images, 17.5 million file paths, **no demo and no Чернокнижник file** [IA-WIDE-2611]. **Chinese-language discs** (2,145 items with images, 6.9 million paths, among them discs of the Taiwanese publisher T-Time): no trial of 神鬼戰將 [IA-CHINESE-2611]. **The dated `cd-roms` collection of 2000-05 → 2003-12**, which the wide sweep missed: 5,787 items with images, 8.6 million paths — nothing [IA-CDROMS-2611]. **Korean-language items on the Internet Archive** (2,406 items, 1,547 with disc images, 7.9 million paths — Korean magazines' discs, collectors' uploads, everything added since September 2026): nothing [IA-KOREAN-2612].

**Could it be older still? (the owner's question, 2026-11-25)** — yes for the English *material*, not shown for an English *demo*:

- **English was in the game from the start.** The interface art is English in every build [OPCSTORY], and the Korean executable carries English class names beside the Korean ones [GAMEDATA]; the **Korean retail build of April 2000 already speaks English** — its review complains of "Korean text with English voices", like a foreign game localised into Korean (Gamemeca 2000-06-24 [GMECA-REV]; printed in 넷파워 2000-07 p.216 [KGMA]); and Abalon's own site had an **English section from October 1999** [AB-CDX]. The studio had pitched the game for the American and European market since early 1999 [KGMA].
- **But the English text is younger.** By our reading of the data, the English lines that reached the Taiwanese and Spanish licensees were written over Korean data of late June 2000 [STOREDB-EN], and the "export English master" was still to be delivered that summer [KGMA]. A demo cut from that translation dates from July 2000 at the earliest — which is why the window above starts at mid-2000.
- **What may be older** is a hand-out for foreign buyers that was not this file: the beta given to Acclaim at E3 in May 2000, or whatever Abalon carried to ECTS in September 1999. With English art and English voices, even the Korean-text build could be shown abroad.
- **Not released in public before the 2001 library, as far as anything shows:** from October 1999 to May 2000 the only download on Abalon's site, in Korean and in English, was the ad video [AB-CDX]; E2Soft's first site carried patches only [E2-RELAUNCH].
- **Checked because of this question:** the Internet Archive's cover and demo discs of **November 1998 → April 2000** — the months before the Korean release, which no earlier sweep covered — were read file by file: 3,229 items, 4,682 disc images, eight million file paths, and **nothing of Dispel's** [IA-COVER-9804].
- **Correction, 2026-12-22 — packed discs.** The four disc sweeps above had a hole: where the Internet Archive keeps a disc image inside a ZIP, RAR or 7z file, we saw only the name of the image and counted the disc as read. They have been opened since: 987 packed images, among them every dated cover disc of 1998-11 → 2004-06 that opens, and no demo [IA-PACKED-2612]. An independent file index of 43,935 Internet Archive items has no Dispel file either [DISCMASTER-2612].
- **A second gap, 2026-12-23 — discs not filed as software.** The sweeps had asked the Internet Archive for *software* only, and 22,877 items with a disc image are filed as something else [IA-MEDIATYPE-2612]. The largest group, the cover discs of the Hungarian game magazines, 2001-06 → 2005-12, is read since: 544 images, no demo [HU-DISCS-2612]. They mattered because the one player known to have had the demo from a magazine CD [REDDIT-AS-2611] had it more likely in 2003–2005 than in 2001–2002.
- **A third gap, 2026-12-23 — titles we had not thought of, and the years 2004–2005.** The archive's whole list of software items with an ISO image, less everything read by us or by DiscMaster, left game discs under Turkish, Portuguese, Slovene and other titles, undated ones and those after June 2004, where our windows had ended [SW-GAP-2612]. 825 of them read, the game magazines of 2000–2005 first: 1163 images, 1,522,579 paths; 404 Turkish discs besides [TR-DISCS-2612]: no demo.
- **A fourth gap, 2026-12-23 — our own limit.** Six of the sweeps had opened only the first 10 or 12 discs of an item, which is nearly always everything, but not for collections: 9,674 images and 15,552 packed archives in 310 items were left [IA-CAP-2612]. 2489 of them are read since, magazine discs first: no demo.
- **A fifth gap, 2026-12-24 — discs the listing hides.** Of a 7z file the Internet Archive shows the members only up to the first large one. We read the headers of these files ourselves now and opened 267 more disc images: no demo [IA-PACKED-2612]. The rest is being read. Of the dated magazine discs of September 2001 → June 2002 on our lists that morning two were left unread, a chess magazine's and a special of *Maximum CD*; that the lists themselves had holes, the next two points show.
- **A sixth gap, 2026-12-24 — discs without an ISO image.** Our lists had held only items with an `.iso`; many magazine discs are kept packed or in another format. 157 such images and the file trees of 849 more discs are read since, among them the British *PC Gamer* of November and December 2001, the Swedish one from September 2001 to October 2002 and *Computer Games* of May 2002: no demo [IA-NOISO-2612].
- **A seventh gap, 2026-12-24 — lists with holes.** Six of the sweeps had taken their lists from unsorted result pages, which lose items: 2,863 of 20 MB and more, 33 of them among the cover discs of 2000-05 → 2001-08 and 379 Korean [IA-PAGING-2612]. The cover-disc sweeps of September 2001 → June 2004, the months after the demo was published, are not concerned. 884 of the missed images are read since: no demo.
- **Unofficial CD sets of 2000–2005, 2026-12-23:** 449 images of *Twilight*, *Crazy Bytes*, *Best of Warez*, *Neo* and the like, with the contents lists of their menus — no Dispel. They carry full games, so this speaks against an English full version going round rather than about the demo [WAREZ-CD-2612].
- **A ninth gap, 2026-12-24 — whole disc sets under titles that say little.** We had chosen from the archive's list by title, and sets such as *Joker - CDs* or *Swedish PC Gamer disc collection* had stayed behind. 859 of their discs are read since, among them the Croatian *Bug* from 2001 to 2005, the Slovenian games magazine *Joker* of August 2001 → January 2002 and the Swedish *DVD Gamer* No. 3 of November 2001, which carried another demo of 439 MB: no Dispel. By size and date 26,162 unread items could still hold it; they are being read [DISC-SETS-2612].
- **A tenth gap, 2026-12-24 — file lists that break off.** The Internet Archive's list of the files on a disc is sometimes cut short without notice, and we had taken such lists as complete. 95 discs of the newer sweeps are read again since, and 255 of the older ones; 53 held more than we had seen, side B of the British *PC Gamer*'s DVD of May 2004 among them: no demo [SHORT-LISTS-2612]. Nor is it on 31 undated cover discs of British computer magazines of 2000–2003, which had escaped every search because of the coded names they were uploaded under, nor on 85 packed discs that the Internet Archive does not file as software [IA-MEDIATYPE-2612].
- **Our own lists checked once more, 2026-12-26 and 27.** Every list since October compared with the archive, file by file: 1,008 images had been left out and are read now [AUDIT-2612]; and a general shelf of 38,832 discs that we had never gone through, 1,047 chosen ones read [SHELF-2612]: no demo. By magazine and month, June 2001 to December 2005: [table](../research/coverdisc-corpus.md) [LATER-DISCS-2612].
- **The magazines' own databases, 2026-12-26.** Many magazines put a database of all their earlier discs on a disc. 42 of them read, none knows *Dispel*; the Swedish *PC Gamer* and the South African *NAG* are closed by them [DISCDB-2612].
- **A magazine made of demos, 2026-12-27.** The British *101 PC Games* brought 101 playable demos on each DVD, in English, from autumn 2002 on. Volumes 1, 2 and 9 are read, no *Dispel*; volumes 3 to 8, all of 2003, are missing; a museum in Portugal lists three of them in the Portuguese edition, which has the same discs as far as we could compare [PC101-2612]. ([Hand task](../research/manual-tasks.md), 1.54.)
- **An Australian magazine, 2026-12-27.** *PC Games Addict*, in English, gave two CDs of demos with each issue from August 2002 on. Its numbers of Christmas 2003 to May 2005 print what is on their discs, no *Dispel*; the discs of the first seventeen, August 2002 to December 2003, are in no collection [PCGA-2612]. ([Hand task](../research/manual-tasks.md), 1.56.)
- **Discs that answer by their records, 2026-12-27.** Redump's records name the demos on many discs that we cannot read: 182 opened, no *Dispel*. The American *Computer Games* has no unknown disc left from June 2001 to December 2005 [REDUMP-DISCS-2612].
- **Korean shareware libraries, 2026-12-23.** The archived game lists of 보물섬 (bomul.com) show that a general download library did carry demos of E2Soft's circle in 2000 — *Samguk Tongil* from 26 April, the Korean *Mirror War* demo from 7 November. Dispel is not in what we could read of them [FTP-LIB-2612].
- **Shareware Korea, 2026-12-24.** A second general library, with files of up to 640 MB. Its role-playing section is complete for June 2001 → January 2002 and has no Dispel; nor has any of the seventeen CDs it posted to its members between May 2001 and October 2002 [INURI-2612].
- **MyFolder and GameSpot Korea, 2026-12-24.** Two large Korean download portals, read list by list. MyFolder's entries of 2001-09-21 → 2001-11-11 — the demo was listed on 2001-09-25 — are saved almost without a gap, and so is its whole role-playing shelf to January 2002; GameSpot Korea's board is complete for 2000-07 → 2002-01. No Dispel. None of the general Korean libraries that can still be read passed the English demo on [KRLIBS-2612].
- **French magazine discs, 2026-12-24.** The French archive abandonware-magazines.org keeps discs that the Internet Archive lacks, among them *PC Team*, *PC Jeux* and *Génération 4*. Its own index of files and 432 discs read directly: no demo [FR-DISCS-2612].
- **Magazine discs by other roads, 2026-12-24.** 484 discs of the Brazilian archive Datassette [DATASSETTE-2612], 233 from Redump's packs [REDUMP-PACKS-2612], 482 images of July 2004 → December 2005 [MAG0405-2612]; the printed contents of every *Домашний ПК* disc to December 2005 and of the Lithuanian *PC Klubas* [MAGTEXT-2612]; the disc catalogues of *PC Guru* and the list of demos of *Навигатор Игрового Мира* [MAGSITES-2612]: no demo.
- **Printed lists instead of discs, 2026-12-25.** *Страна Игр*, the largest Russian games magazine, describes its disc in every issue: all 110 lists from June 2001 to December 2005 read [SI-DISCS-2612]. 24 printed labels of the Latvian *Spēļu Pasaule*, 2003–2007 [LV-PRESS-2612]; the demo lists of the Lithuanian *Žaidimų Šalis*, of *Kompiuterija* and of an Estonian file server [BALTIC-2612]: no demo. **Still unread, and we know where:** six Lithuanian discs of November 2001 → July 2002 in the National Library in Vilnius, and Latvian ones of 2001–2002 in the library of the University of Latvia [BALTIC-LIBS-2612].
- **Chinese portals, 2026-12-23.** Sina's demo library of 2000–2003 is still online, all 570 titles, and has no Dispel [SINA-DEMOS-2612]. Sohu's lists end in June 2001, before E2Soft listed the demo [SOHU-2612]. Eighteen of the 32 portals we asked gave no answer.

## English game data existed — and travelled (2026-10-07) — [STOREDB-EN]

The Taiwanese (Aug 2001) and Spanish (2002) localisers both translated over an **English** `STORE.DB`, the shop and inn database. Their leftovers agree byte for byte and give back **105 English lines** ([`../found-media/recovered/store-db-english-remnants.tsv`](../found-media/recovered/store-db-english-remnants.tsv)). The Polish and Russian translators still worked from Korean. What follows for the hunt:

**Extended 2026-10-08:** a three-layer comparison against the Korean original shows the English layer in **33 fixed-record data files**, not one: shop and inn lines, NPC names and roles (*woodcutter*, *owner of weapon shop*, *herb collector*, *minstrel*, *Shereg King*), weapons and armour, quest and healing items, map objects (signboards, locked doors, statues, gates) — 564 more fragments in [`../found-media/recovered/english-data-remnants.tsv`](../found-media/recovered/english-data-remnants.tsv) [STOREDB-EN]. So the licensees received a **fully English database**. The dialogue scripts are plain text files rewritten whole, so whether they existed in English cannot be tested this way. **Dated:** the English layer sits on 1.31-era data (June 2000 or later), the window in which the English master was due for delivery to Acclaim (about the end of July, as announced on 23 June 2000 [AHAGAMER-2612]); the Polish and Russian files never had it; a field-by-field concordance (English fragment beside the Korean, Polish, Spanish and Chinese string) is in [`../found-media/recovered/english-data-concordance.tsv`](../found-media/recovered/english-data-concordance.tsv) [STOREDB-EN].

1. English data was **in licensees' hands by August 2001**, a month before the demo went online — at least two licensees, probably three (the Greek licensee was to be supplied from July 2001 [ETNEWS-2001]). Each localisation team is a possible holder of English text files or an English build (search plan 2b/2c below).
2. **New identification keys.** A genuine English build or demo must contain these lines in full, e.g. *"…there is a room at 23GOLD. How's that?"* or *"…may the Goddess of Fortune be with you."* A hit on them in anything other than the TW/ES game files points to the English data line.
3. **Unchanged:** the demo's executable and its English UI sprites are not recoverable from anything we hold.

## Cross-corroborated negatives (July 2026 sweeps) — [LOG]

**Western footprint, re-checked 2026-10-08:** Acclaim's regional sites (331 archived pages) [ACCLAIM-REGIONAL], English-language Usenet `comp.sys.ibm.pc.games.*` (~987k messages, 1993–2013) [USENET-PC], magazine OCR on archive.org [IA-FTS-2610] and the open web for the recovered English lines [WEB-2610] — no trace of Dispel as an Acclaim title or of anyone who played the English build. Also negative: Acclaim's own press media of 2000–02 [ACCLAIM-DISCS], the scene release databases [SCENE-DB] and the Korea Game White Papers [KOCCA-WP]. Also negative: E2Soft's Western PR (WWII only, Spain included) [IA-FTS-2610], and the sites of eSofnet and of Dream Enterprise [ESOFNET-WEB] [DREAM-WEB]. **Asia, 2026-10-21:** Taiwanese (Soft World 2001) and mainland (CFAN 2000) magazine OCR, read with spaced characters, shows previews and release blurbs but no trial on any disc [CJK-OCR]; Daum cafes and blogs have no trace of the English demo [DAUM-CHROME]. **Korea's main demo mirror, 2026-10-21:** DemoLand did not carry the English demo between September 2001 and February 2002, although it carried Korean demos of 150–235 MB [DEMOLAND]; the English E3 2001 demo of *Arcturus*, by contrast, reached Softpedia — Wizardsoft exhibited at E3 2001, E2Soft did not [WEB-2610].
**Other countries, 2026-12-24:** the witness's disc may have come from anywhere, so we read the demo lists of games portals in 20 countries, Germany to Russia and Brazil: no Dispel, although some of them offered demos of 400 MB in 2002 [NATPORTALS-2612]. 9.2 million messages in the newsgroups of Europe, Russia, East Asia, Britain, Australia and Chile do not mention the demo either [USENET-NAT-2612]. Poland is not in these counts; the owner has searched it.

**News archives, 2026-12-25:** four Korean games and computer news sites whose articles of 1999–2003 are still online, a fifth in the Wayback Machine, and the complete archives of three Japanese ones do not mention the demo [KR-LIVE-2612] [GAMETIME-2612] [WORLD-NEWS-2612]. On the evening of 25 September 2001, the day of the upload, E2Soft was in the news with another game. State money for foreign versions, which eleven firms got that summer, did not go to E2Soft [EXPORT-AID-2001], and no rating register we could ask knows an English edition [RATINGS-2612]. A check by size over 25 million file names from magazine discs found nothing either [SIZES-2612].

**A Korean library checked by size, 2026-12-25:** the file library of the provider Hanaro (`pds.hananet.net`) is archived for the very weeks after the upload, and its own lists by size show the largest files of seven of its nine game shelves between November 2001 and February 2002. E2Soft's Korean *Mirror War* demo is there, two days after the upload; the English demo of *Dispel* is not, nor any file of its size that could be it [HANANET-2612].

**The other Korean libraries, 2026-12-25:** most file libraries of the Korean providers and portals turn out to be a few catalogues under many names. One of them, **Hitel's**, had never been read for this game. Its members uploaded there themselves, and one of them put up E2Soft's *Excalibug* demo in December 2001; but on the 115 pages that the archive kept there is no *Dispel*, and the shelf is missing for the first two weeks after the upload and for November 2001 [KR-PROVIDERS-2612].

**E2Soft's own channels, 2026-12-26:** in April 2002 E2Soft told the press that the trial of *Taejo Wanggun* could be had from its own site, from the file libraries of the online services and from those of the games webzines [ETNEWS-DAYS-2612]. So its trials did travel. The English demo stands in none of those libraries that we could read; as far as we can see, only E2Soft's own site had it.

Multiple independent sweeps (Korean web; file-search/FTP/Polish; China/Taiwan/Russia; Western mirrors/coverdisc/P2P; two agent deep-dives) all concluded: **the demo is on no indexable source**. Exact strings `demo00013` and `Dispel_Eng_Demo` return **zero** hits anywhere. Specifically ruled out:

- **archive.org** — only full-game items (PL/ES) [IA-DPL] [IA-ES]; coverdisc collections: 0 hits; the only "e2soft" item is Vastian Online [IA-VAST]. **2026-10-23:** 11,604 disc images / archives in 6,280 IA items (cover discs 2001–04, undated items, Korean software incl. the full Gamepia and PCGM runs, demo discs) read file by file — no batch file by name or by size [IA-FULLLIST].
- **Era download mirrors** (3D Gamers, FilePlanet, download.com, GamersHell, Worthplaying, FileFront…) — no Dispel entry in their Wayback CDX [LOG]. That was a weak test, because these sites number their pages; **on 2026-12-24 we read their own lists**: FilePlanet's 125 role-playing demos of June 2000 → June 2002, The Adrenaline Vault, Gone Gold, Games Domain, 3D Gamers, Download.com, Gamer's Hell and six role-playing news sites — still no Dispel [RPGSITES-2612].
- **PC파워진 cover discs Oct 2001 → Feb 2002** — disc guides read on the scans (2026-10-08): no Dispel or English demo; the only E2Soft demo is the Korean Excalibug trial (Dec 2001) [KGMA].
- **Korean coverdisc corpus on archive.org** — ISO directory triage of every PCGM + GamePia issue held in the corpus for **Oct 2001 → Feb 2002** (16 discs; GamePia Sep-2001 closed via printed scans, PCGM has no Sep-2001 item): **no `DISPEL` folder** ([`../research/coverdisc-corpus.md`](../research/coverdisc-corpus.md)); 넷파워/Net Power ruled out (online-games-only) [IA-COVERDISCS]. **2026-12-26:** *PC파워진*, which is not in that corpus, by its printed guides: no trial version of *Dispel* on any disc from August 1999 to February 2002 [PATCH-DISCS-2612].
- **Redump** — catalogues the **Spanish retail 2-CD set** (discs 127429/127430) and the Russian *Чернокнижник* retail disc, but **no demo of any kind** [REDUMP].
- **r/DispelRPG wiki** — catalogues every release/patch/tool [RDR-WIKI], runs its own lost-media hunts [RDR-COLO], lists **no demo**.
- The English host `abalonet.com` — its "download" banner pointed to `dispel_ad4.zip`, captured only as 404 (identified 2026-08-04 as the official **13 MB ad video** [AD-VIDEO], not the demo) [AB-CDX].

## Where it might still exist (search plan, ordered by estimated likelihood)

0. **The preservation community (highest probability).** The people who already saved the patches, ISOs and sites — see **[`../research/community.md`](../research/community.md)**: the Dispel **Discord** (the community's de-facto file stash [RDR-WIKI]), ~~**butcherabsol** [GH-BUTCH]~~ *(closed 2026-12-23, the owner's call)*, the Korean preservationist **mirubackup1** [IA-MIRU], **Doogi** [DOOGI], old-games.ru collectors [OG-RU]. Post a precise request citing `demo00013` / `Dispel_Eng_Demo.exe` / 349 MB / 2001-09-25.
1. **Personal/collector storage** — **1,093 downloads happened** by Oct 2003 [E2-LIST-CURVE] (484 of them by Feb 2002 [E2-LIST-0202]); old HDDs, CD-Rs, backups. Korean retro communities are the door (DCInside lost-media gallery, cafes).
2. **Magazine cover discs.** (a) **Korean**: the un-archived **PC파워진** 2001 cover-CDs — the one magazine that demonstrably covered Dispel [KGMA]; (b) **European, Acclaim-era angle** [E2-HIS]: UK/PL/ES/**GR** discs 2001–2004 — **the archived IA coverdisc corpus is now probed negative on both sides of the release window**: 256 items for 2001-09→2002-06 (2026-08-05) plus **170 items for 2002-07→2004-06, incl. 51 Spanish-language discs around the March-2003 ES release** (2026-08-06); 19 packed items unprobeable — [tool](../tools/ia_coverdisc_triage.py). This sub-lane therefore lives only in **discs IA doesn't hold** and physical collections. The archived PCGM/GamePia corpus was already negative earlier [LOG]. **2026-11-25:** with the demo now dated mid-2000 → September 2001 [E2-RELAUNCH], the cover discs of **2000-06 → 2001-08** come into scope; ~~they have not been read yet~~ read on 2026-11-25 without a find [IA-COVER-0008], and the discs kept packed on the Internet Archive are being opened since 2026-12-22 [IA-PACKED-2612]. **2026-12-22:** a German collector's private index of more than 8,000 discs could be asked [KULTCDS-2612]. **2026-12-23 — the Korean half now has an address:** the National Library of Korea holds the cover discs of ten magazines for 2000–2002, among them six we have never seen (PC Player, V Champ, How PC, PC Sarang, PC Line, hello PC) — [what to ask for](../research/coverdisc-corpus.md#the-national-library-of-korea-has-the-discs-no-archive-holds-found-2026-12-23) [NLK-DISCS-2612]. **2026-12-25 — twenty-three series:** the library has thirteen more, together 408 discs of 2000-06 → 2002-03, and 86 unread ones of September 1999 to May 2000, the months of the English demo of 1999. The magazines print what is on their discs; the pages are known, some forty of them, and the library copies pages to order [NLK-SHELF-2612].
2b. **The Spanish licensee (new 2026-09-14).** Zeta Multimedia published all three games of the English-demo batch on one day, 01-04-2003 (Dispel, Mirror War, Droiyan II), in its budget line TITANIUM ~~, which consisted of exactly these three~~ *(the line had many other games: corrected 2026-12-27)* [ZETA-ISBN]. The division was closed in spring 2005 [SCANS-2612]. A licensee evaluating three Korean titles in 2001–02 was sent English builds or demos; former Zeta multimedia staff (named in [DOBLAJE-ES]) and the Spanish localisation chain are a **non-Korean door** to an English master or demo ([`../research/manual-tasks.md`](../research/manual-tasks.md) 1.13/1.15/1.23). **Confirmed 2026-10-07:** Zeta's translator worked over the English `STORE.DB` [STOREDB-EN].
2c. **The Taiwanese and Greek licensees (new 2026-10-07).** 光譜資訊 also translated from the English data [STOREDB-EN]; before it another Taiwanese firm, 會宇多媒體 (Smec), had announced the game from December 1999 to November 2000 and may have been sent material early (inference) [SMEC-TW-2612]; its 2001 localisation staff are a second non-Korean door (manual-tasks 1.24). The Greek licensee 벤더스인터액티브, to be supplied from July 2001 [ETNEWS-2001], would have received the same package.
3. **ECTS / E3 / TGS press kits & preview discs** — shows confirmed [AB-NEWS-2000] [E2-HIS]; Acclaim-era promo may carry the build or a trailer. **E2Soft did hand out a playable disc at ECTS 2000**, with a beta of its war game: the Greek *PC Master* and the Hungarian *576 KByte* had it [ECTS-PRESS-2612]. **And there may have been an English *Dispel* long before the demo that E2Soft listed in 2001:** its dialogue was in English by 2 October 1999, a month after ECTS 1999 [ENGLISH-9910-2612]. Hunt auctions ([`../research/marketplaces.md`](../research/marketplaces.md)). **Seen on 2026-12-25:** four of Abalon's press pictures come from an English demo and bear the mark `DISPEL DEMO`. The page with them was last changed on 20 September 1999, two weeks after ECTS 1999 [DEMO-SHOTS-2612]. A disc handed out at that show is a likely carrier (inference). **How such a demo gets out (2026-12-28):** Sonnori handed out an English demo CD of *White Day* at ECTS 2000 in London; within days it was on Korean PC networks and web magazines, against the studio's will, and it can still be played today [SHOWDEMOS-2612]. *Dispel*'s demo of September 1999 may have gone the same way. So private copies of the Korean file libraries of autumn 1999 are worth asking for, beside the discs. **Tokyo (2026-12-28):** the game was in the Korean booth on 19 to 21 March 1999, by the organiser's own list, and not on that of September 1999 [TGS99S-2612]. So of the autumn shows only London remains for the English demo.
4. **Split multi-part uploads** — 349 MB was huge for 2001; it may have been re-hosted split into RAR parts (`.rar/.r00…` or 50–100 MB `.001` chunks) on one-click hosts and linked from forums. No trace found yet [LOG].
5. **Korean shareware/PDS mirrors & webhards** — 자료실 archives that mirrored E2Soft demos. Direct search is effectively impossible today (closed, login/본인인증-gated) — reachable only via Korean community members [LOG].
6. **Foreign-language releases** — a Russian *Чернокнижник* or Taiwan *神鬼戰將* disc may contain related promo material; the Taiwan release is now preserved (we hold an ISO; live mirrors exist [PTT-MEGA]) — check its discs for promo extras.
7. **Co-traveller demos** — the Droiyan 2 (`demo00012`) and War of Mirror (`demo00015`) English demos were uploaded the same day [E2-LIST-0202]; a collection containing one likely contains Dispel. **2026-10-08:** Mirror War's sequel went to **eSofnet** (Korea 2001-12, Germany 2002) [ESOFNET-WEB] [IA-FTS-2610], so English Mirror War material may also have passed through eSofnet (inference). **2026-10-21:** the batch *was* mirrored by a third party — Game Best listed its Korean Mirror War demo on 2001-09-26, one day after the upload — but Game Best, which mirrored E2Soft's Korean demos as they appeared (Mirror War 2001-09-26, Taejo Wanggun 2002-04-12, Vastian 2002-12), never listed Dispel or any English demo of the batch, and DemoLand carried neither [GAMEBEST] [DEMOLAND].

## Identification vocabulary — the demo's expected English strings [E2-ENG]

Recovered 2026-08-05 from E2Soft's own English marketing site (built Aug 2000 for the export push): the **official English romanizations** any genuine English build would carry. Useful two ways — (a) grep a candidate file's strings, (b) search the web for pages that could only have come from someone who *played* it:

> Kingdoms **DEAMONLON / DAEMONLON / DAEMONON** (all three spellings official), **AESH**, **YAMM/YAEM**, **SHEREG**, continent **DMAN**, capital **NAHASHI**; hero **ADON** *(pre-release name only — the shipped game lets the player name the hero)*, resistance leader **SHEM**, god **Haras**; characters **Shyas Hearon, Unkus Toom, Hera Toom, Haren Galluc, Jin Monan, Hak Millian, Bandal Pronto, Parchen Mute, Fredric Aesh, Kasra Aesh, Ronin Galluc, Yass Hen, Razkel**.

**Second spelling family — the in-game one (added 2026-08-06)** [GAMEDATA]: the retail data files carry their own romanizations, which differ from the marketing site's. Grep candidates for **both**: *Casra Aesh · Palchen Mute · Gin Monen · Hak Milan · Hara Tume · Haren Galuc · Bandal Frondo* (plus, identical in both: *Fredric Aesh, Yass Hen, Nahashi, Aesh, Shereg, Dman, Shem, Haras*).

**A whole English table of the companions (found 2026-12-25)** [ES-WORKFILES-2612] lies on the Spanish disc: *Unks Tume · Shass Heron · Badal Frondo · Gin Monen · Palchen Mute · Haren Galuc · Hak Milan · Hara Tume*. The English data that went to the licensees used the same spelling, not that of the English site. So these are the forms to expect in the demo (inference), and the ones to search for first.

**Place names from the official maps (added 2026-11-25)** [PCWK-DISCS-2611]: two maps lettered in English survive among IDG's slides. The **"DISPEL PLAYGUIDE" map of DMAN** reads *shereg, aesh, yam, nahashi, jaken, jeya, komae, lawa, kokaf, illem, ~~batajel~~ barajel, ayal, ~~youba~~ youla, ~~hazl~~ harl, mountain karadia, the land of death, white dragon's lair, mystic statues, halom's sactuary* [sic]*, halom's cave, numa's altar, ~~vata's~~ vara's altar, wolve's cave, yeti's cave, mino taur's cave, remains of gods, maze of darkness, hill of earth* (a few more are too small to read). The **in-game map of Aesh** reads *barajel, tetae, mountain kardia, jeya, jaken, komae, guard camp, bandits' cave, goblins' cave*. Note the two spellings of one mountain (*karadia* / *kardia*) ~~and of one village (*batajel* / *barajel*)~~ — as with the names of people, the printed and the in-game families differ. *(Read again enlarged, 2026-12-26: the r of this lettering looks like a t or a z. The map also has* yale, kohale, fnewma *and* mainomai's cave*; the* tetae *of the in-game map is FETAE.)*

**Two discriminators worth knowing when a candidate build appears** [GAMEDATA]:
1. **`DAEMONLON` and `ADON` appear nowhere in retail data** — a build containing either is *pre-release by construction*, not a copy of the shipped game.
2. **The build's `Dispel.exe` is language-specific.** Display strings are hard-coded, so **every locale is a separate binary** [GAMEDATA] — the PL retail exe carries `Czary zwykłe`/`OGNISTA KULA`/`Rycerz`, the RU one `Архимаг`/`Берсеркер`. A genuine English build therefore contains an **exe that exists in no other release**, with English spell/class labels beside the language-neutral symbols (`HEALING`, `CHAINLIGHTNING`, `JUDGMENT`, `TURNUNDEAD`, `PICKPOCKET`, `MORAL`…). Practical test on any candidate: dump its strings — Dispel-ness is proven by the neutral symbols and sprite paths (`inter\item_consumption\1_fireball.spr`), Englishness by the display labels. This also means the demo's binary is **not reconstructible** from anything we hold.
3. **The UI is sprite-based** (`LOAD.spr`, `QUIT.spr`, `Menu\Loading.spr`, `inter\button\*`), so a genuine English build must carry **English UI sprites** — art that survives in no other release. Comparing those sprites against our KR/PL/RU/TW copies is the fastest authenticity test, and it is also why the English demo is not reconstructible from what we hold.
4. **File names mark a build for abroad (added 2026-12-25)** [EDITIONS-2612]. Where the Korean game has `교황.spr`, `기사.spr` and `배경.spr` in `Menu\`, every foreign build that E2Soft made has `Magician.spr`, `Knight.spr` and `Back.spr`; the last two, of August 2001 and August 2002, also read their messages from a text file, `Message.trc`. We expect the first three in the English build as well; with `Message.trc` it would be from after June 2001 (both inference). In a list of files these names are as good a sign as `Dispel_Eng_Demo.exe`.
5. **Place names of the first plan (added 2026-12-26)** [AB-SITE-2612]. Abalon's story page of September 1999 names TERAS, HARLOM, ANAN and JAKALE. No file of the finished editions has these spellings, so a build with one of them, or with a story that begins in Daemonlon, is a very early one. **Do not expect them in the demo:** the English text of the game already said *Jaken* on 2 October 1999 [ENGLISH-9910-2612], the finished name of the capital of Aesh, which JAKALE may have become. NAHASHI, FETAE and ILLEM prove nothing, the finished game has them.
6. **The number on the title screen (added 2026-12-27)** [BUILDS-2612]. All nine finished programs that we could look at write "Ver" and a number into the lower right corner: 1.00 in spring 2000, 1.31 in summer 2000, 1.40 to 1.43 in 2001. Whoever has a demo can date its program by that number at a glance. The demo of 1999 may have none, as the betas have none.

**Web-footprint check (2026-08-05): every one of these unique strings returns *zero* results across indexed search** — no review, forum post, readme dump or listing describing the English build's contents has ever existed on the surviving web [LOG]. The demo's content vocabulary survives *only* on the developer's archived pages — which also means any future hit on these strings is a near-certain lead.

⚠ **Not evidence of an English build (2026-09-14):** the KR and TW retail *title and character-creation screens are in English* [OPCSTORY] — a Taiwanese repro seller's thumbnail shows an English menu with "Ver 1.4" [RUTEN] — and the KR build carries English NPC voice clips and English prologue narration [JAMPURI] [YT-MINE]. A candidate must show English **dialogue text** and the vocabulary above. Likewise, English fragments inside TW or ES data files are translation leftovers, not an English build [STOREDB-EN]. **2026-12-27:** "Ver 1.4" fits: the Taiwanese program shows 1.42 [BUILDS-2612].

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
"Unks Tume" / "Shass Heron" / "Badal Frondo"
Magician.spr Knight.spr Back.spr Message.trc
"Unkus Toom" / "Shyas Hearon" / "Kasra Aesh"
"room at 23GOLD" / "Goddess of Fortune be with you"
```

## Verification checklist (when a candidate file appears)

- [ ] Filename plausibly matches (`Dispel*`, `demo00013*`).
- [ ] Size in the right ballpark (~349 MB total; a part will be smaller).
- [ ] It actually installs/extracts to a **Dispel** build (screenshots match archived art [E2-SITE], sprites/sounds match known formats [GH-RESZY]).
- [ ] In play, the mark **DISPEL DEMO** stands in the upper right corner (true for the demo of 1999 [DEMO-SHOTS-2612]; a later one may differ).
- [ ] Record **exact byte size + MD5/SHA-1** and provenance before anything else.
- [ ] If damaged, **keep it anyway** — partial data may be repairable or fill gaps.

## Current status

**❌ Not yet located** [LOG]. Latest sweep integrated 2026-09-14 — no trace of the bytes; new doors: Zeta Multimedia, the Gamemeca storage map for the Zeus ask, a dead 2019 Korean torrent hash [SWEEP-2608]. 2026-10-07: 105 lines of the English shop and inn text recovered from the TW and ES data [STOREDB-EN]; still no trace of the demo bytes. 2026-11-25: the listing date re-read — the demo predates September 2001 [E2-RELAUNCH]. **2026-12-25: the demo seen for the first time, in a picture of 1999** [DEMO-SHOTS-2612]; still no copy. Active searches: [`../research/search-log.md`](../research/search-log.md); open leads: [`../research/leads.md`](../research/leads.md).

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
[E2-RELAUNCH]: ../research/sources.md#e2-relaunch
[HANAFOS-PDS-2611]: ../research/sources.md#hanafos-pds-2611
[GMECA-ECTS]: ../research/sources.md#gmeca-ects
[ETNEWS-ARCH]: ../research/sources.md#etnews-arch
[DAILIES-2611]: ../research/sources.md#dailies-2611
[E2-BOARDS]: ../research/sources.md#e2-boards
[PCWK-DISCS-2611]: ../research/sources.md#pcwk-discs-2611
[IA-COVER-0008]: ../research/sources.md#ia-cover-0008
[GMECA-NEWS-2611]: ../research/sources.md#gmeca-news-2611
[GMECA-REV]: ../research/sources.md#gmeca-rev
[DIFECA-2001]: ../research/sources.md#difeca-2001
[GMECA-PRE-2611]: ../research/sources.md#gmeca-pre-2611
[IA-COVER-9804]: ../research/sources.md#ia-cover-9804
[IA-WIDE-2611]: ../research/sources.md#ia-wide-2611
[IA-CHINESE-2611]: ../research/sources.md#ia-chinese-2611
[IA-CDROMS-2611]: ../research/sources.md#ia-cdroms-2611
[IA-KOREAN-2612]: ../research/sources.md#ia-korean-2612
[IA-PACKED-2612]: ../research/sources.md#ia-packed-2612
[DISCMASTER-2612]: ../research/sources.md#discmaster-2612
[FTP-LIB-2612]: ../research/sources.md#ftp-lib-2612
[KULTCDS-2612]: ../research/sources.md#kultcds-2612
[NLK-DISCS-2612]: ../research/sources.md#nlk-discs-2612
[SINA-DEMOS-2612]: ../research/sources.md#sina-demos-2612
[SOHU-2612]: ../research/sources.md#sohu-2612
[IA-MEDIATYPE-2612]: ../research/sources.md#ia-mediatype-2612
[HU-DISCS-2612]: ../research/sources.md#hu-discs-2612
[REDDIT-AS-2611]: ../research/sources.md#reddit-as-2611
[SW-GAP-2612]: ../research/sources.md#sw-gap-2612
[TR-DISCS-2612]: ../research/sources.md#tr-discs-2612
[IA-CAP-2612]: ../research/sources.md#ia-cap-2612
[WAREZ-CD-2612]: ../research/sources.md#warez-cd-2612
[IA-NOISO-2612]: ../research/sources.md#ia-noiso-2612
[IA-PAGING-2612]: ../research/sources.md#ia-paging-2612
[INURI-2612]: ../research/sources.md#inuri-2612
[KRLIBS-2612]: ../research/sources.md#krlibs-2612
[FR-DISCS-2612]: ../research/sources.md#fr-discs-2612
[DATASSETTE-2612]: ../research/sources.md#datassette-2612
[REDUMP-PACKS-2612]: ../research/sources.md#redump-packs-2612
[MAG0405-2612]: ../research/sources.md#mag0405-2612
[MAGTEXT-2612]: ../research/sources.md#magtext-2612
[MAGSITES-2612]: ../research/sources.md#magsites-2612
[SMEC-TW-2612]: ../research/sources.md#smec-tw-2612
[RPGSITES-2612]: ../research/sources.md#rpgsites-2612
[NATPORTALS-2612]: ../research/sources.md#natportals-2612
[USENET-NAT-2612]: ../research/sources.md#usenet-nat-2612
[DISC-SETS-2612]: ../research/sources.md#disc-sets-2612
[SHORT-LISTS-2612]: ../research/sources.md#short-lists-2612
[ECTS-PRESS-2612]: ../research/sources.md#ects-press-2612
[ENGLISH-9910-2612]: ../research/sources.md#english-9910-2612
[EDITIONS-2612]: ../research/sources.md#editions-2612
[ES-WORKFILES-2612]: ../research/sources.md#es-workfiles-2612
[KR-LIVE-2612]: ../research/sources.md#kr-live-2612
[GAMETIME-2612]: ../research/sources.md#gametime-2612
[WORLD-NEWS-2612]: ../research/sources.md#world-news-2612
[EXPORT-AID-2001]: ../research/sources.md#export-aid-2001
[RATINGS-2612]: ../research/sources.md#ratings-2612
[SIZES-2612]: ../research/sources.md#sizes-2612
[HANANET-2612]: ../research/sources.md#hananet-2612
[KR-PROVIDERS-2612]: ../research/sources.md#kr-providers-2612
[SI-DISCS-2612]: ../research/sources.md#si-discs-2612
[LV-PRESS-2612]: ../research/sources.md#lv-press-2612
[BALTIC-2612]: ../research/sources.md#baltic-2612
[BALTIC-LIBS-2612]: ../research/sources.md#baltic-libs-2612
[DEMO-SHOTS-2612]: ../research/sources.md#demo-shots-2612
[NLK-SHELF-2612]: ../research/sources.md#nlk-shelf-2612
[AB-SITE-2612]: ../research/sources.md#ab-site-2612
[ETNEWS-DAYS-2612]: ../research/sources.md#etnews-days-2612
[EARLY-DISCS-2612]: ../research/sources.md#early-discs-2612
[PATCH-DISCS-2612]: ../research/sources.md#patch-discs-2612
[BUILDS-2612]: ../research/sources.md#builds-2612
[AUDIT-2612]: ../research/sources.md#audit-2612
[SHELF-2612]: ../research/sources.md#shelf-2612
[LATER-DISCS-2612]: ../research/sources.md#later-discs-2612
[DISCDB-2612]: ../research/sources.md#discdb-2612
[PC101-2612]: ../research/sources.md#pc101-2612
[SCANS-2612]: ../research/sources.md#scans-2612
[REDUMP-DISCS-2612]: ../research/sources.md#redump-discs-2612
[PCGA-2612]: ../research/sources.md#pcga-2612
[SHOWDEMOS-2612]: ../research/sources.md#showdemos-2612
[AHAGAMER-2612]: ../research/sources.md#ahagamer-2612
[TGS99S-2612]: ../research/sources.md#tgs99s-2612
