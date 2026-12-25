# assets/

Recovered **images** live here — official screenshots and character art pulled from the Internet Archive, plus any scans contributors provide (magazine pages, box art, disc labels).

- Small images (`.jpg` / `.gif` / `.png`) **are** committed to git (see the allow‑list in [`../.gitignore`](../.gitignore)) so the repo is self‑contained for identification.
- Large binaries (ISOs, demos, videos) are **not** committed — track those with checksums in [`../found-media/`](../found-media).

## Inventory

**[`anakin-beta-cd/`](anakin-beta-cd/)** — 8 photos of the **Colosseum beta CD v1.0** (labelled "디스펠 멀티 베타시디") + Dispel retail set (© Anakin, 2008; the only known photographic record of the beta disc; provenance + MD5s inside).
**[`anakin-mirrorwar-beta/`](anakin-mirrorwar-beta/)** — 7 photos of the **Mirror War: Silver Woman beta CD** (© Anakin, 2008; co-traveller line; provenance + MD5s inside).

**[`idg-pl-show/`](idg-pl-show/)** — IDG Poland's Dispel promo show of March 2001, recovered from *PC World Komputer* cover CDs: four slides at original bytes (the **Korean big box**, the Korean discs, the "DISPEL PLAYGUIDE" map of DMAN, the date slide) and overview sheets of all 25 slides and of the teaser video; provenance and descriptions inside.

**[`beta-build/`](beta-build/)** — what the lost closed beta of the base game (early 2000) looked like: five web screenshots from Sohu's preview of January 2001, with **MULTI PLAY** in the title menu, two larger ones from the Beijing magazine *Computer Fan* of autumn 2000, one of them with a developer's test messages on the screen, two places in Yam then and now, a picture with the words "Beta Ver." from the Korean *PC파워진* of March 2000, and a sheet of the four unused multiplayer screens on the Korean retail disc; provenance, MD5s and descriptions inside.

**[`tw-press/`](tw-press/)** — three listings from the Taiwanese magazine *軟體世界*, December 1999 → August 2000: the game under its first Taiwanese publisher and its first Chinese title, 封魔誌; and three of E2Soft's press pictures of 2001 at full size, with English captions.

**[`image-manifest.tsv`](image-manifest.tsv)** lists every archived Dispel image that is **confirmed recoverable at HTTP 200** — currently **27 unique images** (7 character portraits `kisa-s01…s07`, game screenshots `game1‑s…game7‑s`, plus big art, icons and menu graphics), each with a ready‑to‑use raw Wayback replay URL. (The CDX has ~120 image capture rows in total, but most are duplicate timestamps, redirects or 404s.)

## How to populate

```bash
python ../tools/wayback_grab.py --images     # fetches the recoverable /dispel/img art + checksums
```

Then move the recovered images here and expand the manifest with a short description column (filename → what it shows). Regenerate the URL list any time from the CDX API (see [`../found-media/wayback-recoverable.md`](../found-media/wayback-recoverable.md)).
