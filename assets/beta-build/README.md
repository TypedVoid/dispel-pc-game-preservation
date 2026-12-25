# What the first test build looked like (early 2000)

No copy of the base game's closed beta is known. These pictures show what we would recognise it by: five web screenshots of a build from the beta's time, two larger ones printed in a Chinese magazine, one from a Korean magazine with the words "Beta Ver." on the screen, and the multiplayer screens that Abalon drew for that game, took out, and left on the finished discs.

## 1. Five screenshots from Sohu — `sohu_001.jpg` … `sohu_005.jpg`

**Where they come from:** the Chinese portal Sohu's preview of the game, then called *封魔志 (Dispel)*, archived on 2001-01-11 [SOHU-2612]. Each is 200×150 pixels, kept here at its archived bytes. The page is unsigned as to the pictures' origin; they look like Abalon's or E2Soft's own press material (our inference). The title is that of the first Taiwanese publisher, Smec, which announced the game as 封魔誌 until November 2000; the set may have reached Sohu through that firm (inference) [SMEC-TW-2612].

| File | Archived | Bytes | MD5 | What it shows |
|---|---|---|---|---|
| [`sohu_001.jpg`](sohu_001.jpg) | [2001-06-12](https://web.archive.org/web/20010612162713/http://games.sohu.com:80/images/news/newproducts/dispel/001.jpg) | 5,785 | `4abdeed4919bea122a708142c48a2659` | title screen in a window, with Yass Hen; menu **NEW GAME / LOAD GAME / MULTI PLAY / REPLAY INTRO / QUIT**, no version number |
| [`sohu_002.jpg`](sohu_002.jpg) | [2001-06-12](https://web.archive.org/web/20010612164808/http://games.sohu.com:80/images/news/newproducts/dispel/002.jpg) | 6,675 | `1c001b2efb6cf0227a1d7284015b6ccd` | a shop with its buy / sell / exit panel and Korean dialogue; larger in section 2 |
| [`sohu_003.jpg`](sohu_003.jpg) | [2001-09-10](https://web.archive.org/web/20010910220623/http://games.sohu.com:80/images/news/newproducts/dispel/003.jpg) | 6,595 | `a6cce1b48f0231e9c024ced83e50b9d4` | a spell cast outdoors, in **Yam**, spell icons unfolded; the landscape is older than the finished one (section 3). In the top-left corner a short white word and under it, in red, most likely `Cheat Enabled` [CONSOLE-2612] |
| [`sohu_004.jpg`](sohu_004.jpg) | [2001-06-12](https://web.archive.org/web/20010612180433/http://games.sohu.com:80/images/news/newproducts/dispel/004.jpg) | 6,751 | `934544489dc29749fa635a2751af0070` | character creation, the four classes in English |
| [`sohu_005.jpg`](sohu_005.jpg) | [2001-06-12](https://web.archive.org/web/20010612182346/http://games.sohu.com:80/images/news/newproducts/dispel/005.jpg) | 6,989 | `f46b428baec9d687716586d8ededaa71` | inventory and the shop's price list in Korean |

The game runs in a window in all five. The title bars are too small to read letter by letter; on 001 and 004 the outline fits "ABALON Entertainment", on 002, 003 and 005 it fits `FPS : …, X : …, Y : …`, a counter whose format string is still in the finished program.

**Why we date them to the beta:** *PC파워진* (March 2000) printed the same title screen, with the same five menu items, under the caption *"디스펠 베타 버전의 메뉴화면"* — the menu of Dispel's beta version [BETA-2000]. The finished Korean game has **CREDIT** where the beta has **MULTI PLAY** [DISC-UNUSED]. It also prints its version number in the bottom right corner of the title screen, from "Ver 1.00" on; Sohu's picture has none.

**The two title pictures.** The game has two, shown behind the same menu: Yass Hen in his hood, as on `sohu_001.jpg`, and a knight. The sprite with Yass Hen is called `교황.spr`, "pope"; the name does not fit the figure, which the project owner identifies as Yass Hen [OWNER]. The knight stands on a second printed picture with MULTI PLAY, in *PC파워진* of July 2000 [BETA-2000].

## 2. Two pictures printed in Beijing — `cfan_2000-19_shop.jpg`, `cfan_2000-19_event4.jpg`

**Where they come from:** the page on 封魔志 (Dispel) in the magazine *Computer Fan* (电脑爱好者), No. 19 of 2000, p. 51, about 1 October 2000 [CFAN-2612]. They lie in the PDF of the [scanned year](https://archive.org/details/2005_20220814) (page 1414) as separate files, black and white, 320×240 pixels, half the size of the game's screen; kept here at their original bytes.

| File | Bytes | MD5 | What it shows |
|---|---|---|---|
| [`cfan_2000-19_shop.jpg`](cfan_2000-19_shop.jpg) | 19,298 | `940da9999e8342f08ba52c042592e0c6` | the shop of `sohu_002.jpg`, without the window's title bar. The shopkeeper's words are not in the finished Korean game |
| [`cfan_2000-19_event4.jpg`](cfan_2000-19_event4.jpg) | 18,932 | `8cdf498c5c31fc12e01ababe9b3db7ee` | outdoors in **Yam**, among mushrooms and flowers; not in Sohu's set. **Top left, a developer's test messages:** `EVENT(4)` · `4 이벤트가 실행?습니다` ("event 4 was executed") · dim, `이벤트가 실행되었습니다.` ("the event was executed") · `setmap` |

![The hero in a meadow with large mushrooms; in the top left corner the test messages EVENT(4) and setmap](cfan_2000-19_event4.jpg)

**Why the second one matters:** none of the nine programs we know, from the first release to the Taiwanese edition, can write these four rows. In the finished game event 4 leads from Aesh to Yam by the one command `setmap(4)`, which is what the screen says and what the landscape shows; but the landscape is older than the finished one (section 3). The picture was therefore taken on a developers' build that we do not know from anywhere else (our inference) [CFAN-2612] [CONSOLE-2612].

![Above, the corner of the picture enlarged; below, the four rows as we read them, one syllable open](event4_corner_read.png)

*The corner enlarged six times, and our reading below it, drawn with the letters of Windows. Made by us; the third row, dim on the picture, is drawn in red because patch 1.31 writes it so. 251,990 bytes, MD5 `9db14dc35e446e1d1308a570a047dc9d`.*

## 3. Yam before it was finished — `yam_then_and_now.jpg`, and the words "Beta Ver." — `pcpowerzine_2000-03_snow.jpg`

![Left, the two old pictures; right, the same places in the finished game, with other plants](yam_then_and_now.jpg)

Left the pictures from *Computer Fan* and Sohu, right the same two places in Yam, drawn from the map of the finished game with [`tools/map_shot_find.py`](../../tools/map_shot_find.py) (people and panels left out, a little brighter than in the game). Paths, rocks and water agree; **the mushrooms and flowers were changed before 25 April 2000**, the date of the finished map [MAPS-2612]. This is the quickest test for an early copy during play. Made by us; 209,607 bytes, MD5 `14f96cd04e4bfec69624d3ddf9b4dac7`.

![A battle in the snow; in the top right corner two lines of small white text, the second beginning Beta Ver.](pcpowerzine_2000-03_snow.jpg)

A picture of the beta from *PC파워진* of March 2000, p. 204, as Gamemeca's [magazine viewer](https://www.gamemeca.com/magazine/view.php?mgz=pcchamp&ym=2000_3&p=167) shows it, enlarged; below it the top right corner once more. Two small white lines stand there. The second begins **"Beta Ver."**; the digits cannot be read [BETA-2000]. The dark area at the lower left is ours: another picture of the page lies over it. 60,777 bytes, MD5 `380e866af013f6112c9d007daa24c070`.

## 4. The multiplayer screens left on the discs — `unused_multiplayer_screens.jpg`

A sheet we made (four 640×480 pictures, reduced; MD5 `ebdda2ab839bec17509dbffe3e04b42c`) from sprites on the owner's **Korean retail disc of 27 April 2000**. The finished game never loads them [DISC-UNUSED].

![Four unused multiplayer screens: a title picture with IPX / LAN and BATTLE NET, a character list, a game list and a screen for creating a game](unused_multiplayer_screens.jpg)

| Place | Sprite | What it shows |
|---|---|---|
| top left | `Menu\MBack.spr` | "DISPEL — MULTI PLAYER", with **IPX / LAN · BATTLE NET · EXIT MULTI PLAYER** and "© 2000 ABALON STUDIO" |
| top right | `Menu\SelectCharBg.spr` | CHARACTER LIST: name, class, H.P, M.P, level |
| bottom left | `Menu\SelectGameBG.spr` | GAME LIST, GAME INFO, USER INFO |
| bottom right | `Menu\CreateGameBG.spr` | MAP LIST, GAME NAME, PASSWORD, REPEAT, MAP INFO |

Four smaller sprites belong to them: the menu button `MULTI.SPR` ("MULTI PLAY"), `MButton.spr` ("IPX / LAN"), `MultiBtn.spr` and `MultiSlotButton.spr`. All eight are bit-identical on the Polish disc of April 2001; the Spanish edition no longer has them.

Take them out yourself with [`tools/is5_cab_read.py`](../../tools/is5_cab_read.py):

```bash
python tools/is5_cab_read.py <image of CD1> --extract "^Menu/(MULTI|MBack|MButton|SelectChar|SelectGame|CreateGame)" --out out --png
```

> ⚖️ Pictures © Abalon Studio / E2Soft, kept here for documentation and identification.

[SOHU-2612]: ../../research/sources.md#sohu-2612
[BETA-2000]: ../../research/sources.md#beta-2000
[DISC-UNUSED]: ../../research/sources.md#disc-unused
[OWNER]: ../../research/sources.md#owner
[SMEC-TW-2612]: ../../research/sources.md#smec-tw-2612
[CFAN-2612]: ../../research/sources.md#cfan-2612
[CONSOLE-2612]: ../../research/sources.md#console-2612
[MAPS-2612]: ../../research/sources.md#maps-2612
