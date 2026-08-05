# Recoverable from the Internet Archive (verified)

These *Dispel* materials are **live on the Wayback Machine** and can be pulled down today. Add `id_` after the timestamp to fetch the **raw original** file instead of the toolbar-wrapped version (e.g. `…/20010307165003id_/…`). Source IDs resolve in the [source registry](../research/sources.md).

> Tip: `tools/wayback_grab.py` downloads this whole list and records checksums. `tools/wayback_cdx.py` regenerates it from scratch.

## Retail patches (playable, recoverable `.exe`) — [E2-PATCHES]

| Version | Size (bytes, verified 2026-08-05) | Browse URL |
|---|---|---|
| **1.31** | **614,912** · md5 `7c52f773c272e84725e5bd6f470cdadc` | <https://web.archive.org/web/20010307165003/http://www.e2soft.com/dispel/dispatch/Patch131.exe> |
| **1.41** | **568,241** · md5 `9fe6607b2c004b8dc6146ced1469688f` | <https://web.archive.org/web/20010426145017/http://www.e2soft.com/patch/dispel/Patch141.exe> |
| **1.42** | **569,856** · md5 `4405c5a938e73bfdaa54afe2def97ef7` | <https://web.archive.org/web/20011218113822/http://www.e2soft.com/patch/dispel/Patch142.exe> |
| Patch notes (HTML) | 5,320 | <https://web.archive.org/web/20010119103400/http://www.e2soft.com/dispel/dispatch/patch.htm> |

> ✅ **Secured 2026-08-05:** all of the above (plus both alternate-host copies — byte-identical pairs) are now downloaded with checksums into [`mirror/`](mirror/) ([manifest](mirror/manifest.tsv)). Earlier size figures quoted here were CDX *transfer* lengths — corrected to real bytes.

> These patch a **Korean retail install** we don't yet have, but they are primary artifacts (build dates, version history). Patches also survive on **Abalon's own domain** [AB-CDX]: `…/20010419153851/http://www.abalonet.com/Patch141.exe` and `…/20010703114117/http://www.abalonet.com/Patch142.exe`. A **third independent Patch131.exe copy** survives on the HelleS fan-guild site (`…/20010524045144/http://helles.izky.net/dispel/download/Patch131.exe` [HELLES-DL]) — three-source checksum comparison possible. A later **v1.43** existed too (`DispelPatch143.exe` [CHOM]; Russian v1.43 reissue [OG-RU]). Patch **1.31's notes** record a **cut event** — *"Yam's Spooky Corn event had to be deleted"* [E2-PATCHES].

> **Also archived:** Abalon's own site `abalonet.com/dispel/` (Korean redesign — `di_story1-3`, `di_features`, `di_faq`, `di_screenshot`, `di_character`, plus multiplayer pages `dispel_multi/`, `animation_multi`, `screenshot_multi`) [AB-SITE]. `wayback_grab.py` pulls these too.

## Official product mini-site (`/dispel/html/`) — [E2-SITE]

| Page | Browse URL |
|---|---|
| Index | <https://web.archive.org/web/20001018131030/http://www.e2soft.com/dispel/html/index.htm> |
| Feature | <https://web.archive.org/web/20000621103757/http://www.e2soft.com/dispel/html/feature.htm> |
| Prologue (creation myth) | <https://web.archive.org/web/20001027202540/http://www.e2soft.com/dispel/html/prologue.htm> |
| Scenario 1 / 2 / 3 | `.../20001218035600/.../scenario.htm` · `.../20010309214134/.../scenario2.htm` · `.../20010311191838/.../scenario3.htm` |
| Characters (index + character1–6) | <https://web.archive.org/web/20001218001800/http://www.e2soft.com/dispel/html/characters.htm> |
| Screenshots page | <https://web.archive.org/web/20001218045600/http://www.e2soft.com/dispel/html/screenshot.htm> |
| System requirements | <https://web.archive.org/web/20001218060600/http://www.e2soft.com/dispel/html/system.htm> |
| "Steel"/mecha set (steel1–7) | under `/dispel/html/steel/` |

