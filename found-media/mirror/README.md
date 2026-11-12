# Wayback mirror — secured binaries (with checksums)

Files pulled from the Internet Archive on **2026-08-05** (raw `id_` fetches) so the project no longer depends on Wayback's availability. Full provenance per file in [`manifest.tsv`](manifest.tsv) (`filename · bytes · md5 · sha1 · source_url · retrieved`). Source IDs resolve in the [source registry](../../research/sources.md).

| File | Bytes | What it proves |
|---|---|---|
| `Patch131_e2soft.exe` / `Patch131_helles.exe` | 614,912 each | **Byte-identical pair** (same MD5) from two independent hosts [E2-PATCHES] [HELLES-DL] — also matches Gamemeca's "601 KB" listing ⇒ one 1.31 build existed [GMECA-LIB] |
| `Patch141_e2soft.exe` / `Patch141_abalonet.exe` | 568,241 each | Byte-identical pair (e2soft + Abalon's own domain) [E2-PATCHES] [AB-CDX] |
| `Patch142_e2soft.exe` / `Patch142_abalonet.exe` | 569,856 each | Byte-identical pair [E2-PATCHES] [AB-CDX] |
| `Patch142.txt` | 676 | Official 1.42 release notes [E2-PATCHES] |
| `patch_notes.htm` | 5,320 | The patch-notes page (1.31-era, cut-event note) [E2-PATCHES] |
| `mwlsb1.15p_lnk.exe` | 3,982,051 | Sibling preservation: Mirror War Silver beta patch from LNK's 2001 site [LNK-MW]. *Note: e2soft's own patch listing carried a different WoM 1.15 file — `mwef115p.exe`, 2 MB, unrecovered [E2-DL-LISTS]* |

> Cross-host byte-identity is itself evidence: the fansite and the developer distributed the same builds, so any future find can be validated against these hashes. The SFX archives' **internal ZIP timestamps** additionally date the real builds: 1.31 content 2000-05-09→06-26, **1.41 built 2001-03-29**, **1.42 built 2001-05-17** (forensics 2026-08-05, folded into [`../../docs/timeline.md`](../../docs/timeline.md)). The **1.22/1.23** patches are *not* here — never archived; see the ask list in [`../../research/community.md`](../../research/community.md).
>
> Per repo policy the `.exe` binaries are **git-ignored** (they live in local/off-repo storage); the manifest + text artifacts are what gets committed. Anyone can re-materialize the binaries from the manifest's `source_url` column and verify against the hashes.

<!-- Citations — registry: ../../research/sources.md -->
[E2-PATCHES]: ../../research/sources.md#e2-patches
[HELLES-DL]: ../../research/sources.md#helles-dl
[GMECA-LIB]: ../../research/sources.md#gmeca-lib
[AB-CDX]: ../../research/sources.md#ab-cdx
[LNK-MW]: ../../research/sources.md#lnk-mw
[E2-DL-LISTS]: ../../research/sources.md#e2-dl-lists

## Added 2026-09-14 — Russian publisher patch

- **`patch101_russobit.exe`** — Russobit-M's original *Чернокнижник* patch 1.01 (**10,578,625 B**; md5 `b22cefd7bb32347f7ad9ab1f964eea3b`; sha1 `be619df15ec1395b355864b366819d023f423609`), pulled from the 2002-01-10 Wayback capture of `russobit-m.ru/rus/downloads/patch/patch101.exe` — the 2002-10-31 capture is byte-identical. The 4.74 MB "1.01" circulating on old-games.ru is a different file. Provenance and the publisher's changelog: [RU-PATCH101](../../research/sources.md#ru-patch101).

## Added 2026-10-07 — English minisite Photoshop sources

- **`en-site_dispel.psd`, `en-site_gamesite.psd`, `en-site_mirror.psd`, `en-site_wwar.psd`, `en-site_title.psd`** — the layered Photoshop files E2Soft left in the English site's web root (`/e2/english/…`), archived at 200 by Wayback in Nov 2001 – Feb 2002. Real PSDs (`8BPS`, 800×600 RGB+alpha; `title.psd` 340×50). `dispel.psd` is the **Dispel page mockup**: the hooded-mage key art, the logo and a five-item menu — *Basic infromation* [sic] / *Feature* / *Character* / *Screen shot* / *Story* — with **no download or demo entry**; its layer names (`MIRROR WAR`, `Mirror War copy`) show it was cloned from the Mirror War page. Hashes in [`manifest.tsv`](manifest.tsv); provenance [E2-ENG](../../research/sources.md#e2-eng).
