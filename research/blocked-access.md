# Blocked or gated sources — for a VPN, a helper abroad, or a human with an account

Sources we could not read, or could only partly read, because of a **geographic block** (we work from the EEA), a **bot or human check**, a **web firewall** or a **login**. Each row says what the source could give us and how it might be reached later: a VPN exit in the right country, a helper who lives there, or the owner's own browser session. Personal accounts, purchases and sign-ins stay with the owner ([manual-tasks](manual-tasks.md)). We never bypass CAPTCHAs or bot checks ourselves; when the owner passes one in his own browser, we can read the page afterwards. Source IDs resolve in the [source registry](sources.md).

| Source | What blocks us (seen) | What it could give | Way in | Ref |
|---|---|---|---|---|
| **Yahoo! Auctions Japan** (`auctions.yahoo.co.jp`) | **Geo-block**: Yahoo! JAPAN closed its services to the EEA and the UK on 2022-04-06 (2026-11-25) | Japanese listings — Korean-pavilion handouts and press CDs of TGS 1999–2001, publisher press kits, ディスペル | **VPN with a Japanese exit**, or a helper in Japan; buying would go through a proxy-buying service (owner's decision) | [MARKETS-2611B] |
| **Ruten** (`ruten.com.tw`, Taiwan) | Cloudflare human check (the owner can pass it); afterwards the search answers "搜尋服務暫時無法使用" (search temporarily unavailable) to every query (2026-11-25) | Taiwanese listings of 神鬼戰將 (the TW release), T-Time items, the big-box edition | the owner's own Chrome session; a **Taiwanese VPN exit** or a helper in Taiwan | [MARKETS-2611B] [RUTEN] |
| ~~**전자신문** (`etnews.com`) site search~~ — **opened 2026-11-25** | the browser was stopped by a web firewall, but the paper's own search host `search.etnews.com` answers plain scripted requests | read in full for every name variant: 1998–2004 [ETNEWS-ARCH] | — | [ETNEWS-ARCH] |
| **네이버쇼핑** (`search.shopping.naver.com`) | Closed to the browser extension (2026-11-25) | aggregated Korean shop and second-hand listings | the owner browsing it himself; the Naver Open API key ([manual-tasks](manual-tasks.md)) | [MARKETS-2611B] |
| **Naver News Library, Naver blogs and cafés** | The extension is barred from `*.naver.com`; members-only cafés need an account (since 2026-08) | 1999–2001 newspaper scans (SICAF '99, ECTS 1999, DIFECA), café posts by collectors | the owner, or a **helper in Korea** with a Naver account; mobile search answers scripts again [NAVER-M-2611] | [NAVER-M-2611] |
| **동아일보** archive (`donga.com`) | article pages were bot-gated in 2026-08; **the site search answers scripts** with a date window (2026-11-25) | DIFECA 2000–2001 coverage — the organiser's own paper; name searches done [DAILIES-2611] | scripted site search for the lists; **the article pages open in the owner's Chrome** — DIFECA 2000 and 2001 read there on 2026-11-25 | [DIFECA-2000] [DIFECA-2001] [DAILIES-2611] |
| **한국경제** site search (`search.hankyung.com`) | answers our scripts with HTTP 403 after the first result page; in the browser the second page stops at a bot check (Cloudflare), which we do not pass (2026-11-25) | any query with more than ten results | read the first page in both sort orders (covers 20 results) — enough for all our names; beyond that, a human at the keyboard | [DAILIES-2611] |
| **BIGKinds** (`bigkinds.or.kr`) — the press foundation's full-text archive of dailies and sports papers | In Chrome the search page froze twice with under 1 GB of free memory; its search endpoint answers HTTP 400 to our scripts (2026-11-25) | 1998–2002 coverage in the papers we could not search one by one — the sports dailies' game pages, 디지털타임스, 한국일보, 국민일보 and others | the owner's browser with memory to spare; a free account gives full text | [DAILIES-2611] |
| **Yandex** search | CAPTCHA (the owner solved it on 2026-11-25) | Russian-language web, old-games.ru-type communities | the owner solves the check; then we read | [DELTA-2611B] |
| **Mojeek** search | HTTP 403 (2026-11-25) | an independent web index | possibly regional — try another exit | [DELTA-2611B] |
| **Lost Media Wiki** | Cloudflare check in the browser (the owner passed it), API 403 to scripts (2026-11-25) | whether a Dispel article appears | the owner's session | [DELTA-2611B] |
| **중고나라** web search | HTTP 403 to our scripts with an honest user agent (2026-11-25) | Korean second-hand listings | Chrome works — read there | [MARKETS-2611B] |
| **11번가** search | Empty page in the browser (2026-11-25) | new-goods listings (low value) | a human browser session | [MARKETS-2611B] |
| **Korea Game Magazines Archive** (`koreagamemagazinesarchive.org`, KGMA) — **redesigned by 2026-12-01** | the old JSON API answers HTTP 410; the new site has a search page and a **「부록 CD」 (cover-CD) section**. On 2026-12-01 a request of ours to an unlisted page of the new site (`/_full-archive-index/`, a trap for crawlers) made the site **block the owner's IP address**; every page now answers "접근이 차단되었습니다" | the cover-CD section is the direct answer to whether a Dispel demo or trial was ever on a Korean magazine disc before 2001; the search found 103 issues / about 200 pages for 디스펠 just before the block | **only the owner can ask for the block to be lifted** (the block page gives a contact address); afterwards, the owner's own browser, no scripts | [KGMA] |
| **Gamemeca magazine viewer** page images (`gamemeca.com/magazine/file.php`) | The browser extension may not capture these pages (2026-11-25); the OCR text is readable through KGMA | the printed **ECTS 2000 E2Soft booth photo** (PC파워진 2000-10 p.249) and the ECTS 1999 report page (1999-10 p.242) | single page images can be fetched by script with the owner's consent (done 2026-11-25 for the ECTS / SICAF pages) | [SHOWS-9901] |
| **Reddit** | Refuses scripts; the extension is refused (since 2026-10) | posts and comments — **readable through the Arctic Shift archive**; only *posting* needs a person | the owner's account for posting | [REDDIT-AS-2611] |
| **Dispel Discord** | Login required | the community's file stash and members | the owner's account | [RDR-WIKI] |

[MARKETS-2611B]: sources.md#markets-2611b
[RUTEN]: sources.md#ruten
[SHOWS-9901]: sources.md#shows-9901
[NAVER-M-2611]: sources.md#naver-m-2611
[DIFECA-2000]: sources.md#difeca-2000
[DELTA-2611B]: sources.md#delta-2611b
[REDDIT-AS-2611]: sources.md#reddit-as-2611
[RDR-WIKI]: sources.md#rdr-wiki
[ETNEWS-ARCH]: sources.md#etnews-arch
[DAILIES-2611]: sources.md#dailies-2611
[DIFECA-2001]: sources.md#difeca-2001
[KGMA]: sources.md#kgma
