# Found & recoverable media

What the project already has, and what can be pulled back from the Internet Archive right now. Source IDs resolve in the [source registry](../research/sources.md).

> **Policy:** this repository does **not** commit game binaries. For anything recovered we store **manifests + checksums + source URLs** here, and keep the actual files in separate off-repo storage. Small official **images/screenshots** may be committed under [`../assets/`](../assets) for identification.

## What we have — [OWNER] (inventory, 2026-08-02)

| Item | Details | Where documented |
|---|---|---|
| **Full game ×5 languages** | **Polish, Korean, Taiwanese, Russian, Spanish** | [full-game-releases.md](full-game-releases.md) — each still needs size+MD5 cataloguing |
| **Dispel Colosseum** (multiplayer expansion) | contributed by Anakin [ANAKIN] | [dispel-colosseum.md](dispel-colosseum.md) |
| **Patches — Polish** | **1.42, 1.43, 1.44** | [patch matrix](full-game-releases.md) |
| **Patches — Korean** | **1.31, 1.41, 1.42** and the program of **1.40**, from the *Colosseum* disc [BUILDS-2612] (❌ its package `Patch140.exe` is missing; see [PATCH140](../research/sources.md#patch140)) | idem |
| **Patches — Russian** | **1.01** | idem |
| **English game text** (2026-10-07) | 105 shop and inn lines of the lost English data, recovered from leftovers in the Taiwanese and Spanish `STORE.DB` — both were translated over the same English file; **+564 fragments from 32 more data files** (NPCs, items, map objects; 2026-10-08) | [recovered/store-db-english-remnants.tsv](recovered/store-db-english-remnants.tsv) · [recovered/english-data-remnants.tsv](recovered/english-data-remnants.tsv) · concordance with the KR/PL/ES/TW strings: [recovered/english-data-concordance.tsv](recovered/english-data-concordance.tsv) [STOREDB-EN] |
| **English tables, whole** (2026-12-25) | from working files on the Spanish disc: the eight companions with their classes, and the things on two dungeon maps (105 entries), beside the Korean, Spanish and Chinese names. The first complete pieces of the lost English data [ES-WORKFILES-2612] | [recovered/english-tables-es.tsv](recovered/english-tables-es.tsv) |
| **Every installed file of the Korean game, dated** (2026-12-25) | 2,624 files in both colour sets with size, date (Korean time) and MD5; `=` means the same as in the first set. 977 of them were made the day before the beta discs were posted, so the list is also a test for a found beta [DISC-DATES-2612] | [manifests/dispel-kr-install.tsv](manifests/dispel-kr-install.tsv) |
| **IDG Poland's promo show** (2026-11-25) | the teaser video `dispel.avi` (43,984,978 B — original bytes) and a 25-picture slide show from *PC World Komputer*'s May 2001 cover CDs; among the slides the first picture of the Korean big box and an English-lettered map of DMAN [PCWK-DISCS-2611] | [manifest](manifests/idg-dispel-show.tsv) · [pictures](../assets/idg-pl-show/README.md) |

## Recoverable from the Internet Archive (verified live)

| Item | Type | Source | Details |
|---|---|---|---|
| Retail patches **1.31 / 1.41 / 1.42** | `.exe` | [E2-PATCHES] | [wayback-recoverable.md](wayback-recoverable.md) |
| Official product mini-site (prologue, scenario, characters, features, system) | HTML | [E2-SITE] [AB-SITE] | idem |
| Character art & screenshots (47 different pictures, all held; list corrected 2026-12-25) | JPG/GIF | [IMG-CDX] | inventory in [`../assets/image-manifest.tsv`](../assets/image-manifest.tsv) |

## To do

- [ ] Pull all recoverable assets locally with [`tools/wayback_grab.py`](../tools/README.md) and record checksums.
- [x] ~~Catalogue the base-game language versions we already hold~~ → **done 2026-10-08**: whole-image hashes and volume data for every image in [`manifests/images.tsv`](manifests/images.tsv), per-file MD5 manifests for KR, TW, RU, PL, Colosseum and the community ES discs in [`manifests/`](manifests/) [DISCS].
- [x] ~~Document *Dispel Colosseum* contents in detail~~ → **done 2026-08-02**: [`dispel-colosseum.md`](dispel-colosseum.md) with a 901-file MD5 manifest [ANAKIN] [DISCS]. Still open: a **redump-grade raw image** of the disc.

<!-- Citations — registry: ../research/sources.md -->
[E2-PATCHES]: ../research/sources.md#e2-patches
[E2-SITE]: ../research/sources.md#e2-site
[AB-SITE]: ../research/sources.md#ab-site
[IMG-CDX]: ../research/sources.md#img-cdx
[ANAKIN]: ../research/sources.md#anakin
[OWNER]: ../research/sources.md#owner
[DISCS]: ../research/sources.md#discs
[STOREDB-EN]: ../research/sources.md#storedb-en
[PCWK-DISCS-2611]: ../research/sources.md#pcwk-discs-2611
[ES-WORKFILES-2612]: ../research/sources.md#es-workfiles-2612
[DISC-DATES-2612]: ../research/sources.md#disc-dates-2612
[BUILDS-2612]: ../research/sources.md#builds-2612
