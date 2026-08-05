# Found & recoverable media

What the project already has, and what can be pulled back from the Internet Archive right now. Source IDs resolve in the [source registry](../research/sources.md).

> **Policy:** this repository does **not** commit game binaries. For anything recovered we store **manifests + checksums + source URLs** here, and keep the actual files in separate off-repo storage. Small official **images/screenshots** may be committed under [`../assets/`](../assets) for identification.

## What we have — [OWNER] (inventory, 2026-08-02)

| Item | Details | Where documented |
|---|---|---|
| **Full game ×5 languages** | **Polish, Korean, Taiwanese, Russian, Spanish** | [full-game-releases.md](full-game-releases.md) — each still needs size+MD5 cataloguing |
| **Dispel Colosseum** (multiplayer expansion) | contributed by Anakin [ANAKIN] | [dispel-colosseum.md](dispel-colosseum.md) |
| **Patches — Polish** | **1.42, 1.43, 1.44** | [patch matrix](full-game-releases.md) |
| **Patches — Korean** | **1.31, 1.41, 1.42** (❌ **1.40 missing** — Wayback holds only a 404; see [PATCH140](../research/sources.md#patch140)) | idem |
| **Patches — Russian** | **1.01** | idem |

## Recoverable from the Internet Archive (verified live)

| Item | Type | Source | Details |
|---|---|---|---|
| Retail patches **1.31 / 1.41 / 1.42** | `.exe` | [E2-PATCHES] | [wayback-recoverable.md](wayback-recoverable.md) |
| Official product mini-site (prologue, scenario, characters, features, system) | HTML | [E2-SITE] [AB-SITE] | idem |
| Character art & screenshots (27 recoverable images) | JPG/GIF | [IMG-CDX] | inventory in [`../assets/image-manifest.tsv`](../assets/image-manifest.tsv) |

## To do

- [ ] Pull all recoverable assets locally with [`tools/wayback_grab.py`](../tools/README.md) and record checksums.
- [ ] Catalogue the base-game language versions we already hold (name, language, media, size, MD5) [OWNER].
- [ ] Document *Dispel Colosseum* contents in detail (version, files, checksums) [ANAKIN].

<!-- Citations — registry: ../research/sources.md -->
[E2-PATCHES]: ../research/sources.md#e2-patches
[E2-SITE]: ../research/sources.md#e2-site
[AB-SITE]: ../research/sources.md#ab-site
[IMG-CDX]: ../research/sources.md#img-cdx
[ANAKIN]: ../research/sources.md#anakin
[OWNER]: ../research/sources.md#owner
