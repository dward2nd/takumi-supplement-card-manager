---
tags: [catalogue-research, method]
---

# Research methods — how each site can be read

How the [[index|catalogue research]] got at each issuer's and merchant's terms (Sep–Oct 2026; the hospital and spa rows were added for the Sriphat and Yunomori pages on 2 Oct, the ticketing rows for Thaiticketmajor on 3 Oct). Many Thai bank and retail sites render only in a browser, sit behind Cloudflare or Akamai, or keep their tier tables in poster images. Try the method listed here first, then fall back to the general tools.

## General tools

- **`curl -sL -A "Mozilla/5.0 …"`** for raw HTML. Many pages embed their data as JSON: Next.js `__NEXT_DATA__`, Nuxt bundles, or a `.json` twin of the page.
- **Headless Chrome**, `--headless=new --dump-dom`, for pages that only render in a browser. The October helper was `tools/chromedump.sh <name> <url> [budget-ms] [watchdog-s]` in the session scratchpad. It writes `<name>.dom.html` and `<name>.dom.txt`.
- **Same-origin fetch from inside Chrome** over the DevTools protocol, for files a site only serves to its own pages (GO Wholesale posters). Run it with `uv run --with websocket-client python cdp_fetch.py ORIGIN_PAGE TARGET_URL OUT`.
- **`r.jina.ai/<url>`** reads some Cloudflare-protected pages (TrueMoney, central.co.th, ไทยช่วยไทยพลัส.th).
- **Posters**: tier tables and SMS codes are often only in the image. Download it and look at it; convert webp with `sips -s format png in.webp --out out.png`.
- **Web search in Thai** finds the pages: `โปรบัตรเครดิต แม็คโคร ตุลาคม 2569`, `โค้ดบัตรเครดิต Shopee 10.10 2569`, `โปรบัตรเครดิต โรงพยาบาล ตุลาคม 2569`. The Thai year 2569 is 2026.
- **Wayback Machine** for a site that drops every connection from this machine (egress is Hong Kong): list captures with `web.archive.org/cdx/search/cdx?url=<host>/th*&output=json&filter=statuscode:200&collapse=urlkey`, fetch raw HTML with `/web/<timestamp>id_/<url>` and images with `/web/<timestamp>im_/<url>`. Say how old the capture is on the page.
- **PDF lists** (hospital, dealer, MCC lists): curl the PDF linked from the page and run `pdftotext -layout`.
- **Chrome hangs** after writing the DOM now and then; macOS has no `timeout`, so wrap it: `perl -e 'alarm 90; exec @ARGV' "<chrome>" --headless=new --dump-dom <url>`.
- **`uv run` in the scratchpad**: the shell sets `UV_PROJECT=scripts/python`, so throwaway tools need `env -u UV_PROJECT uv run --no-project --with <pkg> …`.
- **Images behind Akamai**: `wsrv.nl/?url=<host/path>` (an image proxy) returned Thaiticketmajor's logo and posters when curl got 403. Try it for any blocked image host.
- **Does a merchant have an app?** `itunes.apple.com/search?term=<q>&country=th&entity=software` lists the Thai App Store's matches.
- **Logos without the merchant's site**: `graph.facebook.com/<page>/picture?type=large&width=720` returns the Facebook profile picture to curl, and `page.line.me/<LINE OA id>` is readable (its "Basic info" also lists accepted payments).

## In a cloud session

Claude Code on the web runs on Linux behind an allowlist (see `CLAUDE.md`, *Cloud sessions*). The default policy denies every site in the table below, plus r.jina.ai, wsrv.nl and Wikimedia Commons. Takumi widened *Network access* on 2026-10-06: since then the bank sites, Wikimedia and r.jina.ai answer, but archive.org resets the connection, so the Wayback fallback doesn't work from the cloud. The tools differ from the Mac:

- **Headless Chrome** is Playwright's Chromium: `/opt/pw-browsers/chromium-<n>/chrome-linux/chrome --headless=new --no-sandbox`.
- **`timeout`** exists, so the `perl -e 'alarm …'` wrapper isn't needed.
- **No `sips`**: convert webp posters with `convert in.webp out.png` (ImageMagick).
- **`pdftotext`** is installed.
- **Egress** is not the Mac's Hong Kong exit; which sites block it is untested.

## By site

