# Auction & marketplace watch‑list (physical items)

Where a **Dispel big box, press kit, or preview/demo disc** could surface. Most of these sites are **login/JS‑gated and block bots**, so they must be checked/monitored in a normal logged‑in browser — this page gives ready‑to‑click search URLs and the exact terms.

> **Search terms (paste any):** `디스펠` · `디스펠 콜로세움` · `아발론` · `E2소프트` / `이투소프트` · `神鬼戰將` · `Чернокнижник` · `Dispel Abalon` · `Dispel E2Soft` · `ディスペル`
> **Where each item type shows up:** Korean **big box** → 중고나라 / 번개장터 / KOBAY / 옥션. **Taiwan boxed (神鬼戰將)** → Ruten / Shopee TW. **Press kit / promo (ECTS 2000, E3 1999, Acclaim)** → eBay / Yahoo Auctions Japan / Delcampe.

## 🇰🇷 Korean big box & Colosseum-beta watch (checked 2026-07-31, via real-browser Chrome)

| Target | Result |
|---|---|
| **KOBAY live auctions** — 디스펠 | ⚠ **not established** — re-checked 2026-08-29: the search box returns the site's index page to every scripted and browser-driven query, so no result set was ever actually seen. Human task with a logged-in session. *(Earlier note said 0 results (both 데일리경매 and 삶의흔적 categories; live listings only — sold-history needs an account)* **Update 2026-08 (sweep): the POST search does answer — control query `게임` = 203 items; 디스펠 / 이투소프트 / 아발론 = none across live, shop and ended lists** [SWEEP-2608] |
| **중고나라** | *(2026-10-07: the `web.joongna.com` site now renders in a real browser — see the re-check table below)* `web.joonggonara.co.kr` is dead; the service lives in the Naver cafe — **needs a Naver account** (Naver is blocked for the browser extension by policy; search `cafe.naver.com/joonggonara` for 디스펠 manually). **2026-08: `web.joongna.com` blocks every route (CloudFront 403 / JS shell / API 404) — still unchecked** [SWEEP-2608] |
| **Google sweeps** — "디스펠" 아발론 패키지 / "디스펠 콜로세움" | **no sale/auction traces** of the Korean big box or any Colosseum(-beta) CD — only wikis, period articles, blogs |
| **Bunjang API** (earlier) | 0 game items |
| **Colosseum beta CD** | **no second copy ever documented or sold anywhere** — the only known specimen is Anakin's [ANAKIN-BLOG]; the r/DispelRPG community actively hunts it [RDR-COLO] |

**Big-box ID checklist** (from [NAMU]): KR package bonus = **2 character art sheets + world map**; 2 game CDs (+ later mail-out Colosseum CD). **What the box looks like (2026-11-25):** a product shot survives in IDG's slide show — black box with the hooded figure, a "2CD" badge top left, the E2 mark bottom left, a yellow **"DELUXE PACK"** sticker with Korean text, black-and-yellow hazard stripes down the right side; the discs are printed with the logo, "CD 1" / "CD 2" and the rim text *"Electronic Entertainment Soft • E2 • PC GAME • CD-ROM"*; the bonus **world map is the "DISPEL PLAYGUIDE" map of DMAN**, lettered in English — the owner confirms it, and one slide reproduces it [OWNER] ([pictures](../assets/idg-pl-show/README.md)) [PCWK-DISCS-2611]. Best venues to keep watching: KOBAY saved search, Ruliweb 장터, oldpcgames.tistory (collector shop), Bunjang alerts — and **ask Anakin** — his 2008 post photographs an open case holding his Dispel discs alongside the Colosseum beta [ANAKIN-BLOG]; whether he also has the **big-box packaging** (art sheets + world map) is an open question to put to him, not something the post establishes.

[ANAKIN-BLOG]: sources.md#anakin-blog
[RDR-COLO]: sources.md#rdr-colo
[NAMU]: sources.md#namu

## Re-check 2026-10-07 — Korean markets first [MARKETS-2610]

