# Tools

Small, **zero-dependency** Python 3 scripts (standard library only — no `pip install` needed) to help search for the lost *Dispel* demo and to preserve what is recoverable. They encode the methods that produced this repo's findings so anyone can reproduce and extend them.

Run any script with `-h` for full options.

| Script | What it does |
|---|---|
| [`wayback_cdx.py`](wayback_cdx.py) | Query the Internet Archive **CDX API** to enumerate every capture for a host/path — including files hidden from the calendar UI. This is how the demo's absence and the recoverable patches were found. |
| [`wayback_grab.py`](wayback_grab.py) | **Download** everything recoverable (Dispel patches 1.31/1.41/1.42, the Korean *and* English product sites, and — with `--images` — all archived art) and write a **checksum manifest** (`output/manifest.csv`). |
| [`filename_probe.py`](filename_probe.py) | HEAD-probe **candidate download URLs** (mirror guesses, forum part-links, Wayback replays) to see which actually exist and how big they are. Includes a permutation generator for common lost-media filename variants. |
| [`opendir_ftp_search.py`](opendir_ftp_search.py) | Generate ready-to-open **search / open-directory / FTP-indexer / community** URLs for every Dispel alias, and optionally **live-query the archive.org API**. |
| [`iso_dir_probe.py`](iso_dir_probe.py) | List a **CD/DVD image's directory tree without downloading it** — fetches only the first ~12 MB via HTTP Range, auto-detects sector geometry (2048/2352/2448), parses the ISO9660 path table. This is how the PCGM/GamePia cover-disc corpus was triaged for a `DISPEL` folder. |
| [`ia_coverdisc_triage.py`](ia_coverdisc_triage.py) | **Resumable long-run ISO triage** of the Internet Archive coverdisc corpus (2001-09→2002-06, 256 items): per-item checkpoint to `output/coverdisc_state.json` (atomic writes; Ctrl-C-safe; transient failures retried on rerun). `--report` summarizes without network; `--include-pl` widens past the owner's PL exclusion. |
| [`watchlist.py`](watchlist.py) | **Periodic alert sweep** (run quarterly): checks Wayback for NEW captures of the key lost files (demo, 1.2x/1.40 patches, ad video, ECTS media), watches archive.org item counts (incl. the coverdisc uploader), and pings watched hosts. Prints `NEW` alerts vs the 2026-08-05 baselines. First run 2026-08-05: **0 alerts**. |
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

# 6) Quarterly alert sweep (new captures / new IA items / host liveness):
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
