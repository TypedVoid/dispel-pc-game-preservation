# assets/

Recovered **images** live here — official screenshots and character art pulled from the Internet Archive, plus any scans contributors provide (magazine pages, box art, disc labels).

- Small images (`.jpg` / `.gif` / `.png`) **are** committed to git (see the allow‑list in [`../.gitignore`](../.gitignore)) so the repo is self‑contained for identification.
- Large binaries (ISOs, demos, videos) are **not** committed — track those with checksums in [`../found-media/`](../found-media).

## Inventory

**[`anakin-beta-cd/`](anakin-beta-cd/)** — 11 pictures of the **Colosseum beta CD v1.0** (labelled "디스펠 멀티 베타시디") + Dispel retail set (© Anakin, 2008; the only known photographic record of the beta disc; provenance, MD5s and a table that tells the discs apart inside).
**[`anakin-mirrorwar-beta/`](anakin-mirrorwar-beta/)** — 7 photos of the **Mirror War: Silver Woman beta CD** (© Anakin, 2008; co-traveller line; provenance + MD5s inside).

**[`idg-pl-show/`](idg-pl-show/)** — IDG Poland's Dispel promo show of March 2001, recovered from *PC World Komputer* cover CDs: four slides at original bytes (the **Korean big box**, the Korean discs, the "DISPEL PLAYGUIDE" map of DMAN, the date slide) and overview sheets of all 25 slides and of the teaser video; provenance and descriptions inside.

**[`beta-build/`](beta-build/)** — what the lost closed beta of the base game (early 2000) looked like: five web screenshots from Sohu's preview of January 2001, with **MULTI PLAY** in the title menu, two larger ones from the Beijing magazine *Computer Fan* of autumn 2000, one of them with a developer's test messages on the screen, places in Yam and Shereg then and now, a picture with the words "Beta Ver." from the Korean *PC파워진* of March 2000, older scenery, buildings and the old Tomb of the Former Popes put together from the finished game's files, and a sheet of the four unused multiplayer screens on the Korean retail disc; provenance, MD5s and descriptions inside. **[`beta-build/prints/`](beta-build/prints/): all 65 printed pictures of the test builds, each in its own file.**
**[`early-1999/`](early-1999/)** — how the game looked before that: twelve pictures from the Korean *PC파워진*, February to November 1999, with three older screens; the game's **dialogue in English on a maker's screen, 2 October 1999**; ⭐ **the only known pictures of the lost English demo, with the mark DISPEL DEMO**; and Abalon's three English slides. **The originals of the demo's screen and of two slides, 640×480, and [`early-1999/prints/`](early-1999/prints/): all 46 printed pictures from December 1998 to November 1999, each in its own file.**
**[`colosseum/`](colosseum/)** — the multiplayer version of 2001: the four pictures printed in a magazine, Abalon's banners, and the names of ten lost screenshots of January 2001.
**[`patch-1.22/`](patch-1.22/)** — the lost Korean patch 1.22 on a magazine's disc of July 2000: the printed guide with folder and file name, the disc, the line on the case, the cover, and how to know the discs.
**[`patch-1.23/`](patch-1.23/)** — the same for patch 1.23: the printed line with folder and file name, the disc's menu, the disc.
**[`trailer-1999-09/`](trailer-1999-09/)** — the disc with the first film of the game, a magazine's supplement of September 1999: the printed line with folder and file name, the disc's menu, the disc, and how to know it.
**[`adverts/`](adverts/)** — whole pages of advertisement from Korean magazines, among them one of January 2000 with a large portrait of Yass Hen that was unknown to us, the one with the pictures of the test build, and the one for *Colosseum*.
**[`pungun-online/`](pungun-online/)** — two screens of 풍운 온라인, the online game that Abalon planned after *Dispel* and never released, from a magazine of May 2000.
**[`hidden-on-the-discs/`](hidden-on-the-discs/)** — what the retail discs hold and nobody sees: stills from the **two endings, which lie on the second disc as a "fourth map"**; three unused monsters from the Spanish disc; the network screens that the Russian edition translated for nothing.

**[`tw-press/`](tw-press/)** — three listings from the Taiwanese magazine *軟體世界*, December 1999 → August 2000: the game under its first Taiwanese publisher and its first Chinese title, 封魔誌; and three of E2Soft's press pictures of 2001 at full size, with English captions.

**[`e2soft-site/`](e2soft-site/)** — the pictures of the publisher's pages of the game: the Korean page, the English page of August 2000 with its menu, the box in the shop, banners.

**[`image-manifest.tsv`](image-manifest.tsv)** lists **every picture of the game that is really saved from E2Soft's server: 63 addresses, 47 different pictures held here**, each with its address in the Internet Archive, size, MD5 and place in this repository. *(Made anew 2026-12-25. The older list named 27 pictures; 16 of its addresses led to HTML pages that the server had sent with status 200 when the pictures were gone. The real copies lie at the server's second name, `ns.e2soft.com`.)*

## How to populate

```bash
python ../tools/wayback_grab.py --images     # fetches the saved pictures of the game's pages + checksums
```

The tool asks both names of the server and takes only answers of an image type (corrected 2026-12-25).