| Venue | How it was searched | Result |
|---|---|---|
| **KOBAY** | session POST search (control `게임` = 350 live lots) + **visual review of 88 PC-game / magazine lots (256 photos)** | ❌ no Dispel / Colosseum / E2Soft; magazine-only PC파워진 2000–2001 lots (no 부록 CD mentioned), ending ≈ 2026-10-11 |
| **중고나라** | web search — **now reachable in a real browser** | ❌ `디스펠` = a necklace; siblings only (Mirror War ×3 incl. *Evil Force* 200,000원; Droiyan ×2); a seller of disc-less classic magazines incl. **PC플레이어 2000–2001** |
| 번개장터 · 당근 · 옥션 · 알라딘 중고 · 헬로마켓 | site search | ❌ homonyms only (a 2025 novel *디스펠*, watches, cosmetics) |
| G마켓 · 11번가 · 네이버쇼핑 | — | ⚠ did not render / policy-blocked |
| Ruten (TW) | API | unchanged: the genuine NT$1,899 bare 2-disc set is live; one more dropship "big box" fake (2026-09-30) |
| eBay | site search | ES *Titanium* only ($9.57–28); `디스펠` = 0 |
| Meshok (RU) | browser | the Moscow auction closed; two lots remain |

## Re-check 2026-10-23 — bulk lots by photo [MARKETS-2623]

Goal: a Dispel or Colosseum disc hiding in an unlabelled "box of old CDs". Such lots are titled only *고전 PC게임 CD 일괄* / *추억의 게임CD 모음*, so the photos are the search.

| Venue | How it was searched | Result |
|---|---|---|
| **번개장터** | newest-first search in Chrome (`m.bunjang.co.kr/search/products?q=…&redirect_global=false`) → 178 listings via the product-detail API; photos of 7 bulk lots (≈70 discs) | ❌ no Dispel / Colosseum; E2Soft only as a sealed 태조왕건 |
| **당근** | 23 queries (1,556 listings); **39 unlabelled PC-CD lots, 162 photos** + full-size crops of 7 shelf/heap shots | ❌ none; siblings: an unopened 거울전쟁 은의 여인 inside a Warcraft III lot, a Droiyan CD |
| **중고나라** | search pages by script (17 queries, 253 listings); 8 lots, 53 photos (one spread of ≈200 jewel cases, 1997–2002) | ❌ none; siblings: 거울전쟁 ×3 (incl. the 게임피아 cover CD of 어드밴스드 은의 여인), 드로이얀 ×2, 태조왕건 ×2 |
| **KOBAY** | session POST with the full search form (control `게임` = 381); 12 unlabelled PC-CD lots, 17 photos (≈150 discs) | ❌ none; every E2Soft name = 0 |
| 알라딘 · 옥션 | script | the 2025 novel only · 403 to scripts |

**For the next sweep:** a 당근 listing page carries its own `"images":[…]` array (the other images on the page belong to recommendations); 중고나라 keeps older photos under `cafe-article-data/live/` (≈768×1024 at most); KOBAY needs every field of its search form.

## Re-check 2026-12-01 — and a staff member's box of discs? [MARKETS-2612]

| Venue | What was read | Result |
|---|---|---|
| **KOBAY** | 32 queries, 1,196 lots (790 new); photos of 9 lots | ❌ no Dispel / Colosseum / E2Soft; a seller clearing Korean magazine cover CDs of 1998–2002 — watch for PC파워진 / 넷파워 discs |
| **당근** | 53 queries incl. 비매품, 골드 마스터, 개발 자료, 베타, 홍보용, 정품 등록 / 우편 발송 CD; 852 listings; photos of 6 lots | ❌ none; a PC파워진 Droiyan cover disc in one lot |
| **eBay** (worldwide) | 15 queries in the browser | ❌ Spanish *Titanium* only (8) |
| **Meshok** | Чернокнижник, Dispel | ❌ the known Russian jewel case ×3 |
| 중고나라 · 번개장터 · Avito · Yahoo TW | — | not reachable today (403 / API gone / needs your click in the browser) |

## Re-check 2026-12-26 and 27 — discs to buy, and Bunjang by photograph [MARKETS-2612C]

⭐ **For sale: the discs with the lost Korean patches 1.22 and 1.23** [NETPOWER-0007-2612] [POWERZINE-0007-2612]**, and the disc with the first film of the game** [POWERZINE-9909-2612]. All five offers were still there on 2026-12-27.