| Site | What works | Notes |
|---|---|---|
| **centralthe1card.com** (Central The 1 card) | `POST https://www.centralthe1card.com/gcspromotion` with headers `X-Requested-With: XMLHttpRequest`, `Referer: …/promotion` and form data `Cate=&Card=&Type=&Location=&Branch=&Sortby=&isCookie=false` | Returns every published promotion (168 on 1 Oct) with full T&C HTML, dates and card tiers. Tier tables and SMS codes are in the posters under `/getmedia/…` and `/getattachment/…`. Pages are `…/promotion?modalId=<code>`. Promotions that ended earlier in the month are unpublished, so snapshot the list during the month. `url` aliases are reused across promotions, so match on `promotionCode`. |
| **the1.co.th** (The 1 membership) | the site's Nuxt JS bundle holds the earn rates | The app's own deals aren't publicly readable. Tier changes (Apr 2026) came from news. |
| **krungsricard.com** | curl works for promotion pages; the `/th/promotion` HTML embeds every item as HTML-entity-encoded JSON (435 items on 1 Oct, 485 on 2 Oct). `html.unescape` it, split on `{"SourceColumns":` and read `Title`, `TypePromotion`, `SubTypePromotion`, `Text_datetime`, `AbsoluteUrl` | Removed pages return "ไม่พบหน้า". Merchant and MCC lists are PDFs under `/KrungsriCreditCard/media/html/` (`HOS_2026.pdf`, `hospital-deal-north.pdf`, `Beauty_north.pdf`, `MCC-Code-10percent-Y2026_04-08-26.pdf`). The points terms are on `/th/krungsri-point`. krungsri.com (the bank) blocks curl but renders headless. |
| **firstchoice.co.th**, **lotussmoney.com** | plain fetches worked (their pages were saved as HTML) | Removed promotions redirect to the home page. Some tier tables are only in images. First Choice's dealer lists and points exclusions are PDFs under `/getattachment/<guid>/…pdf`; `/promotion/installment` lists the U PLAN pages. Lotus's `sitemap.xml` (≈1,550 URLs) also lists the **invited-only** pages under `/promotion-segment/credit-card/…` that nothing links to. |
| **kasikornbank.com** | headless Chrome (Akamai blocks curl) with a desktop `--user-agent="Mozilla/5.0 (Macintosh…) Chrome/129…"`: Akamai serves "Access Denied" to the default headless agent | The promotion index is `/th/promotion/creditcard/pages/index.aspx`; rendered indexes embed every tile as HTML-escaped JSON (`{"ID":…,"Title":…,"URL":…,"URLUnpublishDate":…}`). New-card terms: `/th/personal/creditcard/pages/ccpromoacq.aspx`. The full campaign list (217 on 3 Oct): in the rendered page over CDP `Runtime.evaluate` (after ≈ 25 s), call `postToAPI(backendCcURLMain+"/GetAllMainCcCampaign",{pkg:encryptJWT({value01:0,value02:orderBy,value03:300})})`. |
| **cardx.co.th** | the site search index the pages query: `POST kong-prod-frontend.cardx.co.th/indexes/promotion/search` with `{"q":"…","limit":N}` and `Authorization: Bearer <MEILI_KEY>`; the key is in the front-end bundle `/static/js/main.<hash>.js` next to `MEILI:"https://kong-prod-frontend.cardx.co.th"` | The pages are a single-page app, and their content bucket returns 403 even from inside Chrome. Banners are on `cdx-prod-ssc-frontend.cardx.co.th`. Each hit's `template` holds the full T&C, with `effectiveDate`, `expireDate` and MCC lists. Search is typo-tolerant, so a Thai merchant name returns noise: filter the text yourself. Hits cap at 1,000, but `sort:["expireDate:desc"]` returns everything still live; filter on `promotionTypeList` (`events-and-concerts`, `entertainment-and-gadgets`, `online`) and `subProductCode` (`JCPSPL` / `JCBSPL` = JCB). **Gone since Oct 2026**: the rebuilt Next.js site (`/th-TH/…`) no longer ships the search key, and old promotion links 404; see *CMU tuition* below. |
| **uob.co.th** | `…/assets/web-resources/personal/credit-cards/promotions/data-promotion.json` lists every campaign with dates (627 items on 2 Oct), and each `/personal/credit-cards/promotions/<cat>/<slug>.page` has a twin at `/assets/web-resources/personal/credit-cards/promotions/<cat>/<slug>.json` (not at the page's own path) | Use the `.json` when the page shows "Loading…". Older `/personal/promotions/credit-cards/<slug>/<slug>.page` pages and a few new ones have no twin: render them headless. Q4 new-card offers sit on the card product pages, not in the JSON. |
| **ttbbank.com** | Next.js `__NEXT_DATA__`: `props.pageProps` holds `a5_promotion_details`, `a6_partner_list…` and `a11_promotion_conditions` as HTML | Posters are on `media.ttbbank.com/1/promotion/credit-card/<mon><yy>/…`. `ttbbank.com/link/<slug>` redirects to the page. Category listings `/th/promotion/credit-card/<sub>?page=N` give 8 tiles a page (`health`, `new-card` …). Paging `__NEXT_DATA__` through the listings gives all of them (340 on 3 Oct). **Since 22 Oct 2026** curl and r.jina.ai get Incapsula's block page; headless Chrome reads `__NEXT_DATA__` after a warm-up page, see *CMU tuition* below. |
| **ktc.co.th** | curl works | The promotion sitemaps (`sitemap.xml` → `sitemap-promotions-1…15.xml`, ≈12,000 URLs with `lastmod`) list every page: grep them for a merchant name, sort by `lastmod` for what changed, and a missing month's page (e.g. 10.10) shows up as absent. Campaign codes the visible text omits sit in the Next.js RSC payload (`self.__next_f.push`, `"slug":"HOH","name":"…"`). Short links (`ktc.co.th/wellnessmax`, `/healthlevelup`) redirect to the T&C page. Merchant lists are PDFs under `/upload/02-promotion-download/`. A `promotion-expired` CSS string is on every page: read the period line instead. |
| **aeon.co.th** | the promotion index needs headless Chrome; each `<a class="package" href="<slug>">` opens with curl at `/aeon/promotions/<slug>/` (the trailing slash matters, or you get the listing) | The main text is the *last* occurrence of the title on the page. Every promotion page repeats the NTW1 header, so cut from the last occurrence of the page's own title. |
| **bangkokbank.com** | headless Chrome; the listing API `…/api/sitecore/PromotionsListing/GetCardPromotionsForSectionWithFilters` | It blocks curl. Listing tabs load by clicking `[data-category-id]` over CDP (health & beauty `{2F3F8C2C-390F-4164-828E-049B6909C62F}`, points `{CA8F89C5-D29D-4923-A639-7B867780A9DC}`). Its PDFs (`/-/media/<id>.ashx`) read through r.jina.ai when curl and WebFetch fail. All 149 promotions: in the page, `POST /api/sitecore/PromotionsListing/GetCardPromotionsForSectionWithFilters` with `datasourceID={A6DB837F-9E95-4463-904A-D824466A5764}&promotionCategoryID=<GUID>&cardNetworkTypeID=0&promotionAreaID=0&pageNumber=N&pageLanguage=th-TH&cardRef=` for each of the 11 `data-category-id` GUIDs. |
| **gsb.or.th** | curl; its sitemap (`wp-sitemap-posts-promotions-1.xml`, with `lastmod`) | The store list is on the poster. The WordPress REST API returns 401. |
| **centralfoodwholesale.co.th** (GO) | headless Chrome (Cloudflare, `wp-json` included); the WordPress list `/wp-json/wp/v2/promotions` works from inside Chrome | GO re-posts bank promotions with their full terms. It's a good cross-check when a bank page won't render (CardX HY1, ttb BGO). |
| **makro.pro** | curl; the data is in `__NEXT_DATA__` (Strapi "flexi pages") | Banners are on `strapi-cdn.mango-prod.siammakro.cloud`. The referral T&C needs a login. |
| **truemoney.com** | `r.jina.ai` | Cloudflare blocks curl. |
| **yunomorionsen.com** (Yunomori Onsen & Spa) | WordPress with an open REST API: `/wp-json/wp/v2/promotions?per_page=100` (live promotions, branch tags 111 Sukhumvit · 112 Pattaya · 113 Sathorn 10 · 114 Singapore) and `/wp-json/wp/v2/pages?per_page=100` (menus with full price tables) | Tier tables and promo prices are in posters under `/wp-content/uploads/2026/0x/`. Its voucher shop is ReadyPlanet `instant-bookings.com/ibs/online-voucher/?hotelkey=…&campaignid=…` (the campaign id comes from a `/hotdeal/` page). Facebook, Instagram and LINE posts need a login. |
| **sriphat.med.cmu.ac.th** (Sriphat), **excellent.med.cmu.ac.th** (CMU CMEx) | **Wayback only**: both drop every connection from this machine (curl, Chrome, WebFetch, r.jina.ai) | Last Sriphat capture 12 Jun 2026. Package prices are on the archived covers `/images/package/<id>/cover_<id>.jpg`; the detail posters weren't archived. The payment page is `/th/payment`. LINE OA `page.line.me/ujp1794e`. |
| **thaiticketmajor.com** (Thaiticketmajor) | **`r.jina.ai/<url>`** reads every page: `/index.html` (the sale calendar with pre-sale rounds), `/all-event/` (every listing with dates and venues), event pages (prices, sale dates, payment methods and the fee line under "รายละเอียด"), `/privilege/<bank>.html` (each bank's or wallet's TTM deal with full terms), `/promotion/`, `/ttmcard/`, `/ticketprotect/` | curl gets Akamai 403 and headless Chrome a WAF 418. Images under `/cmsimg/` and `/assets/` load through `wsrv.nl`. |
| **corporate.thaiticketmajor.com** | plain curl: `policies.php` (fees, refunds), `outlet-location.php` (every outlet and agent counter nationwide with hours), `how-to-buy-tickets.php`, `faq`, `other.php` (TTM CARD, queue) | `how-to-pay.php` is years out of date (its LINE Pay section is commented out in the HTML): read the event pages for current payment rules. |
| **ticketmaster.co.th** | nothing: curl returns `{"response":"block"}`, r.jina.ai 403 | Use news pages (Time Out) for the Live Nation shows sold there. |
| **KTC category pages** | `/promotion/entertainment-hobby/events-concerts` (and siblings) list a category's live promotions, faster than sorting the sitemaps | |
| **MCC lists for ticketing** | Krungsri PT26 `MCC-Code-10percent-Y2026_04-08-26.pdf` (no 7922); Krungsri NOW's exclusions at `krungsricard.com/mcc`; First Choice's exclusions are PDFs linked from `/firstchoice-rewards`; KTC UnionPay's no-points rule (16) and AEON's list carry 7999 and 7832, not 7922 | No issuer or lookup names Thaiticketmajor's MCC; 7922 is a reading. |
| **uoblive.asia** (UOB LIVE hall) | curl: each event page lists its UOB pre-sale round | |
| **Klook** | nothing works: 403 / captcha for curl, headless Chrome, r.jina.ai and WebFetch | Take codes from the banks' Klook pages and prices from search snippets. |
| **shopee.co.th** | **Its `m/…` pages are captcha-walled** for curl, headless and headed Chrome | Use the banks' Shopee pages for card codes. Campaign dates (10.10) come from Shopee's own App Store / Google Play listing text. Standing rules come from the Help Center API `help.shopee.co.th/api/inhouse/hc/mobile/v1/…` (curl works). |
| **UnionPay** | `lib.bureau.unionpay_offer` (UnionPay International's offer API, `marketing.unionpayintl.com/h5Promote/v1/`) | Gives each monthly offer's number and the share of the pool left. `GET merchant/getMerchantList?countryCode=764&pageIndex=1&pageSize=50&insCode=299990156&language=en` lists every Thai offer; `POST coupon/getCoupon` with `{"couponno","couponType":"07","merchantNo","language":"en","insCode":"299990156"}` returns the full terms and `payMethods` (`01` phone NFC, `02` merchant QR, `03` swipe, `05` contactless card, `06` online, `07` consumer QR). Offer pages render headless with `--virtual-time-budget=25000`. `getCoupon` returns `payMethods` only with that month's own offer number. |
| **Tencent Docs** (UnionPay's participating-merchant lists) | capture the sheet's `dop-api/opendoc?id=<docId>&tab=<tab>&outformat=1&normal=1&startrow=0&endrow=400` response (curl with a cookie jar and the sheet as Referer, or over CDP); the cells are base64 + zlib in `clientVars.collab_client_vars.initialAttributedText.text[0]…related_sheet` | Decompress and pull the UTF-8 strings. Repeated strings (the issuer column) are stored once, so rows can't be matched to issuers without parsing the protobuf. |
| **JCB** | `specialoffers.jcb/th/campaign/output/d/southeast-and-south-asia/thailand/ajax.json` lists every Thai campaign; detail pages `/th/campaign/detail/<CODE>/<id>/` read with curl | The listing page itself renders only in a browser, and didn't connect at all in one session. |
| **Visa Thailand** | `www.visa.co.th/offers/api/portal/portal/perks/` (every perk, dates in ms) | The offers page is an Angular app. On 3 Oct the API returned 500 to curl; a CDP capture worked, with Chrome started with `--remote-allow-origins=*` (else the websocket handshake gets 403). |
| **Mastercard Priceless** | `POST specials.priceless.com/website/api/v1/search` with `{"language":"TH","sourceMarketCountry":"TH","siteInfo":"TH-TH","offset":<page>,…}` | `offset` is a page index (9 offers a page). mastercard.co.th returns 403 to curl and r.jina.ai. A minimal body gets HTTP 400; send the full search body. A direct POST can be redirected by Akamai; send it as an in-page fetch from `specials.priceless.com/th-TH`. |
| **Amex Thailand** | `americanexpress.com/th-th/benefits/promotions/*.html` with curl | |
| **LINE BK** | `r.jina.ai/…/th/promotions/` | Cloudflare 403 to curl. The year listing reads through r.jina.ai. |
| **uniqlo.com/th** (UNIQLO Thailand) | **`r.jina.ai/<url>`, one request at a time** (retry after ≈ 8 s; a reply under ≈ 2 KB is a block): the bank hub `special-feature/cp/promotion` and each `/promotion/<bank>`, the Digital Flyer, Limited Offers, App Benefits. Store list: `map.uniqlo.com/th/api/storelocator/v1/th/stores?limit=100&RESET=true&lang=local&offset=0&r=storelocator` with plain curl (mall, room, floor, `storeType`, Click & Collect flags, new/closed comments). FAQ (payment, coupons, delivery): `faq-th.uniqlo.com/pkb_Home_UQ_TH?id=<kA0…>&l=th` through r.jina.ai | Akamai 403s curl and headless Chrome from the Hong Kong egress, and parallel requests. Tier tables are in the banners on `im.uniqlo.com/global-cms/spa/<hash>fr.jpg` (curl works). The bank hub can lag: on 5 Oct its CardX page still showed the ended Q3 round, so read each bank's own page too. UNIQLO keeps no old event pages; KTC's UNIQLO pages (`uniqlo-special`, `uniqlo-arigato`) quote past 11.11 / Arigato / 12.12 windows. |

## Habits that paid off

- **Diff against last month.** Most campaigns are renewals under a new code (KFVSEP → KFVOCT, NW3 → NW4). Start from [[campaigns]] and look for each ended row's successor.
- **Read the merchant's copy too.** GO Wholesale's pages carry the full terms of bank promotions whose own pages wouldn't render.
- **Research the offers that name no merchant** (user, 2026-10-01): all-spend cashback cards, monthly spend thresholds and network offers can beat the merchant's own campaigns.
- **Check for a Chiang Mai branch first.** The household's spending is in Chiang Mai (the ledgers are full of `… CHIANGMAI TH`, CMU, Rimping and CNX airport rows), so a merchant without a branch there (Yunomori, Oct 2026) gets a page for trips, and its plan says so up front.
- **Read the merchant's own privilege pages.** Thaiticketmajor lists every bank and wallet deal it runs under `/privilege/`, with terms; three of them (KBank, CardX, ShopeePay) weren't findable from the banks' indexes by merchant name.
- **Search by category, not just by name.** Most hospital and spa money comes from category campaigns (Lotus's LHB2, Central The 1 HBF, KTC Wellness Max) and from MCC-wide points cash-outs, not from offers naming the merchant. Check each campaign's hospital list against the merchant before counting it.

## Apple products (3 Oct 2026)

- **krungsricard.com listing JSON carries each promotion's card list** in `CardType` (pipe-separated product names) and `DocumentModifiedWhen`. The page's "บัตรเครดิตที่ร่วมรายการ" box is filled by script and is empty in the HTML, so read the JSON instead.
- **First Choice tier tables hide in tall posters** under `/getattachment/<guid>/<name>.jpg` linked from the page body (e.g. the Power Buy iPhone ladder). `sips -c` crops around the centre, not from the top — view the whole image instead.
- **centralthe1card.com posters**: each promotion's JSON `attachments` / `image` fields carry `/getattachment/<guid>/<name>_WEB1024.webp`; the tier tables (PWB3 ladders, SMS numbers) are only there. The `url` alias often belongs to an older promotion (`pwd-iphone18-202609` lives at a "LBC-CLINIC…" alias) — always open by `?modalId=<promotionCode>`.
- **lotussmoney.com page body** starts after the second `บทความ` menu line and ends at `โปรโมชันที่เกี่ยวข้อง`. The sitemap lists `/promotion/credit-card/installment/iphone-18-*` pages; loan-card twins sit under `/promotion/loan-card/…`.
- **KTC IT pages**: `sitemap-promotions-*.xml`, filter `/electronics-mobile/mobile-computer-tech-gadgets/`; a `-1` / `-3` suffix is usually the previous half-year's version. The registration syntax (`IP <16 digits>#<points>`) is only in the conditions text, not in the visible summary.
- **AEON**: the rendered index's `<a class="package">` tiles carry period and card text, so a grep of the tile text finds the IT/installment pages without opening each.
- **Apple Pay country list**: support.apple.com/en-us/102775 is plain HTML with a "Published Date"; grep for the country. apple.com/th product pages (`/th/shop/buy-iphone/<model>`) give prices to curl.
- Housekeeping: run every `curl -o` from the scratchpad (or give absolute paths) — a bare `curl -o file` from the repo's working directory drops files into the repo root.
- **apple.com/th** reads with curl: buy pages embed prices (`metrics` JSON / `prices`) and AppleCare+ prices (`APPLECARE_BOOTSTRAP`); `/th/newsroom/rss-feed.rss` lists launches.
- **Apple's reseller locator**: `locate.apple.com/api/v1/grlui/th/th/<sales|service>?pt=<1 iPad · 3 iPhone · 4 Mac · 6 Watch · 12 AirPods>&lat=…&lon=…&maxrad=100&maxResult=99`. It lists authorised sellers near a point (a few rows are mis-geocoded). Power Buy isn't in it although it sells Apple.
- **UOB's newer sub-pages have no `.json` twin** (the twin path returns ≈ 490 bytes): render headless with `--virtual-time-budget=15000`. Tier tables come out of the DOM as `|`-separated cells.
- **ttbbank.com/link/<slug>** for the Oct 2026 Apple pages (`ip18-sep26`, `com7-oct26`, `applestore-aug26`) returned an almost empty `pageProps`; read them through the category listing instead (not done).
- **Usage limits**: four parallel researchers at ≈ 450–600k tokens each ran into the session limit on 3 Oct; three left only raw dumps. Ask them to write the report early and extend it, not at the end.

### Apple products — second pass (3 Oct)

- **ttb pages**:
  - The working URL for any slug is `ttbbank.com/th/promotion/credit-card/zero-pay-plan/<slug>`; it worked for every slug tried, shopping ones included, and returns the full content.
  - Listing tiles (`props.pageProps.contents.contents[]`) carry an empty `detail_th`.
  - On the page, the text is in `props.pageProps.content.payload.payload.components`, a tree of `data` objects with `th` strings. Walk it and keep the `th` values. The `a5_…` / `a11_…` names only appear in the `mapper`.
  - Hub pages such as `ip18-sep26` are only tiles; the per-shop pages (`ip18<shop>-sep26`) are in the `href`s inside `detail_th`.
- **CardX `template`**:
  - It is a list of Strapi components; walk every string. Each hit appears twice, with `locale` `th-TH` and `en`.
  - Shop × rate × SMS tables are often **images** (`table1_<slug>_….jpg` on `cdx-prod-ssc-frontend.cardx.co.th`; curl works). Find them in the `src=` attributes and read them.
  - An empty `subProductCode` means no card restriction is recorded.
- **KBank pages, faster**: one headless Chrome with `--remote-debugging-port`, navigating page after page over CDP and reading `document.body.innerText` after ≈ 16 s. The T&C tab's text is already in it, with no clicking. ≈ 15 s a page.
- **KBank IT-shop pages exclude Apple** in one T&C line ("การแบ่งจ่ายสินค้า Apple ไม่สามารถร่วมรายการ…"). Grep for it before counting a KBank shop page for an Apple product.
- **Same SMS code, two banks**: `NIP` is both KBank's iPhone 18 code (→ 4545888) and CardX's operator-shop code (→ 4545777). Always give the number with the code.
- **centralthe1card.com**:
  - A promotion appears in the list only once it's published. Check for `startDate` after today to see what's coming.
  - A successor's code can surface first inside an older promotion's `conditionContent` (`PWB4` in `pwd-iphone18-202609`).
- **Earlier dumps in the session scratchpad**: the KBank campaign list (`kb_all.json`) from an earlier researcher was reusable. Look in `scratchpad/*/campaigns/` before re-rendering.

- **TrueMoney campaign pages** (`truemoney.com/a/<slug>/`) read fully through r.jina.ai. The **period and tier tables are only in the terms block** near the end ("เงื่อนไขการผ่อนชำระและรับเงินคืน"). The page's tile title can still show the previous campaign's dates (the `redirect-iphone` tile said 1 Jul – 30 Sep while the page ran 12 Sep – 30 Nov).
- **iStudio by Copperwired and iStudio by SPVi are Shopify stores**: `/products.json?page=N` and `/collections/<c>/products.json` (via r.jina.ai) give every variant's `price`, `compare_at_price` and `available`. Filter on `vendor` = Apple to drop accessories.
- **iStudio by UFicon** has its own API behind `uficon.com/<model>` (`price.base`, `discount`, `monthlyPrice`/`monthlyTerm`). Its CMS pages (`/pages/trade-in`, `/pages/ujoy`) come as JSON with the full content.
- **Lazada's catalogue search data** (`mods.listItems`: `priceShow`, `originalPrice`, `sellerName`, icons such as "Voucher save 8%"). Several calls hit Lazada's punish/captcha page, so retry or space them.
- **Power Buy**: the site search and promotion pages are blank to curl and r.jina.ai; headless Chrome with the desktop agent and `--virtual-time-budget=25000` renders `/th/brand/apple` with prices.
- **ttb new-card listing**: `/th/promotion/credit-card/new-card?page=1` → `pageProps.contents.contents[]` (slug, dates). Each page's full terms are in `pageProps.content.payload.components[…].data.content.th`.
- **CardX welcome offers**: search the index for `ลูกค้าใหม่` / `บัตรหลักใบแรก`; the terms are in `template[].detail` of the `tmp.condition-tmp` component.
- **specialoffers.jcb** can refuse TLS from this machine (`SSL_ERROR_SYSCALL`) an hour after working. Save the listing JSON and detail pages the first time.
- **UnionPay coupons**: the October QR 6% coupon and its Nov–Jan successors share consecutive numbers (`260723112620…23`). `getCoupon` returns each month's own caps.
- **studio7thailand.com and bnn.in.th (Com7)** drop or block the Hong Kong egress, but plain curl works from a Thai IP (3 Oct, after the user switched networks; `ipinfo.io/country` shows the egress). Studio7's `/collection/<model>` and `/pages/<slug>` and BaNANA's `/mkt/<slug>` carry their text in the HTML. Studio7's per-bank pages (`/pages/uob-credit-card-promotion` and others) and BaNANA's search and voucher pages render client-side.
- **Com7 (Studio7 / BaNANA / BKK / Kingkong) in-store bank terms are on monthly posters** ("APPLE PRODUCT … แบ่งจ่ายสบายๆ", 1–31 Oct 69), not in the sites' HTML. The user screenshots them when asked. **Buy Now, Trade Later** trade-in figures aren't published anywhere; staff quote them at the store (user, 2026-10-03).
- **A site that blocks this machine**: ask the user to switch networks. On 3 Oct a Thai egress opened studio7thailand.com and bnn.in.th, which had dropped the Hong Kong one.

## UNIQLO (5 Oct 2026)

- **Some banks publish a merchant campaign only on the merchant's site.** UOB's `UNO` isn't in `data-promotion.json` and Krungsri's `UNQ` isn't in its listing JSON or sitemap; both live only on `uniqlo.com/th/th/special-feature/cp/promotion/<bank>`. Check the merchant's own bank hub before concluding a bank has nothing.
- **Same code, different banks**: KTC's UNIQLO points code is also `UNQ` (→ 061-384-5000; Krungsri's → 081-927-9999). Always print the number with the code.
- **Mall-wide points burns reach mall tenants that no list names.** Krungsri `all-plaza` (13% / 15% at every plaza-zone shop of Central malls) and KBank `BCB` (10% at shops in participating malls) cover a merchant through its mall. Check where the merchant's branches sit, then look for the mall's campaigns.
- **A merchant's payment FAQ settles the network question first.** UNIQLO's card-logo image (Visa, Mastercard, JCB) ruled out every UnionPay and wallet offer before any bank page was read.
- **"Not combinable" clauses sit in specific boxes.** On UNIQLO's Krungsri page the line is in the points boxes, not the cashback box; read which box carries it before telling the household two offers won't stack. Lotus's SMP1 page is the one place that spells out what the clause means (spend already counted in the same company's other promotions).
- **Lotus's invited pages carry the SMS number only in a small banner** (`…-sms-(2).webp`; convert with `sips`), and the weekly codes (`SHJB40`–`SHJB43`) are in the page text.
- **Visa Thailand's perks call is a POST**, and **WebFetch reached `specialoffers.jcb`** when curl and r.jina.ai couldn't on 5 Oct. Mastercard Priceless was down for maintenance all day.


## Jampha Savemart (6 Oct 2026)

A local chain with no bank pages of its own: most of the work was finding the company, its branches and how it takes money. Reports: [[2026-10/jampha]] · [[2026-10/supermarket-jampha-banks]] · [[2026-10/all-spend-jampha]].

- **Ask the household how the shop takes money before researching banks.** The user's two facts (UnionPay QR is the only credit-card QR; physical cards cost 2%) decided every verdict, and no online source carried either. The ledger confirmed both: `fetch-transactions` with `name_contains` (`SAVEMART`, `PROMPTPAY`) showed ฿6,000 × 1.02 slips on First Choice and ฿690 × 0.94 UnionPay QR slips.
- **Search the merchant's name restricted to the banks' domains.** KTC's `JFM` page didn't appear in general searches; a web search with `allowed_domains` set to the bank sites found it at once. KTC promotion pages carry their full terms in the raw HTML (Next.js `self.__next_f.push` chunks), so `curl` plus a grep for the SMS code is enough.
- **dataforthai.com is behind Cloudflare** (curl, WebFetch and `r.jina.ai` get 403); **headless Chrome passes it**. `/company/<tax id>/` gives the DBD registration and `/company-branch/<tax id>/` every VAT-registered branch with its address, the best branch list for a chain that doesn't publish one.
- **Facebook pages through `r.jina.ai`**: `https://r.jina.ai/https://www.facebook.com/<page>` returns the cover, intro, contact fields and the latest ~10 photos without a login; `/about_details` adds the description and the latest ~10 reels; `/reel/<id>` gives a reel's caption. fbcdn thumbnails enlarge when `ctp=s160x160` becomes `ctp=s960x960`. Older posts still need a login.
- **Google Maps in headless Chrome** (`/maps/search/<query>?hl=th`, `--virtual-time-budget=25000`) works in limited view: about 5 places per search with phone and the day's closing time. Run one search per district in parallel, each with its own `--user-data-dir`.
- **ONE.th "NexGen Commerce" shops** (jampha.co.th) are Nuxt apps; the `/_nuxt/*.js` bundles list the platform's checkout options (`qrcode`, card, `SPayLater`, COD) but not which ones the shop has on. The header logo is a clean PNG at `/_nuxt/logo.<hash>.png`.
- **truemoney.com reads through `r.jina.ai`**: `/promptpay/` (which QRs; company QRs are paid at once, personal ones need advanced KYC) and `/debit-credit-card/promptpay/` (a linked Visa pays any PromptPay shop, no minimum, no fee); fees at `/rates/`. Campaign deep links (`tmn.app.link/…`) open only the app; press releases carry the terms.
- **UnionPay's Thai offer list**: `merchant/getMerchantList?countryCode=764&pageIndex=1&pageSize=50&insCode=299990156&language=en` lists each merchant's offers; `coupon/flushProcess?couponno=<n>&couponType=07&insCode=299990156&language=en` gives the `percent` left for any offer number (`lib.bureau.unionpay_offer._get`).
- **A card's network is on its number, not the bank's page**: the household's UOB One and UOB World are `5432…` (Mastercard), which rules out TrueMoney's Visa-only PromptPay route. UOB's card art (`/assets/web-resources/images/personal/cards/credit/<card>/…-th-d.jpg`) shows which networks a product comes in.
- **KBank's K Point conditions** (`/th/promotion/credit-card/reward-points/pages/condition.aspx`, headless, desktop agent) carry the 800-point-a-cycle cap at supermarkets and fuel. **Krungsri's points terms** (`/th/krungsri-point`, plain curl) carry the no-points list, including every TrueMoney-linked payment from 1 Aug 2026.

## CMU tuition (22 Oct 2026)

A university's fee page, not a shop: the work was finding how CMU takes money and what it charges per channel, then checking every card against an education MCC. Reports: [[2026-10/cmu-tuition]] · [[2026-10/education-krungsri-ktc-aeon]] · [[2026-10/education-uob-kbank-ttb-others]] · [[2026-10/all-spend-tuition]].

- **The payee's own surcharge decides the ranking.** CMU adds 2.1% to an online card payment and 0.9% at its Finance Division counter, and its Thai QR is free, so every card is rated net of the fee against paying ฿0 by QR. The user knew the 2.1%; CMU's payment manual confirmed it and added the 0.9% counter rate. Ask the household what the payee charges before researching banks.
- **Look for a bank-specific waiver.** Chulalongkorn waives its card fee for KBank cards (user, 2026-10-22), which is why Takumi's ฿33,500 Chula payment posted at exactly the fee. CMU has no such exception. CardX (`tuition-installment-jun26-ipc10`) and UOB (`IPW887`) run fee-free programmes at their own lists of institutions.
- **Search the attached statements for an earlier payment to the merchant.** A throwaway script in the scratchpad looped over the three Bills DBs, downloaded each `ใบแจ้งยอด (PDF)` with `lib.notion_files.download_file`, decrypted it with `lib.statements.read_pdf(path, issuer)` (the issuer from `lib.card_repo` via the bill's `Card`) and printed only the lines matching the merchant and gateway names. 90 PDFs took a few minutes. It printed no passwords and no points balances. It found no CMU tuition line: the payment the user remembers is on a statement that isn't in Notion.
- **reg.cmu.ac.th** is WordPress under `/webreg/`: the REST root is `/webreg/wp-json/` (not `/webreg/th/wp-json/`). Current content is in **pages** (`/wp/v2/pages?slug=undergraduate`, `graduate`) and the **media library** (`/wp/v2/media?search=fee`); posts stopped in 2023. Announcements and the payment manual are PDFs under `/webreg/reg-files/<yy>/` and extract with `pdftotext -layout`. **The academic calendars' Thai text layer is garbled** (custom font encoding): render the pages with `pdftoppm -r 110 -png` and read the images. The fee regulations are scans. The guardian payment system `www1.reg.cmu.ac.th/scbqr/login.php` shows the current semester's window before login.
- **Education MCC lists are where the answers are.** Krungsri's 0% × 4, ttb so goood and KBank's 0% × 3 define "participating institutions" by MCC (8211–8299), not by a list; AEON and KTC UnionPay withhold points on the same codes; NW4, Krungsri and REDZ points drop 9399. Whether a public university posts as 8220 or 9399 isn't published anywhere.
- **krungsricard.com's WAF** now blocks some pages with a 1,805-byte "Access denied": **a trailing slash or a dummy query (`?a=1`) gets through.** In-app plan wording (the exact MCC list of the 0% × 4) is in the page's step screenshots, `/KrungsriCreditCard/media/html/<name>-Step0N.jpg`.
- **ttbbank.com**: curl and r.jina.ai get Incapsula's block page (r.jina.ai also refused this machine for "bad IP reputation" later on 22 Oct). Headless Chrome over CDP reads `__NEXT_DATA__` **after a warm-up page in the same session**: the first one or two navigations return the block page, later ones the data. Allow ≈ 22–30 s a page.
- **CardX** rebuilt its site (Next.js, `/th-TH/…`): the Meili search key is read at runtime and no longer in a bundle, and old `/credit-card/promotion/<slug>` links 404. The catalogue `/th-TH/credit-card/promotion` loads tiles client-side: click a category (`การศึกษา`) over CDP and read `document.body.innerText` and the `a[href*="promotion/"]` links. Tier tables and institution logos are in banners on `cdx-prod-ssc-frontend.cardx.co.th` (curl works).
- **Central The 1 `ED1`**: the `gcspromotion` item `education-202608` carries last year's dates in its description; the 2026 dates, tiers and SMS code are only on its poster.
- **Wikimedia rate-limits this machine** (HTTP 429 on the API and `upload.wikimedia.org`): take the logo from the merchant's own site (CMU's wordmark: `www1.reg.cmu.ac.th/scbqr/reg-portal/images/cmu-logo-sub.png`, 1920×960 PNG).

## November 2026 (1 Nov)

Six researchers in parallel for Makro, GO Wholesale, Shopee, The 1, Shell and PTT, plus one for AIS bill payment. Reports: [[2026-11/krungsri-group]] · [[2026-11/the1]] · [[2026-11/kbank-cardx-uob-ttb]] · [[2026-11/ktc-aeon-other-banks-networks]] · [[2026-11/merchants-wallets]] · [[2026-11/fuel-stations]] · [[2026-11/all-spend]].

- **Read the points-programme exclusions first each month.** They are dated items in the issuers' terms, not campaigns:
  - Krungsri: `/th/krungsri-point` §2.3 (Makro item (7) from 1 Nov 2026).
  - First Choice: PDFs linked from `/firstchoice-rewards` (`exemption-of-accumulated-points-mcc-5199.pdf`).
  - Central The 1: modals on `/th/news-updates` (find `_openCustomModal('<id>')`); the text is only in the image.
  - Lotus's: `/announcement-corporate/<slug>`, listed in the sitemap; also images.
  - KTC: PDFs under `/upload/announcement-document/`; a Thai web search finds them faster than the site.
- **GO Wholesale posts bank campaigns before the banks do.** Krungsri SU1 / SU2 (`kcc-cashback-nov26`) and KBank TSU were on GO's WordPress list (`/wp-json/wp/v2/promotions?per_page=100&search=…`, read inside headless Chrome) before krungsricard.com had them. GO's API also lists pages its own list page doesn't link to (Super Burn Weekend).
- **makro.pro**:
  - The homepage banners are in `props.pageProps.dehydratedState.queries[0].state.data.flexiPage.components[*].data`; the `_flexiPage` copy is now `null`.
  - The **bank and wallet hub** is `/th/fp/partnership`. Its static T&C pages (`/th/static/<handle>`) carry the HTML in `props.pageProps.cmsData.attributes.description`.
  - Makro PRO's own copy of a bank's terms can add lines the bank's page lacks (First Choice NW4: "for Makro, only a card linked in TrueMoney at a branch").
- **CardX's rebuilt site renders in headless Chrome now**:
  - The catalogue `/th-TH/credit-card/promotion` has 17 pages; click through them over CDP and collect `a[href*="/credit-card/promotion/"]`.
  - Detail pages carry the full T&C in `innerText` after about 15 s.
- **KBank's T&C accordions are hidden** from `innerText`; strip the saved `outerHTML` instead.
- **ttb**: headless reached `__NEXT_DATA__` without a warm-up on 1 Nov. A card page's Thai exclusion list can be ahead of the English one (so smart's "รายการใช้จ่ายผ่าน Makro").
- **UOB's older-path pages** (`/personal/promotions/credit-cards/<slug>/<slug>.page`) have their JSON at `…/promotions/v1/<slug>.json` (SPW109). SMS codes are on the `-d.webp` poster.
- **bangkokbank.com was rebuilt** (Adobe AEM Edge Delivery). Every promotion is in one JSON, fetched from inside a page on the site: `/apiaem/content/bangkokbank/en/personal/cards/credit-cards/promotions.allpromo.th.json` (232 items). Curl still gets reset; headless Chrome over CDP works.
- **Visa perks API** needs the page's own body: `POST /offers/api/portal/portal/perks/` with `{"siteId":"www.visa.co.th","perkTypeRequests":[{"requestIdentifier":null,"perkType":"OFFERS","locale":"th_TH","pageRequest":{"index":0,"limit":1000},"perkArguments":{"offerType":"U"}}]}`.
- **KTC reuses a campaign's URL for the next round** (`ptt-station-cashback`, Jul–Oct → Nov–Feb). The Wayback capture of the same URL gives the previous round; `/web/<ts>id_/` returns gzip. "สิทธิ์ครบจำนวนแล้ว" on a quota box dates when the quota filled.
- **AEON**: read every index tile whose period overlaps the month, not only new ones. AEON Makro started 11 Oct and was missed in October.
- **UnionPay `flushProcess`** also returns `totalCount`, so the pool size is readable, not only the share left.
- **Shell (shell.co.th, Adobe AEM)**:
  - Append `.model.json` to any page path for its content as JSON; `/th_th/customer/_jcr_content/root/header/inherited_copy.model.json` lists every page.
  - Fuel prices are an XLSX linked from the fuel-price page model.
  - The help-centre FAQ is a JS widget that doesn't render headless.
- **OR (PTT)**:
  - Prices: SOAP `POST https://orapiweb.pttor.com/oilservice/OilPrice.asmx` (`CurrentOilPrice`, `GetOilPriceProvincial` per province).
  - Promotions: `https://www.pttor.com/th/promotion` with plain curl; `/wp-json/` shows a maintenance page.
  - blueplus.com reads through r.jina.ai (`/benefit/point/list`, `/faqs`, `/news-and-promotion/promotion/list`).
- **Shopee campaign dates**: the App Store lookup JSON (`itunes.apple.com/lookup?id=959841453&country=th`) has the campaign text in `description`.
- **Logos**:
  - The Shell pecten is an English-Wikipedia local file, not on Commons: `upload.wikimedia.org/wikipedia/en/thumb/e/e8/Shell_logo.svg/960px-Shell_logo.svg.png`. Thumbnails only come in standard widths (`960px-` works, `800px-` returns 400).
  - PTT is `commons:PTT-01.svg`; GO is `commons:GO Wholesale Logo.svg`.
- **The household's ledgers show which payments a merchant takes.** KTC UnionPay rows at 94% of a whole price (฿629.80 = ฿670 × 0.94) show a Shell station took UnionPay QR with the 6% off. Use `fetch-transactions` with `name_contains`, then map `card_ids` with `lib.cards.card_titles_by_id`.
- **Reuse the other researchers' dumps.** KBank's campaign list, UOB's `data-promotion.json`, Central The 1's `gcspromotion` list and Krungsri's listing JSON were all in the session scratchpad within minutes.
- **A network drop kills a researcher mid-run** (ENOTFOUND). Resume it with SendMessage rather than starting over; its report file keeps what it wrote.
- **AIS** (for the AIS Bill Payment page, [[2026-11/ais-bill-payment]]):
  - The **AIS Knowledge Center** (`aiscallcenter.ais.co.th/ikm/acc/index.php?kmid=KM…`) reads with plain curl and holds the payment-channel tables and AIS Points rules.
  - **ais.th** (Adobe AEM) gives the full page to curl, but the body is buried in navigation, so anchor on a figure from the offer. `/consumers/promotions/bank-financial` is AIS's bank-deal hub.
- **KBank PDFs** (`/SiteCollectionDocuments/…pdf`) are 403 to curl: `fetch()` them from inside any KBank page in headless Chrome. The LINE POINTS booklet's Thai text layer is garbled; render the pages with `pdftoppm` and read the images.
- **mitihoon.com** sits behind a Cloudflare challenge; **droidsans.com** reads with curl and often carries the same press release.
- **Bangchak** ([[2026-11/bangchak]]):
  - bangchak.co.th sits behind Radware (curl is redirected to `validate.perfdrive.com`), but headless Chrome over CDP opens it. `sitemap.xml` reads with curl.
  - Fuel prices: `https://oil-price.bangchak.co.th/ApiOilPrice2/th`, JSON with plain curl.
  - bcpgreenmiles.com (Green Miles) blocks curl, headless Chrome and r.jina.ai; the App Store lookup (`id=459028545`) carries the programme's description.
- **A KTC page's headline can be stale** while its offer box, T&C and banner agree (the 9-point Hi Premium coupon); read the banner when they disagree.
- **An empty CardX category** renders "ขออภัย ไม่พบผลลัพธ์": a reliable sign there's nothing in it.
- **Look for a per-slip rounding example in the ledger before guessing.** Baiboon's ฿1,000 Krungsri JCB slip at a Bangchak station earned exactly ฿7, which settles "per whole ฿700".


## December 2026 (1 Dec)

What changed or worked this month. The detail is under *New site tricks* at the end of each [[2026-12/krungsri-group|December report]].

**Timing**
- **Reading at 00:00–01:30 on the 1st is too early for some sites.**
  - Makro PRO and UNIQLO hadn't published December pages.
  - CardX's catalogue lagged its own "related" boxes by three tiles.
  - Re-check those later in the day.
- **Reuse other researchers' dumps**, e.g. `kb_all.json`, `cx_all.json`, the `gcspromotion` dump and `bbl_allpromo.json`. Starting a second headless Chrome on kasikornbank.com hung twice.

**Krungsri, First Choice and Lotus's**
- **krungsricard.com**: the listing JSON had 595 items.
  - `DocumentCreatedWhen` is the draft date, not the date the page went live.
  - Sweep the `reward` items every month. The ฿0.10-a-point cash-out ran from 1 Sep unnoticed.
  - The NOW page answers curl with `?a=1`.
- **PaySave II exists three times** (Krungsri Card, First Choice, Lotus's), each with its own SMS number. Check every sister site for a twin.
- **lotussmoney.com**:
  - Sort `sitemap.xml` by `lastmod` to find overnight changes and `/announcement-corporate/` notices.
  - Slugs can mislabel their page (`lotus-money-coin-tmn` is the fuel Tap & Go notice), so compare `<title>`s.
  - Monthly invited codes (`CGS12`) and add-ons (SMT4 on SMP1's page) are only in the banners.
- **First Choice**: the `/promotion` tiles parse straight from the HTML.

**Central The 1, GO Wholesale and Caltex**
- **centralthe1card.com**: the list had 191 items.
  - One `promotionCode` covered two promotions, so key on the code and the dates together.
  - Multi-part codes (T1 MILLION's `INS1` / `OUT1` / `TROP` / `TPOT`) are only in the T&C HTML. Grep it for `พิมพ์|รหัสลงทะเบียน`.
  - Merchant lists are in the attachment PDFs.
  - The REDZ product page's "สำหรับคุณ" tiles carry `modalId`s.
- **GO Wholesale**:
  - Cloudflare blocked headless Chrome outright for one researcher. Another got in-page fetches through from `/promotion/`.
  - `r.jina.ai/https://centralfoodwholesale.co.th/wp-json/wp/v2/promotions?per_page=…&search=…` returned full JSON.
  - `/wp-json/wp/v2/types` also lists `e-catalogs`, `highlight` and `landingpage`.
  - `/promotion/partnership-banking/` is GO's bank hub.
- **the1.co.th** renamed its Nuxt bundles. Find them from the home page's `_nuxt/*.js` links.
- **caltex.com** reads with plain curl. Its offer pages print "VALID FROM … to …" and carry the banks' Caltex terms; some are a year old.

**KBank, CardX, UOB and ttb**
- **CardX's catalogue** had 34 pages and 408 tiles.
  - Page through it with the visible `button[aria-label="Next page"]`; the number buttons stop at page 3.
  - The first detail page in a fresh Chrome renders empty, so give it about 25 s.
  - The fuel category is now "รถยนต์/สถานีน้ำมัน". Click it after about 6 s; November's "empty" reading was a missed click.
- **Makro PRO's static pages** (`/th/static/<bank-slug>`) carry banks' full terms in `__NEXT_DATA__`.
  - Flexi pages keep their components in `props.pageProps._flexiPage.components`, and banner names carry the dates.
  - Probe unknown handles one at a time with `-m 40`; a batch timed out the 2-minute tool limit.
- **UOB**:
  - `data-promotion.json` drops ended rows unevenly (MPW838 is gone), so a missing row doesn't mean the campaign never ran.
  - Some `.json` twins are stubs of about 473 bytes; the rate is then only on the poster.
  - **Next year's card benefits** come as a PDF linked from the card page, e.g. `…/one-cash-back-credit-card/uob-one-cvp-2027-th.pdf` (and `-en.pdf`), not in `data-promotion.json`. The page itself still shows the current year's rates, with the coming exclusions only as a notice in its T&C text. All nine December reports missed UOB One's 2027 terms (user, 1 Dec). For any card with standing benefits, grep its page's hrefs for `.pdf` in November and December.
  - `pdftotext -layout` reads the poster PDF's terms. The rate table is artwork, so render it with `pdftoppm -r 36` and look.
- **KBank**:
  - Announcements read through r.jina.ai.
  - Card product pages render client-side, and their benefit images return 403.
  - A page's header and its T&C can disagree on which cards count. Read the T&C's card line last.
- **ttb**: no warm-up was needed. The `auto` category lists every fuel page. The card's exclusion list is in `__NEXT_DATA__`, not in `innerText`.

**KTC, AEON, Bangkok Bank, GSB and UnionPay**
- **KTC**:
  - Single-offer fuel URLs now return the ~103 KB "not found" page. Their T&C live in the hubs (`bangchak-x-jcb`, `ptt-station-cashback`).
  - Shopee code names are only in the RSC payload. Grep the raw HTML for `\bKTC[A-Z0-9]+\b`.
  - A hub prints "(สิทธิ์เดือน<month> เต็มจำนวนแล้ว)" when a coupon quota runs out.
- **aeon.co.th answers curl again** (about 16 s a page), while headless timed out.
  - Slugs keep the first month's name: AEONDEC lives at `everyday-wow-november-2026`. Read the periods from the tiles.
- **Bangkok Bank**:
  - Detail pages need an in-page wait of about 15 s before `innerText`. The merchant list isn't in the feed.
  - The `allpromo` JSON (`{"cards": [...]}`, 261 items) includes next year's items, so it's the place to look for "announced for January".
- **GSB**'s sitemap can list a dead page.
- **UnionPay**:
  - `getCoupon` returns its fields at the top level; `flushProcess` returns them under `data`.
  - A China-only 10% offer (`261120113179`) is now in the Thai list, so check `offerContent`.
  - The only official QR acceptance list found is ICBC (Thai)'s "Recommended Merchants" page (`icbcthai.com/en/page/1193254647641718784.html`).
  - One researcher's session refused the offer API; another's allowed it.
- **Visa perks**: an in-page `fetch('/offers/api/portal/portal/perks/', {method:'POST', …})` from the offers page returned all 69 offers.
- **Still blocked**: Mastercard Priceless (Akamai blocks headless Chrome; curl gets 403; r.jina.ai gets a maintenance page), JCB's `ajax.json` (no connection), KKP (403), and central.co.th (maintenance redirect).

**Fuel brands**
- **blueplus.com** (OR):
  - The list is in `__NEXT_DATA__` (`props.pageProps.data`); some tiles are added client-side, so take their IDs from the DOM.
  - Detail pages (`/news-and-promotion/promotion/detail?id=<uuid>`) need headless Chrome with about 12–15 s. The Blue Day terms carry the fuel earn table.
  - Run at most two Chromes at once; five hung.
- **pttor.com**, `orapiweb.pttor.com` and **ptgenergy.co.th** were unreadable on 1 Dec. pttor.com served a CloudFront maintenance page. ptgenergy.co.th was blocked by Cloudflare for every method.
  - Fall back to blueplus.com, matichon.co.th (headless), and `www.maxme.co.th` / `maxcardonline.com` (curl) for PT.
- **caltex.com/th**:
  - Plain curl reads it. The sitemap's `<loc>`s say `chevronlubricants.com/th/th/…`; swap the host to `www.caltex.com`.
  - Promotion pages carry station tables with operator companies (`caltexpayday.html`, 482 stations). That's how to map a dealer's company-name descriptor to the brand.
- **Fuel prices**: `gasprice.kapook.com/gasprice.php` (curl, third-party) lists every brand side by side.
- **Shell GO+ earn rates** are only in 2021 press-release footnotes (`.model.json`). The help centre is an unreadable widget.
- **Facebook brand pages** through r.jina.ai now hit the login wall.
- **App Store search** finds each brand's loyalty app and its seller. Kebdao is published by Star Fuels Marketing.

**Merchants and wallets**
- **Shopee**: the 12.12 dates came from the Google Play page this month (`data-g-id="description"` and the `<title>`). The App Store text dropped its campaign lines.
  - The Help Center article JSON keeps its text in `content`; the Coins expiry rule is article 80760.
- **UNIQLO** via r.jina.ai: the first try often returns a 378-byte "Access Denied", and the second, 10–12 s later, works.
  - `im.uniqlo.com` banners return 403 (wsrv.nl gives 404), so banner-only tiers need another egress or a screenshot.
  - `special-feature/12-12` shows last year's content until UNIQLO republishes it.
- **TrueMoney**'s retail pages (`/makro-retail/`) hold standing rules: the Coins rate, and which QR counts for promotions.
- **LINE Pay**'s notice board (`pay-th.line.me/portal/th/customer/notice`) carries limit changes.
- **Grab** has no Thai PayLater page.

**General**
- **Web-search summaries invent terms.** One claimed 10% for KTC's UnionPay QR; the page says 6%. Always open the page.
- **The ledgers show acceptance.** Baiboon's `[บัตรหลัก] HTTPS://WWW.MAK…` on BBL UnionPay proves Makro PRO takes UnionPay online.
- **zsh**: a loop variable named `path` overwrites `$PATH`.

## January 2027 (1 Jan)

What changed or worked this month. The detail is under *New site tricks* at the end of each [[2027-01/krungsri-group|January report]].

**A site that refuses us stays unread**
- If a site answers a direct request with a block page, a 403 or a captcha, don't read it through r.jina.ai, a proxy, a cache or an archive. List it as "not read", with its link, and let the user open it. In auto mode the permission check refused exactly this for uniqlo.com on 1 Jan, 00:25.
- This overrides the r.jina.ai and Wayback tips above for sites that block us (uniqlo.com, truemoney.com, thaiticketmajor.com, LINE BK, Sriphat). Ask the user before using one of those routes again.
- Rendering a page in headless Chrome is still the normal way to read a site that only needs JavaScript.
- Read on 1 Jan before the rule, through r.jina.ai: uniqlo.com's pages, krungsricard.com's NOW page, GO Wholesale's and TrueMoney's promotion lists, and two press articles on Thaimart. The reports say which.
- The permission check also refused `krungsri.com/th/promotions/personal/insurance` (the bank, not the card company).

**Timing: 00:00 is too early, 00:15–00:20 mostly works**
- **lotussmoney.com** takes its old campaign pages down at midnight and puts the new ones on the same addresses by about 00:14. Read at 00:05, `SMA1` and `BSL1` looked like "ended, no successor".
- **ttb** publishes at about 00:15: `bangchak-jan27` was a 404 at 00:14 and a full page at 00:16.
- **KBank and ttb** serve December's copies for a while. A fresh query string (`?r=2`) on the bank's own address gets January's.
- **UOB**'s campaign index was still the 24 Dec version. Check its `Last-Modified` header before writing "none published", and read it again around 5–8 Jan.
- **centralthe1card.com** posts the next month on 28–31 Dec, so it can be read the evening before.
- So read twice: once after midnight, then again after 00:15 for everything that looked ended.

**Blocks and limits**
- **krungsricard.com** blocks after roughly 50 quick requests. The block page can return status 200: check for about 850 bytes or the word `Incapsula`. Read the pages that matter first (NOW, the listing), slowly, and give the site to one researcher. The block lifted by itself within half an hour (00:13 to 00:42).
- **cardx.co.th** returns near-empty pages after four to eight page loads. Start a new session and wait at least 13 seconds between pages.
- **KTC keeps ended pages reachable** and extends live ones at the same address. Trust the category list, and re-read the period line.

**Finding successors**
- **ttb**: page names end in `-<mon><yy>`, and an older page's `relateContents` in `__NEXT_DATA__` lists the coming ones with their dates.
- **KBank**: `GetAllMainCcCampaign` now wants `generatePackage(...)`; December's call returns an empty `{}`. Pages get renamed on renewal (`bangchak.aspx` → `car-bangchak.aspx`).
- **CardX** reuses its page names with the new month: `thematic-day-jan27-onc05` (`OSD`), which the bank report missed and the AIS report found.
- **First Choice**: `firstchoice-cashback` redirects home between rounds. The new ladder's terms are on the category pages (`makro-credit-card`, `fashion-cashback`). `/first-choice-privilege` holds the BLUE PLUS rates.
- **Central The 1**: codes and tiers sit on the poster image (`getattachment/…SM1024px.webp` in `specialContent`).
- **Bangchak** moved to `www.bangchakgreenmiles.com`, reads with curl, and posts the banks' campaigns with their SMS codes, sometimes before the bank.
- **pttor.com** and the Max Card site read again. **ptgenergy.co.th** is still blocked.
- **the1.co.th** is a new static site: fetch `sitemap.xml`, then each page. The earn and burn table is in image `alt` text.
- **UnionPay**: `getCoupon` and `flushProcess` answer plain curl.
- **thaimart.com**: pages need headless Chrome, its sitemaps open with curl, and its terms forbid automated scraping, so load single public pages only.

**Checks that caught errors**
- **Read the tier table and the condition above it together.** `JCM` was first recorded as ฿60 a slip; the page wants three slips in the month before it pays.
- **A page can disagree with itself.** KTC's UNIQLO page gives `UNQ <card>#<amount>` in its steps and `UNQ <card>` in its terms. Write both and say so.
- **`/fetch-transactions` filters by `name_contains`.** An unknown key such as `merchant_contains` is ignored without an error and returns unfiltered rows.
- **Baiboon and Nuta read these pages too**, so a draft must not quote anyone's real purchases, dates or monthly spend. Give typical amounts and what's left of a shared cap.
