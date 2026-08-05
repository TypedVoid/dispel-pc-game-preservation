# E2Soft / Abalon game catalog (context & disambiguation)

E2Soft (`www.e2soft.com`) hosted product sites, demos and patches for a family of late-1990s/early-2000s Korean PC games [E2-CDX]. Knowing the siblings helps because **Dispel's demo sat in the same download batch and its files use the same naming scheme** — and because several sibling names appear as internal "patch codenames" in the archives. Source IDs resolve in the [source registry](../research/sources.md).

## Confirmed sibling titles

| Title (EN) | Korean | Evidence in archive | Notes |
|---|---|---|---|
| **Droiyan** | 드로이얀 | prologue page links "드로이얀 홈페이지" [E2-SITE]; patches [E2-CDX] | action game; **German retail = fully dumped & verified in Redump** (12-track CD, checked 2026-08-05 [LOG]) + a German PC Games 10/98 coverdisc demo on IA [IA-SIBLINGS] |
| **Droiyan 2** | 드로이얀2 | `demo00012` English demo, 394 MB, 2001-09-25 [E2-LIST-0310] | uploaded same day as Dispel demo |
| **War of Mirror** | 거울전쟁 | `demo00015` English demo, 110 MB, 2001-09-25 [E2-LIST-0310]; `/patch/mirror/`, `mwef*`, `MWM101p` [E2-CDX]; TW/CN/RU export contracts [E2-HIS] | also seen as "Mirror War" |
| **Excalibug** | 엑스칼리버그 | `demo00017_excalibug.exe`, Korean demo 112 MB, 2001-12-27 [E2-LIST-0310] [E2-DEMO404] | puzzle/action |
| **Taejo Wanggun** | 태조왕건 | `patch00028_wanggun1001.exe` (12.6 MB) [E2-CDX]; map-editor demo `demo00016`, **153 MB** [E2-LIST-0310] | strategy |
| **Taejo Wanggun: Morning of the Empire** | 태조왕건: 제국의 아침 | KR demo `demo00020` (`Wang_Demo…`, **298 MB**, 2002-04, 5,798 dl) + hotfix + scenario-contest file [E2-LIST-0206] | strategy (2002 follow-up) |
| **Samguk Tongil** (Three Kingdoms Unification) | 삼국통일 | prologue page links "삼국통일 홈페이지" [E2-SITE]; `/patch/samkook/` [E2-CDX]; "2000 best-selling domestic game" per E2Soft's own 연혁 page [E2-HIS] | strategy |
| **Vastian Online** | 바스티안 온라인 | open-beta client (2003) preserved on archive.org [IA-VAST]; **development chronicled monthly by 넷파워 ("개발에서 오픈까지", 2002-05→) — dev chief 신동우, ex-Dispel program lead; closed beta planned 2002-07-15** [NP-VASTIAN] | E2Soft's post-Dispel MMORPG (based on the novel 《그림자의 왕—바스티안》); **open beta 2002-12-02 → commercial service by 2004 under Zeus Media** — survived the merger |
| **World War 2** *(added 2026-08-05)* | 월드워 | product minisite `/kr/games/wwar/` archived (nation-by-nation weapon DB, images @200) [E2-CDX]; **E2Soft's featured title at ECTS 2000** (booth incident drew BBC) [GMECA-ECTS] | WWII title; it was the booth's featured game, so the Ubi Soft/Eidos export talks reported from that booth plausibly centred on it *(inference — the report does not name the title in those talks)* |
| **풍운 Online** *(added 2026-08-05)* | 풍운 온라인 | announced as **Abalon's own next project** — press 2000-03/04 ("제작사: 아발론", online RPG, H2-2000 target), still "기획 단계" in May 2000; the Aug-2000 dev Q&A frames it as the team's post-Dispel focus [KGMA] [HELLES-13QA] | **no release coverage ever found ⇒ likely cancelled** around the merger — itself an unreleased-project research target |
| **Pink Panther** *(added 2026-08-05b)* | 핑크팬더 | official KR mini-site `pinkpanther.e2soft.com` archived 2003 (3 game modes/11 stages; 3D per the comic, dev **Etranges Libellules**, pub **Wanadoo Edition** — the site's demo link points to `wanadoo-edition.com`) [WB-KEYWORD] | **E2Soft as KR distributor of a Western title** — the only such case found; by **Feb-2005 the subdomain served Gamemeca's 자료실** (post-merger vhost hand-off into Zeus infra) |

## Internal patch codenames (archived under `/patch/`) — [E2-CDX]

`chung2` (chung105.exe, mplay.exe, setup.exe), `nok2` (patch.exe), `kct` (FlyingSB.exe) — not yet mapped to public titles ([`research/leads.md`](../research/leads.md)).

**`trigger` → very likely Trigger Soft** — CD-Action's 5/99 **cover-disc demo column** reviews **Lamentation Sword (LAMESWORD)** ("made available … by E2Soft and Trigger Soft", with install/requirements details) [CDA-ARCH]; `trigger_patch.exe` fits that partnership. The demo-column context is direct evidence an E2Soft-distributed demo shipped on a Polish coverdisc in 1999 — precedent for the demo-to-coverdisc pipeline.

## Same-day demo batch (2001-09-25) — the key context for the lost Dispel demo — [E2-LIST-0202]

All uploaded together on 2001-09-25 — the **Acclaim-era export wave** [E2-HIS]. Fully identified via the parsed 2003-10 listing [E2-LIST-0310] (downloads as of 2003-10):

| ID | Title | Filename (displayed) | Size | Downloads |
|---|---|---|---|---|
| `demo00012` | Droiyan 2 (English) | `Droiyan2EngD...` | 394 MB | 2,353 |
| **`demo00013`** | **Dispel (English)** | `Dispel_Eng_D...` | **349 MB** | **1,093** |
| `demo00014` | **War of Mirror (Korean 체험판)** | `MirrorWarDem...` | 203 MB | **9,413** |
| `demo00015` | War of Mirror (English) | `SETUP_Eng.ex...` | 110 MB | 3,047 |
| `demo00002` | **Samguk Tongil 체험판** | `sam_demo.exe` | 28 MB | 7,247 |

Also: `demo00016` = Wanggun map editor (`wang_map edi...`, **153 MB**, 3,341 dl); `demo00017` = Excalibug KR demo (112 MB, 7,554 dl).

> **Read on the numbers:** Korean demos were downloaded 3–9× more than English ones — the Korean WoM demo (9,413 downloads!) has by far the best survival odds of the whole batch. **Finding any of these five files locates the collector circle that also downloaded Dispel_Eng_Demo.** The E2Soft `movie` category (`down02`, ids movie00006–movie00022) had its **listing page never crawled** — titles unknown [LOG].

## ⚠️ Not this "Abalon" — [LOG]

The Korean **Abalon Entertainment (아발론)** is unrelated to the western **"AbalonSoft"** (*Alien Cabal*, *Dark Side of Power*). Keep them separate in all notes.

<!-- Citations — registry: ../research/sources.md -->
[GMECA-ECTS]: ../research/sources.md#gmeca-ects
[KGMA]: ../research/sources.md#kgma
[HELLES-13QA]: ../research/sources.md#helles-13qa
[E2-LIST-0202]: ../research/sources.md#e2-list-0202
[E2-LIST-0310]: ../research/sources.md#e2-list-0310
[E2-LIST-0206]: ../research/sources.md#e2-list-0206
[LOG]: ../research/sources.md#log
[E2-DEMO404]: ../research/sources.md#e2-demo404
[E2-CDX]: ../research/sources.md#e2-cdx
[E2-SITE]: ../research/sources.md#e2-site
[E2-HIS]: ../research/sources.md#e2-his
[IA-VAST]: ../research/sources.md#ia-vast
[NP-VASTIAN]: ../research/sources.md#np-vastian
[CDA-ARCH]: ../research/sources.md#cda-arch
[LOG]: ../research/sources.md#log
[IA-SIBLINGS]: ../research/sources.md#ia-siblings
[WB-KEYWORD]: ../research/sources.md#wb-keyword