| What | Offer | Price without shipping |
|---|---|---|
| ***Net Power*, July 2000**, two CDs in one case, unused: disc 2 has **patch 1.22** | [Bunjang 380195742](https://globalbunjang.com/product/380195742), two sets | 15.87 dollars each |
| ***PC파워진*, July 2000**, two CDs, used, both in the photographs: disc 2 has **patch 1.23** | [Bunjang 451357745](https://globalbunjang.com/product/451357745) | 7.94 dollars |
| the same set, still sealed | [Bunjang 377306212](https://globalbunjang.com/product/377306212) | 7.94 dollars |
| ***PC파워진*, September 1999**, two CDs, *Forgotten Saga* and *Metanyeo 2*, little used, **both discs in the photographs**: disc 2 has **the film `DISPEL_ad.exe`** | [Bunjang 310629167](https://globalbunjang.com/product/310629167) | 31.75 dollars |
| the same set, much used; only the case is shown, not the discs | [Bunjang 439386579](https://globalbunjang.com/product/439386579) | 15.08 dollars |

Shipping comes on top; the shop offers to join several purchases into one parcel. How to know the discs: [1.22](../assets/patch-1.22/README.md), [1.23](../assets/patch-1.23/README.md), [the film](../assets/trailer-1999-09/README.md). What to do with them: [manual-tasks.md](manual-tasks.md), 1.41 and 1.59. ⚠ *Forgotten Saga* and *Metanyeo 2* are also offered alone, in their shop boxes; those have no film.

**How to search there:** by the full games that an issue gave away. Sellers seldom name the magazine.

| Venue | How it was searched | Result |
|---|---|---|
| **Bunjang Global** (`globalbunjang.com`) | in the browser: by name, sold offers too; some 2,800 titles; 121 mixed offers and some twenty single supplements by photograph | ❌ no *Dispel*, no *Colosseum*, no beta; ⭐ the sets above |
| **KOBAY** | both magazines, and the games on their discs | ❌ only the *Net Power* set of August 2000; nothing for *Forgotten Saga* and *Metanyeo 2* (27 December) |
| **Hellomarket** | 넷파워 | ❌ nothing |
| **eBay** | through a search engine only; its rules forbid automated visits | ❌ no *Dispel*; a few sellers have Korean PC games, some from magazine discs |
| **Three more countries, asked for the first time (27 December)** | Okazii (Romania) and Marktplaats (Netherlands) by the name of the game, Mudah (Malaysia) for magazines with discs | ❌ nothing: Okazii turns *dispel* into *display*, Marktplaats shows fifteen unrelated computers |
| 당근 (Daangn) · 중고나라 (Joongna) | not searched: the first closes its site to Claude, the second refuses our program (see [blocked-access.md](blocked-access.md)) | for the owner's own browser |
| Kongfz (China) · Aukro (Czech Republic) · MercadoLibre (Latin America) · Leboncoin (France) · Wallapop (Spain) · Tradera (Sweden) · Carousell · Kleinanzeigen (Germany) · Subito (Italy) · Vatera (Hungary) | not searched: closed to programs, or no answer (see [blocked-access.md](blocked-access.md)) | for the owner's own browser, Kongfz first: [manual-tasks.md](manual-tasks.md), 1.53 |

The search of Bunjang's shop looks at titles only, so a game inside a mixed lot shows only in the photographs. All the lots that the search found are looked at now (2026-12-27); new ones come every day.

## Re-check 2026-11-06 [MARKETS-2611]

| Venue | New listings since 10-23 | Result |
|---|---|---|
| **KOBAY** | 985 (control `게임` = 482); 58 unlabelled lots, 176 photos | ❌ no Dispel / Colosseum; sibling: a sealed **거울전쟁 Advanced: 은의 여인** (eSofnet *Game and Dream*), ending 2026-11-12 |
| **번개장터** | 97; 7 lots incl. a heap of 50+ loose discs | ❌ none |
| **당근** | 660; 3 lots | ❌ none (아발론 = the board game) |
| **중고나라** | 80; 1 lot (the 68-disc wallet already seen on 당근) | ❌ none |

Also seen: 하우PC 2001-08 and PC사랑 2002-03 cover CDs — the general-PC-magazine lane [NLK-HOWPC].

## Sweep snapshot, August 2026 (browser observations — re-check before quoting) [SWEEP-2608]

| Venue | Item | Price | Notes | Source |
|---|---|---|---|---|
| **Meshok** (RU) | *Чернокнижник* jewel case ×2 — Krasnodar buy-now (to 2026-09-10); Moscow auction ended 2026-09-17 (closed by 2026-10-07) | ₽110 / from ₽500 | cheapest verified Dispel anywhere; the insert advertises a 2001 magazine promotion; a completed lot #74810416 shows the licensed release circulates **2026-12-22:** one lot left, ₽150, St Petersburg, until 2026-12-24 (lot 371077554) [MARKETS-2612B]. **Also wanted:** the three-CD set «Новогодний боекомплект» RPG, 2002 [INFOREG-RU] | [MESHOK] |
| **eBay ES** ×5 | Dispel Titanium (Zeta Games, Grupo Zeta) | €7.73–18.90 | the 2003 edition in its DVD-style case; E2 Soft + Abalon logos on the inlay; siblings Droiyan II / Mirror War Titanium also live (eBay, todocoleccion) | [EBAY-ES] |
| **Ruten** (TW) | 神鬼戰將 bare 2-disc set, dealer 隨緣電玩 (listed 2017, stock 1) | NT$1,899 | the only genuine TW listing; **"big box" listings at NT$17–23k are dropship fakes** (seven shops, stock in the dozens) — their photos prove a complete big box exists somewhere, probably on 闲鱼 | [RUTEN] |
| KOBAY / Bunjang / Danggeun | 디스펠 · 이투소프트 · 아발론 | — | method-verified zero | [SWEEP-2608] |
| 중고나라 Joongna | — | — | **unreachable in Aug 2026** — checked in a browser 2026-10-07 (no Dispel) | [SWEEP-2608] [MARKETS-2610] |
| Yahoo Auctions TW / Mercari JP / Suruga-ya | 神鬼戰將 / Dispel | — | film homonyms only / no items | [SWEEP-2608] |
| eBay, South-Korea-based sellers of 1998–2003 big-box titles | — | — | a want-to-buy channel, not a find | [SWEEP-2608] |

## What was checked programmatically (2026‑07‑21)

| Site | Result |
|---|---|
| **번개장터 Bunjang** (JSON API) | Searched 디스펠 / 디스펠 콜로세움 / 아발론 / E2소프트 / 신귀전장 → **no Dispel‑game items** (only unrelated products; Colosseum + 신귀전장 = 0). Listings rotate — re‑check periodically. |
| **Ruten 露天 (TW)** | **18 API results for `神鬼戰將`** (IDs only) [RUTEN]. Later browser checks saw live listings of the boxed release — bare 2-disc copies and 首發大盒版 big-box sets; **asking prices noted at the time were ~NT$1,899 and ~NT$18k respectively** *(browser-session observation, not re-verifiable from the API entry; prices fluctuate — re-check before quoting)* [LOG](search-log.md). |
| Shopee TW · eBay · Yahoo Auctions JP | **Bot‑blocked** (DNS/403/timeout to automated fetch) — must be checked in a browser. |

## 🇰🇷 Korea — used‑market / auction

| Site | 한글 | Search URL (edit the term) |
|---|---|---|
| **번개장터** Bunjang | 번개장터 | `https://m.bunjang.co.kr/search/products?q=디스펠` |
| **중고나라** Joonggonara | 중고나라 | Naver cafe only: `cafe.naver.com/joonggonara` → search 디스펠 *(the old `web.joonggonara.co.kr` domain is dead — checked 2026-08-02)* |
| **당근마켓** Karrot | 당근 | `https://www.daangn.com/kr/buy-sell/?search=디스펠` |
| **헬로마켓** HelloMarket | 헬로마켓 | `https://www.hellomarket.com/search?q=디스펠` |
| **KOBAY** ⭐ (auctions, retro/collectibles) | 코베이 | `https://www.kobay.co.kr/kobay/item/itemLifeList.do?searchWord=디스펠` — **best bet for an old big box** |
| **옥션** Auction | 옥션 | `https://browse.auction.co.kr/search?keyword=디스펠` |
| **G마켓** Gmarket | 지마켓 | `https://browse.gmarket.co.kr/search?keyword=디스펠` |
| **11번가** 11st | 11번가 | `https://search.11st.co.kr/Search.tmall?kwd=디스펠` |
| **네이버쇼핑** (aggregates 중고) | 네이버쇼핑 | `https://search.shopping.naver.com/search/all?query=디스펠` |
| **알라딘 중고** (media used‑shop) | 알라딘 | `https://www.aladin.co.kr/search/wsearchresult.aspx?SearchTarget=UsedStore&SearchWord=디스펠` |

**Korean collector communities (post a "구합니다"/WTB):** DCInside **고전게임 갤러리** & **lost‑media 갤러리** (`gall.dcinside.com/mgallery/board/lists/?id=lostmedia`), Naver retro‑PC‑game cafes, 뽐뿌 중고장터, 루리웹 장터.

## 🇹🇼 Taiwan — for 神鬼戰將 (boxed release confirmed on sale)

| Site | Search URL |
|---|---|
| **露天拍賣 Ruten** ⭐ (34+ related items, 11 in games — checked 2026-08-02) | `https://www.ruten.com.tw/find/?q=神鬼戰將` *(the old `find.ruten.com.tw` host errors — migrated)* |
| **蝦皮 Shopee TW** | `https://shopee.tw/search?keyword=神鬼戰將` |
| **Yahoo奇摩拍賣** | `https://tw.bid.yahoo.com/search/auction/product?p=神鬼戰將` |
| **PChome 商店街 / 二手** | search `神鬼戰將` |
| **闲鱼 Xianyu** (CN) | probable origin of the TW big-box photo set reused by Ruten dropshippers — unexplored, needs a CN account [RUTEN] |

## 🇯🇵 Japan — best for press kits / promo (TGS/E3/Acclaim era)

| Site | Search URL |
|---|---|
| **Yahoo!オークション** (Yahoo Auctions JP) | `https://auctions.yahoo.co.jp/search/search?p=Dispel+ディスペル` |
| **メルカリ Mercari** | `https://jp.mercari.com/search?keyword=Dispel%20ディスペル` |
| **駿河屋 Suruga‑ya** (retro specialist) | `https://www.suruga-ya.jp/search?search_word=Dispel` |

## 🌍 International

| Site | Search URL |
|---|---|
| **eBay** | `https://www.ebay.com/sch/i.html?_nkw=Dispel+Abalon+E2Soft` · also `Chernoknizhnik` · `神鬼戰將` |
| **Delcampe** (collectibles) | search "Dispel Abalon" from `https://www.delcampe.net` *(deep search-links 404 — their URL format changes; checked 2026-08-02)* |
| **Allegro** (PL) | `https://allegro.pl/listing?string=dispel%20pc` — **live check 2026-08-02: 4 offers of the PL edition, from ~99 zł** — candidates for a complete jubilee set with the trailer discs; the issue's own title is a second search phrase: **„PC World Komputer 15 lat"** [PCW-FTP] |

## Tips

- **Save searches / set alerts** on eBay, Yahoo Auctions JP, Ruten, KOBAY — a one‑off obscure listing is easy to miss.
- A **press kit / preview CD** from **ECTS 2000** (London) or **E3 1999** is the item most likely to hold the demo or a trailer — chase the **Acclaim** angle (Acclaim signed Dispel for the West; see [`../docs/exhibitions.md`](../docs/exhibitions.md)).
- When anything appears: record **exact title, photos, seller, price**, and if it's a disc, get a **byte‑exact image + MD5/SHA‑1** before anything else ([`../lost-media/01-english-demo.md`](../lost-media/01-english-demo.md) checklist).
[SWEEP-2608]: sources.md#sweep-2608
[MESHOK]: sources.md#meshok
[EBAY-ES]: sources.md#ebay-es
[MARKETS-2610]: sources.md#markets-2610
[MARKETS-2623]: sources.md#markets-2623
[MARKETS-2611]: sources.md#markets-2611
[NLK-HOWPC]: sources.md#nlk-howpc
[RUTEN]: sources.md#ruten
[PCWK-DISCS-2611]: sources.md#pcwk-discs-2611
[OWNER]: sources.md#owner
[PCW-FTP]: sources.md#pcw-ftp
[MARKETS-2612]: sources.md#markets-2612
[MARKETS-2612B]: sources.md#markets-2612b
[INFOREG-RU]: sources.md#inforeg-ru
[MARKETS-2612C]: sources.md#markets-2612c
[NETPOWER-0007-2612]: sources.md#netpower-0007-2612
[POWERZINE-0007-2612]: sources.md#powerzine-0007-2612
[POWERZINE-9909-2612]: sources.md#powerzine-9909-2612
