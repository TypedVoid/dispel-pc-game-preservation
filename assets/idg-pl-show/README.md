# IDG Poland's Dispel promo show (March 2001)

**What it is:** the "coming soon" presentation that *PC World Komputer* put on its regular May 2001 cover CDs to announce the jubilee issue with the Polish *Dispel* — a 2-minute teaser video and a 25-picture slide show, with two small Delphi programs to play them. Its video is the file IDG also offered on its own server as `dispel.avi` and which we had listed as lost [IDG-CYBERJOY].

**Where it comes from:** folder `UWAGA! Nadchodzi!/` on CD 5A/2001 (#83) and folder `IDG-Dispel-Show/` on CD 5B/2001 (#84), both on the Internet Archive [PCWK-DISCS-2611]. Secured 2026-11-25 with [`tools/ia_extract_folder.py`](../../tools/ia_extract_folder.py), which reads only the folder's sectors out of the disc image.

**Hashes:** all 28 files in [`../../found-media/manifests/idg-dispel-show.tsv`](../../found-media/manifests/idg-dispel-show.tsv) — 55,028,477 bytes. The two discs are independent pressings, and 27 of the 28 files are bit-identical on both; only the launcher differs (two builds, 1½ hours apart, on 2001-03-22).

**What is in this folder:** four of the slides at their original bytes and five overview sheets we made (thumbnails of every slide and of 32 video frames). The video, the other slides and the two programs are not committed — repository policy for binaries and large sets; the manifest lets anyone re-extract them.

> ⚖️ The pictures are IDG Poland's and E2Soft's promotional material of 2001, kept here for documentation and identification.

## The video — `Data/dispel.avi`

| | |
|---|---|
| Size / date on disc | **43,984,978 bytes**, 2001-03-18 20:38:48 — the size and day of the file on IDG's server [IDG-CYBERJOY] |
| MD5 / SHA-256 | `1fc21d5fa6eb7ff7cc52f00ef0091ff3` / `c8516790764b664472f5819d401b2934558ab83d011af265b7d543acb730484f` |
| Format | AVI, 640×480, 25 fps, **3,199 frames = 2 min 8 s**; video Indeo 3.2 (`IV32`), sound PCM 16-bit mono 22,050 Hz |
| Content | IDG.pl logo, then Polish captions over black: *"Tego jeszcze w Polsce nie było! Sensacja…, niesamowita…, niewiarygodna…, ale ten jeden raz prawdziwa… jeden raz na 15 lat… — 15 lat PC World Komputer! — Już w kwietniu…, tylko u nas…, po polsku… na dwóch płytach CD rewelacyjna gra fabularna RPG"*; the Dispel logo with the hooded figure; then the game's own art — portraits, monster sprites, story paintings — under the words *ludzie, monstra, wiara, …i przeznaczenie, wojny, pożogi, krucjaty, miecze, topory, Centaury, terror i krew, ogień i śmierć, Armageddon!*, closing on *"– spraw, aby nastał pokój…"* |

It is IDG's own Polish teaser, cut from the game's artwork; it shows no interface text and no spoken or written English. Overview: [`sheet_video_1.jpg`](sheet_video_1.jpg), [`sheet_video_2.jpg`](sheet_video_2.jpg) (one frame every four seconds).

## The slide show — `Data/Src/*.jpg` (25 pictures, 800×600, 10,240,171 bytes)

Made on 2001-03-18 (screens) and 2001-03-19 (caption slides). Overview: [`sheet_slides_1.jpg`](sheet_slides_1.jpg), [`sheet_slides_2.jpg`](sheet_slides_2.jpg), [`sheet_slides_3.jpg`](sheet_slides_3.jpg).

| Slide | What it shows |
|---|---|
| [`0.jpg`](slide_0.jpg) | **A map of the continent DMAN titled "DISPEL PLAYGUIDE"**, lettered in English — *shereg, aesh, yam, nahashi, the land of death, mountain karadia, maze of darkness, hill of earth, white dragon's lair, yeti's cave, remains of gods* and more; on the south coast of Yam *harl*, probably the port HARLOM of the first plan [AB-SITE-2612]. **Confirmed by the owner (2026-11-25): this is the map of DMAN that came as a bonus with the Korean edition** [OWNER] — the "world map" of the Korean box [NAMU]. The slide is the only reproduction of it we have (800×600) |
| [`00.jpg`](slide_00.jpg) | Logo and hooded figure (Yass Hen) with the line **"Już 23 IV w Jubileuszowym Wydaniu PCWK!"** — the jubilee issue was announced for 23 April 2001 |
| `1.jpg` | The in-game map of Aesh — tabs AESH / YAM / SHEREG; *barajel, tetae* (= FETAE)*, mountain kardia, jeya, jaken, komae, guard camp, bandits' cave, goblins' cave* |
| `2.jpg` | **The character-creation screen with English labels** — CLASS: KNIGHT / WARRIOR / ARCHER / MAGICIAN; BONUS; SKILL: EDGED WEAP., BLUNTED WEAP., ARCHERY, POLE ARM, WIZARDRY; "CLASS Knight", H P 097, M P 026 |
| `3.jpg` – `6.jpg`, `8.jpg` | Play: a walled town, a village, a smithy interior, a snowbound village with the spell bar open, a market |
| `7.jpg` | The inventory and item screen — INVENTORY, H P / M P / STR / AGI / WIS / CON / OFF / DEF / TOH / TOD / MAG, DURATION, RESISTANCE, FLAME, DRAIN |
| `9.jpg` | A throne room with the king's portrait |
| `90.jpg` – `99.jpg` (without 990, 991) | Combat and spells: bears on ice, pillars of light over lava, demons, cave fights with the automap drawn, horned statues and goblins in snow, lightning, green golems |
| [`61.jpg`](slide_61.jpg), `931.jpg`, `991.jpg` | **Photographs of the Korean retail set** — both game discs (rim text *"Electronic Entertainment Soft • E2 • PC GAME • CD-ROM"*, "CD 1" / "CD 2", the E2 mark) and the jewel case — tinted, with the slogan *"musisz je mieć! … bo… po prostu … nie możesz ich nie mieć!"* |
| [`990.jpg`](slide_990.jpg) | **A product shot of the Korean big box** — "2CD" badge, logo, hooded figure (Yass Hen), the E2 mark, a yellow **"DELUXE PACK"** sticker with Korean text (an event of some kind — *"스크린 … 이벤트"*), black-and-yellow hazard stripes on the side, and at the bottom **two green oval rating marks side by side**, each with a short caption — too small to read here, but two marks fit the two rating records of 2000-02-11 [GRAC-RATING]. The first picture of the Korean box in this repository |

**What the screens do and do not tell us.** Interface art in English is normal for this game: the Korean and Taiwanese retail builds also draw the title and character-creation screens in English [OPCSTORY] [RUTEN], while the finished Polish build names the classes in Polish [GAMEDATA]. Checked against our own files: the Korean retail executable holds exactly these four class names in English — `Knight`, `Warrior`, `Archer`, `Magician` — beside its Korean tables [GAMEDATA]. So on 18 March 2001 IDG was capturing the **Korean build**, the one it was translating; nothing on the slides needs an English build. The product photographs and the play-guide map are E2Soft's own material: IDG had the publisher's kit in hand four days before the licence was announced [ETNEWS-2001].

## The two programs

`SShow.exe` (406,528 bytes) plays the slides; `Dispel.exe` (396,800 bytes) is the launcher. Both are Borland Delphi programs; we have hashed them and read their strings, and have not run them. The launcher (built 2001-03-22) is written to play two videos — `DATA\DISPEL.AVI` and **`DATA\PROLOG.AVI`**. The second is not on either disc: it is the other file of IDG's server listing, `prolog.avi` (57,230,432 bytes), still wanted [IDG-CYBERJOY].

[IDG-CYBERJOY]: ../../research/sources.md#idg-cyberjoy
[PCWK-DISCS-2611]: ../../research/sources.md#pcwk-discs-2611
[NAMU]: ../../research/sources.md#namu
[OPCSTORY]: ../../research/sources.md#opcstory
[RUTEN]: ../../research/sources.md#ruten
[GAMEDATA]: ../../research/sources.md#gamedata
[ETNEWS-2001]: ../../research/sources.md#etnews-2001
[GRAC-RATING]: ../../research/sources.md#grac-rating
[OWNER]: ../../research/sources.md#owner
[AB-SITE-2612]: ../../research/sources.md#ab-site-2612
