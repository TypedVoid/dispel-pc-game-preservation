# Tools

Small, **zero-dependency** Python 3 scripts (standard library only — no `pip install` needed; two exceptions, `map_shot_find.py` and `map_leftovers.py`, work with pictures and need `numpy` and `opencv-python`) to help search for the lost *Dispel* demo and to preserve what is recoverable. They encode the methods that produced this repo's findings so anyone can reproduce and extend them.

Run any script with `-h` for full options.

| Script | What it does |
|---|---|
| [`wayback_cdx.py`](wayback_cdx.py) | Query the Internet Archive **CDX API** to enumerate every capture for a host/path — including files hidden from the calendar UI. This is how the demo's absence and the recoverable patches were found. |
| [`wayback_grab.py`](wayback_grab.py) | **Download** everything recoverable (Dispel patches 1.31/1.41/1.42, the Korean *and* English product sites, and — with `--images` — all archived art, asked under both names of E2Soft's server, `e2soft.com` and `ns.e2soft.com`) and write a **checksum manifest** (`output/manifest.csv`). |
| [`filename_probe.py`](filename_probe.py) | HEAD-probe **candidate download URLs** (mirror guesses, forum part-links, Wayback replays) to see which actually exist and how big they are. Includes a permutation generator for common lost-media filename variants. |
| [`opendir_ftp_search.py`](opendir_ftp_search.py) | Generate ready-to-open **search / open-directory / FTP-indexer / community** URLs for every Dispel alias, and optionally **live-query the archive.org API**. |
| [`iso_dir_probe.py`](iso_dir_probe.py) | List a **CD/DVD image's directory tree without downloading it** — fetches only the first ~12 MB via HTTP Range, auto-detects sector geometry (2048/2352/2448), parses the ISO9660 path table. This is how the PCGM/GamePia cover-disc corpus was triaged for a `DISPEL` folder. |
| [`ia_coverdisc_triage.py`](ia_coverdisc_triage.py) | **Resumable long-run ISO triage** of the Internet Archive coverdisc corpus (2001-09→2002-06, 256 items): per-item checkpoint to `output/coverdisc_state.json` (atomic writes; Ctrl-C-safe; transient failures retried on rerun). `--report` summarizes without network; `--include-pl` widens past the owner's PL exclusion. |
| [`ia_listing_triage.py`](ia_listing_triage.py) | **File-level IA disc triage** (supersedes the folder-only triage): builds a corpus (`coverdiscs` 2001-09→2004-06, undated items with a year, Korean software, demo/magazine discs), asks IA's server-side archive listing for **every path + size + date** inside each ISO/ZIP/RAR/7Z, greps names and flags ≈349 MB / 2001-09 files; resumable, two workers (`run` / `runrev`) that stop where they meet; then `rest k n` (every image of multi-disc items), `zero` (files whose IA listing came back empty — IA answers 200 with an empty table when its extractor fails) and `unread k n` (main images skipped behind a listable companion file) close the gaps; state in `output/ia_listing/`. Ran 2026-10-23 over 5,976 items [IA-FULLLIST]. |
| [`iso_tree_walk.py`](iso_tree_walk.py) | **Whole ISO9660/Joliet tree over HTTP Range** for raw images IA cannot list (.bin/.mdf/.img/.nrg; 2048/2352/2448-byte sectors, Mode 1/2), for PowerISO images ("DAA", often named .iso), for UltraISO's packed `.isz` (chunks in zlib, bzip2 or as they are; since 2026-12-26) and, with `gz`, for `.iso.gz`/`.iso.xz` by streaming only the start; `run` walks every item `ia_listing_triage.py` left as failed and says how many images it leaves out; titles stored in an old 8-bit code page (디스펠 as `µð½ºÆç`) are matched, too; DVDs are read through a **path-table prefetch** (all directory sectors in a few merged Range requests, ≤48 MB), and a 500 from `archive.org/download` falls back to the item's storage host. Where the long-name tree is missing or leads beyond the end of a cut-off upload, the DOS-name tree is taken (a disc that begins with music is read from its data track, since 2026-12-27), and directories that cannot be reached are named. |
| [`udf_tree_walk.py`](udf_tree_walk.py) | **Whole file tree of a disc that carries UDF**, over HTTP Range: DVDs above all, some of which have no ISO 9660 part or one that holds only a note. UDF 1.02–2.60, plain, sparable and metadata partitions, 2048/2352/2448-byte sectors; `--sum` prints only the count, the size and the largest files. Use it when the archive's own list is empty, or much smaller than the image. |
| [`ia_packed_disc_read.py`](ia_packed_disc_read.py) | **File names on disc images packed inside a ZIP, RAR or 7z file on IA** — `ia_listing_triage.py` sees such an image by name only. Reads only the first megabytes of the image and prints matches (or `--all` paths); from a 7z file it unpacks them itself, in memory, with the next script. DVDs that carry only UDF are read too (since 2026-12-27), and where the list with long names is out of reach, the one with DOS names is taken. |
| [`ia_7z_members.py`](ia_7z_members.py) | **What a 7z file on IA really holds**: reads the archive's own header over HTTP ranges, a few kilobytes. The site's listing of a 7z file breaks off at the first large member, and so hid whole series of cover discs from our sweeps until 2026-12-24. Also the module that lets `ia_packed_disc_read.py` and `ia_listing_triage.py` look past that listing. |
| [`ia_extract_folder.py`](ia_extract_folder.py) | **Pull one folder out of a disc image on IA without downloading the image**: walks the ISO9660/Joliet tree with extents, streams only the wanted files' sectors (plain or raw 2352-byte images) and writes a manifest with CRC-32 / MD5 / SHA-1 / SHA-256; `-` as output folder hashes without storing. Used to secure IDG's Dispel promo video and slide show from *PC World Komputer* 5A/2001. |
| [`udf_name_scan.py`](udf_name_scan.py) | **File names and sizes of UDF-only images** (no ISO9660 volume, which `iso_tree_walk.py` cannot read): scans the first 32 MB for UDF file identifiers and file entries. For the whole tree use `udf_tree_walk.py`. |
| [`disc_hidden_data.py`](disc_hidden_data.py) | **What a local disc image holds below its file system**: marks every sector used by ISO9660 / Joliet and reports unreferenced non-zero sectors, non-zero file slack, what lies beyond the volume (audio, extra data) and identification strings in the raw image. Plain and raw (2352-byte) images; read-only. |
| [`is5_cab_read.py`](is5_cab_read.py) | **What an InstallShield 5 disc installs, and which of those files the game never names**: reads `DATA1.CAB` straight from a local disc image (ISO, BIN, MDF, IMG, uncompressed MDX), read-only. `--list` finds files by pattern, `--orphans` lists those that neither `Dispel.exe` nor any data table mentions, `--manifest` writes path, size, date and MD5 of every file into a table, `--extract … --png` saves them and turns `.spr` sprites into PNG. Found the unused multiplayer screens of the Korean disc. |
| [`map_shot_find.py`](map_shot_find.py) | **Where on the finished game's maps was a screenshot taken, and what was different there?** Draws the maps from an installed copy's own files, looks for a picture on them in small pieces and puts both side by side (`find`); `draw` shows any place by its cell. Found that two early pictures show a Yam with other plants than the finished one [MAPS-2612](../research/sources.md#maps-2612). Needs `numpy` and `opencv-python`; about half a minute for each great map, and some hundred megabytes of memory. |
| [`map_leftovers.py`](map_leftovers.py) | **Which scenery lies in a finished game's map files and is shown nowhere?** `count` lists used and unused pieces of every map, `objects` draws the things that were never placed, `ground` puts the unused ground pictures together again by the edges of their tiles (`--check` looks for each on the finished map), `walls` does the same for houses, walls and trees, `piece` saves one of them (`--wall` for an upright one). With `--game` a piece counts as unused only if no map of the whole game shows it. Found the pyramid and the stump of a test build in the files of the finished game [LEFTOVERS-2612](../research/sources.md#leftovers-2612). It also showed that the dungeon of a film of 1999 lies unused in the finished files [PICS-1999-2612](../research/sources.md#pics-1999-2612). Needs `numpy` and `opencv-python`; ten seconds for a great map, forty with the check, up to three minutes for the walls. |
| [`watchlist.py`](watchlist.py) | **Periodic alert sweep** (run quarterly): checks Wayback for NEW captures of the key lost files (demo, 1.2x/1.40 patches, ad video, ECTS media), watches archive.org item counts (incl. the coverdisc uploader), and pings watched hosts. Prints `NEW` alerts vs the 2026-08-05 baselines. First run 2026-08-05: **0 alerts**. **Extended 2026-10-07**: the English minisite's `.psd` files, the `/html2/` download staging of Sept 2001, Korean-title and magazine-disc IA queries, and a second uploader row; uploader queries embed addresses, so they are read from git-ignored `private/watch-queries.txt` (keys `uploader=`, `uploader2=`) or env vars. Run 2026-10-07: **0 alerts**. 2026-10-08: + two rows for the Spanish licensee's site (Zeta product sheets, files named after E2Soft games). |
| [`integrity_check.py`](integrity_check.py) | **Repo consistency checker** (run after every writing session): source-tag ↔ footer-def ↔ `sources.md` anchor discipline, relative-link resolution, P-code cross-check against `private/contacts.md`, privacy-token leak sweep over public files, timeline duplicate-date scan. Target: `PROBLEMS: 0` (warnings = unused spare defs, harmless). |

## Quick start

```bash
# 1) Confirm the demo's absence & find recoverable files yourself:
python wayback_cdx.py e2soft.com --match domain --filter "urlkey:.*dispel.*"
python wayback_cdx.py e2soft.com/kr/download/demo --match prefix --ext exe   # note the 404s

# 2) Pull down everything recoverable (+ checksums):
python wayback_grab.py --images

# 3) Fan out searches across the web / communities:
python opendir_ftp_search.py --archive

# 4) Test a batch of candidate links or mirror guesses:
python filename_probe.py --base http://some-mirror.example/games/ --permute
python filename_probe.py --urls my_candidates.txt

# 5) Triage a magazine cover-disc for a Dispel folder without downloading it whole:
python iso_dir_probe.py --ia GAMEPIA_cd_dump "No.72/CD3/게임피아10월호.bin" --grep DISPEL

# 6) Read every file name on IA disc images (resumable; then walk the raw images it could not list):
python ia_listing_triage.py build && python ia_listing_triage.py run
python iso_tree_walk.py run && python ia_listing_triage.py zero && python ia_listing_triage.py unread 0 1
python ia_listing_triage.py report
python ia_packed_disc_read.py some-item-id          # discs packed in ZIP / RAR / 7z: not opened by the listing sweep

# 6b) Files a disc installs but the game never uses (local image of an InstallShield 5 disc):
python is5_cab_read.py Dispel_1.mdf --orphans
python is5_cab_read.py Dispel_1.mdf --extract "^Menu/MBack" --out out --png
python is5_cab_read.py Dispel_1.mdf --manifest korean_disc.tsv      # every file with its date and MD5

# 6c) Lay an early screenshot on the finished maps (needs numpy and opencv-python):
python map_shot_find.py find "C:/Games/Dispel" ../assets/beta-build/sohu_003.jpg --maps "map[123]" --out out
python map_shot_find.py draw "C:/Games/Dispel" map3 371 94 --size 640x480 --out yam.png

# 6d) Scenery that is in the files but nowhere in the game (needs numpy and opencv-python):
python map_leftovers.py count "C:/Games/Dispel" --maps "map[123]"
python map_leftovers.py ground "C:/Games/Dispel" map2 --check --out shereg
python map_leftovers.py piece "C:/Games/Dispel" map2 15488 --out pyramid.png
python map_leftovers.py walls "C:/Games/Dispel" map1 --game --check --out aesh
python map_leftovers.py piece "C:/Games/Dispel" map1 2963 --wall --out gate.png

# 7) Quarterly alert sweep (new captures / new IA items / host liveness):
python watchlist.py
```

## Notes & etiquette

- **Wayback CDX** is the workhorse. Docs: <https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server>. Add `id_` after a timestamp (`/web/<ts>id_/<url>`) to fetch the **raw** original bytes.
- Be polite: `wayback_grab.py` sleeps between downloads (`--sleep`). Don't hammer archive.org.
- **`WebFetch`-style tools often can't reach `web.archive.org`** — these scripts use plain `urllib`/`curl`-equivalent requests, which do.
- The scripts **never fabricate** results. If something isn't found, that's a real (and useful) negative — record it in [`../research/search-log.md`](../research/search-log.md).
- Recovered **binaries are not committed to git** (see [`.gitignore`](../.gitignore)); commit the **manifest**, keep the bytes in off-repo storage.

## Ideas for more tools (PRs welcome)

- `ocr_pages.py` — OCR the image-based scenario/system pages into text.
- `magazine_cd_index.py` — cross-reference Korean/PL/RU/ES magazine cover-disc databases for Dispel.
- `beta_diff.py` — compare a recovered build's file manifest against the retail patches.
[IA-FULLLIST]: ../research/sources.md#ia-fulllist
