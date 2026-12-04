# assets/

Recovered **images** live here — official screenshots and character art pulled from the Internet Archive, plus any scans contributors provide (magazine pages, box art, disc labels).

- Small images (`.jpg` / `.gif` / `.png`) **are** committed to git (see the allow‑list in [`../.gitignore`](../.gitignore)) so the repo is self‑contained for identification.
- Large binaries (ISOs, demos, videos) are **not** committed — track those with checksums in [`../found-media/`](../found-media).

## Inventory

**[`anakin-beta-cd/`](anakin-beta-cd/)** — 8 photos of the **Colosseum beta CD v1.0** (labelled "디스펠 멀티 베타시디") + Dispel retail set (© Anakin, 2008; the only known photographic record of the beta disc; provenance + MD5s inside).
**[`anakin-mirrorwar-beta/`](anakin-mirrorwar-beta/)** — 7 photos of the **Mirror War: Silver Woman beta CD** (© Anakin, 2008; co-traveller line; provenance + MD5s inside).

**[`idg-pl-show/`](idg-pl-show/)** — IDG Poland's Dispel promo show of March 2001, recovered from *PC World Komputer* cover CDs: four slides at original bytes (the **Korean big box**, the Korean discs, the "DISPEL PLAYGUIDE" map of DMAN, the date slide) and overview sheets of all 25 slides and of the teaser video; provenance and descriptions inside.

**[`image-manifest.tsv`](image-manifest.tsv)** lists every archived Dispel image that is **confirmed recoverable at HTTP 200** — currently **27 unique images** (7 character portraits `kisa-s01…s07`, game screenshots `game1‑s…game7‑s`, plus big art, icons and menu graphics), each with a ready‑to‑use raw Wayback replay URL. (The CDX has ~120 image capture rows in total, but most are duplicate timestamps, redirects or 404s.)

## How to populate

```bash
python ../tools/wayback_grab.py --images     # fetches the recoverable /dispel/img art + checksums
```

Then move the recovered images here and expand the manifest with a short description column (filename → what it shows). Regenerate the URL list any time from the CDX API (see [`../found-media/wayback-recoverable.md`](../found-media/wayback-recoverable.md)).
