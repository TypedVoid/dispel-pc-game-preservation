# Auction & marketplace watch‑list (physical items)

Where a **Dispel big box, press kit, or preview/demo disc** could surface. Most of these sites are **login/JS‑gated and block bots**, so they must be checked/monitored in a normal logged‑in browser — this page gives ready‑to‑click search URLs and the exact terms.

> **Search terms (paste any):** `디스펠` · `디스펠 콜로세움` · `아발론` · `E2소프트` / `이투소프트` · `神鬼戰將` · `Чернокнижник` · `Dispel Abalon` · `Dispel E2Soft` · `ディスペル`
> **Where each item type shows up:** Korean **big box** → 중고나라 / 번개장터 / KOBAY / 옥션. **Taiwan boxed (神鬼戰將)** → Ruten / Shopee TW. **Press kit / promo (ECTS 2000, E3 1999, Acclaim)** → eBay / Yahoo Auctions Japan / Delcampe.

## 🇰🇷 Korean big box & Colosseum-beta watch (checked 2026-07-31, via real-browser Chrome)

| Target | Result |
|---|---|
| **KOBAY live auctions** — 디스펠 | **0 results** (both 데일리경매 and 삶의흔적 categories; live listings only — sold-history needs an account) |
| **중고나라** | `web.joonggonara.co.kr` is dead; the service lives in the Naver cafe — **needs a Naver account** (Naver is blocked for the browser extension by policy; search `cafe.naver.com/joonggonara` for 디스펠 manually) |
| **Google sweeps** — "디스펠" 아발론 패키지 / "디스펠 콜로세움" | **no sale/auction traces** of the Korean big box or any Colosseum(-beta) CD — only wikis, period articles, blogs |
| **Bunjang API** (earlier) | 0 game items |
| **Colosseum beta CD** | **no second copy ever documented or sold anywhere** — the only known specimen is Anakin's [ANAKIN-BLOG]; the r/DispelRPG community actively hunts it [RDR-COLO] |

**Big-box ID checklist** (from [NAMU]): KR package bonus = **2 character art sheets + world map**; 2 game CDs (+ later mail-out Colosseum CD). Best venues to keep watching: KOBAY saved search, Ruliweb 장터, oldpcgames.tistory (collector shop), Bunjang alerts — and **ask Anakin** — his 2008 post photographs an open case holding his Dispel discs alongside the Colosseum beta [ANAKIN-BLOG]; whether he also has the **big-box packaging** (art sheets + world map) is an open question to put to him, not something the post establishes.

[ANAKIN-BLOG]: sources.md#anakin-blog
[RDR-COLO]: sources.md#rdr-colo
[NAMU]: sources.md#namu

## What was checked programmatically (2026‑07‑21)

| Site | Result |
|---|---|
| **번개장터 Bunjang** (JSON API) | Searched 디스펠 / 디스펠 콜로세움 / 아발론 / E2소프트 / 신귀전장 → **no Dispel‑game items** (only unrelated products; Colosseum + 신귀전장 = 0). Listings rotate — re‑check periodically. |
| **Ruten 露天 (TW)** | **18 API results for `神鬼戰將`** (IDs only) [RUTEN](sources.md#ruten). Later browser checks saw live listings of the boxed release — bare 2-disc copies and 首發大盒版 big-box sets; **asking prices noted at the time were ~NT$1,899 and ~NT$18k respectively** *(browser-session observation, not re-verifiable from the API entry; prices fluctuate — re-check before quoting)* [LOG](search-log.md). |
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
| **Allegro** (PL) | `https://allegro.pl/listing?string=dispel%20pc` — **live check 2026-08-02: 4 offers of the PL edition, from ~99 zł** — candidates for a complete jubilee set with the trailer discs |

## Tips

- **Save searches / set alerts** on eBay, Yahoo Auctions JP, Ruten, KOBAY — a one‑off obscure listing is easy to miss.
- A **press kit / preview CD** from **ECTS 2000** (London) or **E3 1999** is the item most likely to hold the demo or a trailer — chase the **Acclaim** angle (Acclaim signed Dispel for the West; see [`../docs/exhibitions.md`](../docs/exhibitions.md)).
- When anything appears: record **exact title, photos, seller, price**, and if it's a disc, get a **byte‑exact image + MD5/SHA‑1** before anything else ([`../lost-media/01-english-demo.md`](../lost-media/01-english-demo.md) checklist).