> Note: much on-page text is rendered as **images** (era-typical). The prologue is real text and has been paraphrased in [`docs/game.md`](../docs/game.md); scenario/system text likely needs OCR.

## Art & screenshots (27 recoverable images) — [IMG-CDX]

The CDX contains ~120 image capture rows for `/dispel/img/`, but many are duplicate timestamps, 404s or redirects — **27 unique images are confirmed recoverable at HTTP 200**, including **7 character portraits** (`kisa-s01…s07`) and game screenshots (`steel/game1-s…game7-s`), plus `characterbig/`, icons and menu art. Full inventory with ready-to-use replay URLs: **[`../assets/image-manifest.tsv`](../assets/image-manifest.tsv)** (regenerate any time with the CDX API):

```bash
curl -s 'http://web.archive.org/cdx/search/cdx?url=e2soft.com/dispel/img&matchType=prefix&collapse=urlkey&output=text&fl=original,timestamp,statuscode' \
  | grep -iE '\.(jpg|jpeg|gif|png)'
```

Then download each as `https://web.archive.org/web/<timestamp>id_/<original>`.

## Fan documentation recoverable (found 2026-08-04)

- **HelleS guild fansite, 48 Dispel pages at 200** (2001) — era fan-maintained item/monster/story databases, screenshots, news [HELLES]. Index of paths via CDX `url=helles.izky.net/dispel&matchType=prefix`.
- **Stage walkthrough + tips** (guild-authored, daily July-2000 installments; Dec-2000 captures of the Lycos board `fm392519`) — ✅ **recovered into this repo 2026-08-05**: [`recovered/helles-stage-guide.md`](recovered/helles-stage-guide.md) (parts 2–12 + tips + finale; **part 1 was never captured — lost**) [HELLES-ROSTER].
- **"13 questions to Abalon" developer Q&A** (2000-08-08) — multiplayer design, cut content, Dispel-2 stance, DIFECA 2000 [HELLES-13QA].
- **Abalon's own Q&A board**: 817 readable post pages incl. webmaster answers (CD-key policy, Colosseum mail-out procedure, patch plans) [AB-BOARD].

## Bonus: other E2Soft game patches archived (context) — [E2-CDX]

Not Dispel, but preserved in the same domain and useful for dating/company history: War of Mirror (`/patch/mirror/mwef*.exe`, `MWM101p.exe`), Samguk/삼국 (`/patch/samkook/patch10x.exe`), Taejo Wanggun (`patch00028_wanggun1001.exe`, 12.6 MB), plus `chung2`, `trigger`, `nok2`, `kct` codenames. See [`docs/e2soft-catalog.md`](../docs/e2soft-catalog.md).

## Checksums

Record `filename, bytes, md5, sha1, source_url, retrieved_date` in a `manifest.csv` here after downloading (`wayback_grab.py` creates it; not yet generated). Our own discs are already manifested in [`manifests/`](manifests/).

<!-- Citations — registry: ../research/sources.md -->
[HELLES]: ../research/sources.md#helles
[HELLES-DL]: ../research/sources.md#helles-dl
[HELLES-13QA]: ../research/sources.md#helles-13qa
[HELLES-ROSTER]: ../research/sources.md#helles-roster
[AB-BOARD]: ../research/sources.md#ab-board
[E2-PATCHES]: ../research/sources.md#e2-patches
[E2-SITE]: ../research/sources.md#e2-site
[E2-CDX]: ../research/sources.md#e2-cdx
[AB-SITE]: ../research/sources.md#ab-site
[AB-CDX]: ../research/sources.md#ab-cdx
[IMG-CDX]: ../research/sources.md#img-cdx
[CHOM]: ../research/sources.md#chom
[OG-RU]: ../research/sources.md#og-ru
