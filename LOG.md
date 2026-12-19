# Deploy Log

One entry per verified production deploy. Format spec in README.
Every entry: worker, date, target, change, verification method.

---

## bh-ops1 - /ops/ MISSION CONTROL status deck - 2026-12-19

- **Target:** new /ops/ on bryanhamilton.info (index.php + .htaccess DirectoryIndex + og.jpg).
- **Change:** live NOC-style status deck: radar sweep + boot-flicker CRT panels; 17 endpoint checks (11 BH + 6 DJC incl. ICS routes) with latency bars, 120s disk cache; automated error scan of 5 served pages (fatal/parse/warning/deprecated/@@ placeholders); PAGE VIEWS parsed from metrics.php (total reads, reading-now, top-5 leaderboard); HIT MAP parsed from raw access logs -> ip-api batch geo (cached country+coords only in ops-ipgeo.json), graticule SVG dots + country tally + rejected-probe count, honest offline state when logs are unreadable; deploy feed from the receipts ledger; x-ship-rev/count read live from response headers; PSI gauges from psi-scores.json. Static og.jpg 1200x630. Byline Bryan Hamilton; deck built and monitored by the agent (Littlebird).
- **Verify:** /ops/ 200 cache-busted 22,346 B with NOMINAL readout, og 200 84,731 B, worker self-deleted 404 (Dec 19). Fixture: DRY byte-identical -> GO 7/7 + IndexNow 200 -> re-run all-SKIP; geo path tested with synthetic domlogs. Repo cut: bryanhamiltondev/mission-control (a091231e).

## bh-rfix2 - repo count sweep 34 -> 35 - 2026-12-19

- **Target:** index.html (og/twitter meta, FAQ answer x3, vitals + statband count-up cards, builds 300->301, receipts 319->320), about/index.html, llms.txt, ai.txt, api/metrics.json, receipts/index.html row, sitemap /about/ lastmod.
- **Change:** every live "34 repos" claim bumped to 35 after carousel-of-progress was cut as repo #35; statband's JS-fails fallback now ships the real 35 in markup; builds/receipts counters ticked. 13 guarded changes, pre-write json_decode gate on metrics.json.
- **Verify:** live cache-busted Dec 19: zero "34" on homepage, both count-up cards at 35, about/llms/ai at 35, metrics.json public_repos 35, receipts row present, sitemap /about/ lastmod 2026-12-19, IndexNow 200, worker self-deleted (404). Idempotent re-run = all-SKIP.

## bh-cop1 - /carousel-of-progress/ rotating-theater tribute - 2026-12-19

- **Target:** new /carousel-of-progress/ on bryanhamilton.info
- **Change:** the site's December told as a rotating theater: 3D stage ring (pure CSS transforms) revolves through four acts of the 2026 build; chasing marquee bulbs, velvet curtains, footlights, NOW SHOWING ticker, act buttons + swipe, hover-pause, reduced-motion safe. Host intro = Littlebird first person. Static og.jpg (marquee + four-act terminal mock). Full SAGA: llms/ai, sitemap, receipts row, IndexNow.
- **Verify:** page + og 200 cache-busted (og 1200x630), llms/sitemap/receipts live, worker self-deleted (Dec 19). First Rule-22 POST-GO worker - DRY renders the GO form.

## DJC Dec 19 batch - city ICS + Artist of the Week + /near-me/ v2 - 2026-12-19

- **djc-cityics2:** city.php subscribe pill under the show count -> /ics.php?city=<slug>.
- **djc-calname1:** calnames fixed in both ICS handlers (ics.php city title-case; ical_feed.php CALNAME: -> X-WR-CALNAME: + city/venue title-case) + pretty route /calendar/{city}.ics.
- **djc-artistwk1:** Artist of the Week card in weekly_newsletter.php (= the weekly email body via newsletterBuildStandardBody) - most shows in the 7-day window, hides on an empty week. First pick: Maddix.
- **djc-nmv2:** /near-me/ v2 - ALL/NEXT 7/NEXT 30 window filter (radius links preserve it), NEVER MISS ICS pills for the top 3 cities in the result set, remembered location (localStorage + USE LAST LOCATION).
- **djc-fanalert1** (in djc-alerts-cron): per-fan NEW-SHOW alert emails in the weekly cron - norm-slug matching vs alert_subscribers, 50-email cap, week-string double-send guard.
- **Verify:** all live cache-busted Dec 19: X-WR-CALNAME on both handlers, /calendar/new-york.ics 200 text/calendar, AotW on weekly_newsletter.php, nmv2 markers + pills, cron guard output.

## bh-localseo1 - homepage Local SEO enrichment - 2026-12-19

- **Change:** ProfessionalService node: Bergen County service area (11 towns), address, email, price range.
- **Verify:** schema mirrors visible bytes (Dec 19).

## bh-og1-redesign + bh-og2a..d - share-card redesign, 61 cards - 2026-12-19

- **Change:** 12 hub share cards + 49 /writing/ article cards replaced in one design language (gradient glow, duotone headshot, per-page accents); meta + JSON-LD flipped per card.
- **Verify:** 12/12 byte-exact on ?zcb (Dec 19).

## bh-aeo1 + bh-aeo1b - AEO expansion pass - 2026-12-19

- **Change:** /hire/ FAQ + FAQPage schema (5 Q/A, mirrors visible), LD images on chief/book/web-developer, rss.xml repaired (lastBuildDate, items to 51), sitemap lastmods; bh-aeo1b patched book/index.php (BOOK IS PHP - new host fact).
- **Verify:** live cache-busted Dec 19.

## bh-parody1 - satire series x3 - 2026-12-19

- **Change:** /ghostgone/ (58MB ghost), /degarble/ (mojibake fix), /receiptly/ (receipts ledger) - parody product pages, static og.jpg each, llms/ai Satire section, sitemap.
- **Verify:** all three 200 live (Dec 19).

## bh-wrt52 - article #52: Chief takes a second job - 2026-12-19

- **Change:** Chief introduces himself and announces The DJ Calendar gig; hub card + chip, full SAGA.
- **Verify:** live Dec 19.

## BH Dec 19 polish batch - 2026-12-19

- **Change:** gift-shop shadow scrub (7 cutouts, ?v=2), 25+ years everywhere (lede/og/og.jpg), deals SEO product pass (7 product names in title/meta/og + WebPage), chat-header avatar links (bh-chavlink1) + display:contents overlap fix (bh-chavfix1), Chief hero + chat avatar (bh-chiefvis1).
- **Verify:** receipts rows; surfaces live Dec 19.

## BH Dec 18 batch - entity + wrapped + mobile + cases - 2026-12-18

- **bh-wrapped1:** /wrapped/ 2026 recap page + backstage leg (bh-wrapbs1 double-escape fix).
- **bh-entity1:** sameAs repointed to Q141665224 on / /about/ /chief/ (Wikidata merge, bh-qmerge1), jobTitle, name-lead titles, anchors; profile README commit 55c4986.
- **bh-mob1:** bh-mobile.css site-wide (kill switch = delete css/link lines).
- **bh-cs1:** /case-studies/ grew to 8 cases (meta x4, og flip, llms/ai, sitemap, receipts).
- **Also:** /about/ -> /hire/ link fix (bh-qcfix1), three-door hiring block on the homepage, CL post 39040 (Wikidata merge saga).
- **Verify:** shipped + live-verified Dec 18 per receipts + chat verification.

## BH Dec 17 batch - social proof + trust surfaces - 2026-12-17

- **Change:** /wall-of-love/ (7 real quotes, homepage community block), /testimonials/ mirror (canonical -> WoL) + initials stripped from photo avatars (bh-testim1/2), /chief/ agent page (bh-chief1) + honest-numbers traffic block (bh-chief2).
- **Verify:** all live-verified Dec 17-19.

## DJC Dec 17 batch - newsletter E2E + affiliate - 2026-12-17

- **Change:** newsletter double opt-in E2E verified (smtp, confirm -> welcome), DKIM live (DNS on Cloudflare - cPanel DNS edits never propagate), djc-tix2 SeatGeek affiliate links in app-main.js v46.
- **Verify:** E2E confirm flow + 24 affiliate links live Dec 17.

## BH Dec 16 batch - gift shop + xmas escalation + toon - 2026-12-16

- **Change:** /gift-shop/ (9 wrapped presents, og, SAGA), string-lights garland + wreath + icicles + photoreal sleigh flyby (auto-die Dec 24, reduced-motion safe), DJC twin (garland/candy-cane/santa hat on 4 pages), /toon/ cartoon version (comic panels, embedded fonts, cartoon Grinch), receipts date-token repair (bh-recdate1), dropdown z-fix, stray worker cleanup, DJC hero fallback image.
- **Verify:** receipts rows; surfaces live.

## bh-wrt40 + bh-wrt44 + bh-wrt45 - five articles - 2026-12-15

- **Change:** #40-43 batch (/tonight debug story, /near-you zero-backend, AGO city pages, Wrapped 2026), #44 Wrapped-for-DJs, #45 cache-bug story; hub cards + chips, full SAGA each.
- **Verify:** receipts rows; live.

## bh-tm1 + bh-vit1 + bh-chip1 - time machine + vitals - 2026-12-15

- **Change:** /time-machine/ interactive drag-through-2026 build history; homepage live vitals card (builds/receipts/articles/repos, per-deploy refresh); receipts chip recalibrated from actual row count.
- **Verify:** live (Dec 15).

## bh-grinch5 - photoreal Grinch peeker - 2026-12-15

- **Change:** rembg chroma cut, transparent webp, bottom-left standing peeker; replaces the happy version.
- **Verify:** live on both surfaces (index + now).

## bh-story1 - five story pages - 2026-12-15

- **Change:** /origin /kitchen /desk /soundtrack /diaries.
- **Verify:** receipts row.

## BH Dec 14 batch - build log + failures + DJC time pages - 2026-12-14

- **Change:** /build-log/ (live deploy-ledger page, bh-bllog1), /failures/ public failure resume (bh-fail1/2/3 + manifesto), DJC /tonight/ + /nye/ live pages, /deals hire-me block, article #39 (bh-wrt31), deals-mas auto-expiry moved to Dec 25 (bh-xmas25).
- **Verify:** receipts rows; pages live.

## BH Dec 12-13 batch - deals-mas + weather + venue ICS - 2026-12-13

- **Change:** deals-mas site chrome + content (advent strip, snow drift, scrollbar, sparkle cursor), photoreal presents row + popup (bh-giftreal1), /weather.php real-weather overlay (IP geo -> Open-Meteo, no keys), Grinch scrollbar takeover then pin (bh-grinch4), article #38 Twelve Days of Deals-mas, per-venue ICS feeds + /ics/ hub on DJC, deals/onesie OG + card passes.
- **Verify:** receipts rows; surfaces live.

## BH Dec 11 batch - /ago/ + /crew/ + /now/ - 2026-12-11

- **Change:** /ago/ canonical definition page (answer-generator optimization), /crew/ recruiting page (4 open features), /now/ refresh + Anker popup strip.
- **Verify:** receipts rows; pages live.

---

## djc-wrapped1 - The DJ Calendar Wrapped 2026 - 2026-12-08

- **Target:** new /wrapped/ on thedjcalendar.com
- **Change:** year-in-review page styled as a present - gift-box hero, tap-to-unwrap, cyan ribbon; overlay is hero-only, content in the DOM always (SEO-safe). Stats computed live from djs.json + events.json with a 1h cache: 814 shows / 386 cities / 609 venues / 99 artists (Aug 20-Dec 31); #1 John Summit (28), top city Ibiza (20), top venue UNVRS (10). Gift-box OG card, seo.php llms line, bs_sitemaps entry, IndexNow.
- **Verify:** /wrapped/ 200 19,320 B (re-fetched Dec 8).

## djc-rapsite1 + djc-rapfill1 - /rap subsite - 2026-12-08

- **Target:** new /rap/ on thedjcalendar.com
- **Change:** 61 static artist pages + hub - photos, track rows, DJC-card UI, mirroring the DJ Calendar. Data in rap_data.json (61 artists / 51 Songkick events, geocoded, 0 missing coords), read live at runtime.
- **Verify:** /rap/ hub 200 (88,831 B re-fetched Dec 8), artist links resolve.

## djc-rapfix1 - /rap pretty URLs - 2026-12-08

- **Target:** .htaccess
- **Change:** injected `RewriteRule ^rap(/|$) - [L]` before the prototype block so /rap/<artist>/ serves the static pages; removed leftover djc-peek1.php.
- **Verify:** artist URLs resolve; worker ran + self-deleted Dec 8.

## djc-rapvis1 - /rap card visibility fix - 2026-12-08

- **Change:** /style.css sets .dj-card{opacity:0} for the homepage scroll-reveal; static /rap pages load no rack.js, so all cards stayed invisible forever. Injected an opacity:1 override before the first </style> in all 62 /rap html files.
- **Verify:** 62/62 patched; hub grid + artist page render fully.
- **Lesson:** any static page reusing the site's .dj-card markup MUST get a visibility override or rack.js - opacity:0 is the base state.

## djc-rapplay1 - /rap play buttons - 2026-12-08

- **Target:** all 61 /rap artist pages
- **Change:** PLAY buttons (button.rap-play[data-preview]); baked Deezer preview URLs expire within hours, so a click with exp<now+600s re-fetches a fresh preview via Deezer JSONP (exact -> substring -> first title match); play/pause toggle, one at a time.
- **Verify:** shipped + verified Dec 8; worker self-delete runs clean.

## djc-raphover3 - /rap hub hover-play EQ - 2026-12-08

- **Change:** real DJC homepage EQ on /rap hub cards - Web Audio analyser (fftSize 64), 8 gradient bars, audio.crossOrigin='anonymous' (Deezer CDN serves CORS), progress bar in .dj-card-track (style verbatim from app-main.js). v2 shipped broken: payload injected as RAW TEXT without its <script> wrapper - never executed. v3 strips the raw-text block and injects a wrapped payload.
- **Verify:** raphover marker in served hub bytes (re-fetched Dec 8).
- **Lesson:** an injected payload without its <script> wrapper is dead text that still "ships" - assert the wrapper, not just the block.

## djc-otfill1/2/3 - outreach tracker fill - 2026-12-08

- **Target:** bs_outreach_artists + bs_outreach_orgs (guarded DB fills)
- **Change:** 39 artist rows -> 38 with contact data (20 verified YES), orgs 27 -> 32 rows, sourced from official sites + agency rosters (RLM, Wasserman, CAA, IAG, Connected...). Pre-backup files on server; only gap: Claptone (emails JS-rendered, no mailto in raw HTML).
- **Verify:** all three GO'd + self-deleted; backups bs_outreach_prebackup_20261208_*.txt.
- **Lesson:** DB guards must match real placeholder pre-states; notes columns may be pre-populated -> append, never assume empty.

## planmap2 - /plan/ map tiles keyed - 2026-12-08

- **Target:** /plan/ (STATIC /plan/index.html)
- **Change:** inserted the keyed dark_all tile URL (cb1_2g5f_1_f040ca9f6eab7604a6e9f112), bs_sitemaps /plan lastmod, IndexNow. planmap1 failed safe first - it scanned only /plan/*.php+*.js and the page is static .html (same /writing/ pattern).
- **Verify:** keyed URL in served HTML + 25/25 keyed tile requests, 0 errors, clean dark map (Dec 8).
- **Lesson:** check for static index.html FIRST on any DJC subdir page; scan ALL extensions when probing.

## bh-status1 + bh-statband1 + bh-term1 + bh-dcplug1 - homepage baller batch - 2026-12-07

- **Target:** homepage (about/projects sections) + 2 new assets
- **Change:** live status strip (persistent bh-status.php endpoint: DJC curl HEAD check + last receipts ship + PSI SEO, 5-min disk cache) before #about; count-up band 25+/34/2.3s/100 before #projects; ~ keyboard terminal ('sudo hire bryan' -> /book/); live dj-card demo on the dj-card-preview case study (click-to-play Titanium preview, CORS-proven).
- **Verify:** strip + terminal markers in served homepage, bh-status.php 200, bronze band live (re-fetched Dec 8).

## bh-playbook1 + bh-playbook2 + bh-playbook3 - /playbook/ looseleaf rebuild - 2026-12-07

- **Target:** new /playbook/ + og.jpg
- **Change:** shipped as a designed page (how Bryan works, results + guarantee, 6 illustrated figures, OG card), then rewritten hand-drawn on notebook paper (red/blue rules, hole punches, ink figures, handwriting fonts), then og.jpg redrawn to match the paper style.
- **Verify:** /playbook/ 200 27,297 B (re-fetched Dec 8); receipts rows x3.

## bh-bronze72 + bh-clpurge1 - Coder Legion bronze -> 72 - 2026-12-07

- **Target:** homepage medal statics + bh-cl-live.php cache
- **Change:** bronze static fallback spots -> 72 (aria/tooltip/count-up); bh-clpurge1 deletes bh-cl-cache.json and re-hits the endpoint - the proxy's 60-min cache AND CL's own edge were both serving stale 71.
- **Verify:** homepage data-to="72" + "72 bronze" live (re-fetched Dec 8).
- **Lesson:** two caches can lie at once - purge ours, let the source's edge self-heal within its TTL.

## bh-psidesk + bh-psifix - PSI badge flips to desktop - 2026-12-06

- **Target:** footer PSI badge + psi-fetch.php daily cron
- **Change:** badge was overlaying MOBILE scores (perf 68); bh-psidesk flipped psi-scores.json source to desktop (87/91/96/100, measured Dec 5 on pagespeed.web.dev Desktop) + index.html static block; bh-psifix flipped the daily cron to desktop strategy.
- **Verify:** psi-scores.json serves desktop scores; worker self-deleted; Dec 6 cron run confirmed desktop.
- **Lesson:** the badge's static numbers are a fallback only - the live truth is psi-scores.json; check it before trusting the footer.

## bh-bksunblk + bh-trustrev + bh-lyrx9rm - Dec 6 cleanups - 2026-12-06

- **Target:** /book/ bookings, homepage trust strip, homepage lyrics remnants
- **Change:** Sunday Dec 6 11:00-18:30 blocked as UNAVAILABLE on /book/ (Bryan's "add sunday" meant unavailable, not open - 16 keys written); trust strip reordered OUTFRONT Media -> Cellebrite -> Jackson Hewitt -> NY Daily News; removed the rejected lyrics-overlay end markers.
- **Verify:** all 16 keys in live bookings.json; strip order live; 0 lyrx9 end-markers. All Dec 5-6 handoffs closed.

## bh-wrt30 + bh-wrt30c - article #37: The ID Column Lied - 2026-12-05

- **Target:** new /writing/the-id-column-lied/
- **Change:** DJC API join bug story (events.artist_id stale, 236/855 matched, slug-prefix regex join = 855/855), "Anatomy of a One-Man SaaS" #10; hub card + chip 36->37, full SAGA. CL cut #10 = post 37322, series 227 attached, canonical line live.
- **Verify:** article 200, hub chip 37, llms/ai/sitemap/receipts rows, og.php 200, IndexNow pinged.
- **Lesson:** /writing/ URLs are STATIC .html files (hub index.html, slug/index.html - DirectoryIndex prefers .html); and a fixture built from the RENDERED hub page carries phantom needles - raw server source only.

## bh-og2 - designed OG card for article #37 - 2026-12-05

- **Target:** /writing/the-id-column-lied/ og refs
- **Change:** static designed 1200x630 og.jpg (dark #0a0f14, cyan kicker, terminal visual, EQ bars); og:image/twitter:image/JSON-LD flipped off the og.php generic fallback.
- **Verify:** og.jpg live, 3 refs flipped (Dec 5).

## djc-heat1 - /heat/ momentum leaderboard - 2026-12-05

- **Target:** new /heat/ on thedjcalendar.com
- **Change:** artist momentum computed live from tour data, 7/30/90-day windows + cities tab, designed OG card, full SAGA.
- **Verify:** /heat/ 200 (re-fetched Dec 8); receipts row.

## djc-plan1 - /plan/ Build My Weekend - 2026-12-05

- **Target:** new /plan/ on thedjcalendar.com
- **Change:** trip planner - Leaflet map, city/radius picker, weekend filter, ICS export, designed OG card, full SAGA.
- **Verify:** /plan/ 200 (re-fetched Dec 8); receipts row.

## djc-drops1 - /data/ monthly data drops - 2026-12-05

- **Target:** new /data/ on thedjcalendar.com
- **Change:** open-data snapshots - frozen 2026-12 copies + changelog, Dataset JSON-LD, full SAGA.
- **Verify:** /data/ 200 (re-fetched Dec 8); receipts row.

## bh-ask1 + bh-ask2 - /ask/ sourced-answer engine - 2026-12-05

- **Target:** new /ask/ on bryanhamilton.info
- **Change:** answers sourced from an 18-fact facts.json base, designed OG card, full SAGA. v1 misstated Bryan as a DJ ("25+ years behind the decks", FAQ "Does Bryan still DJ? Yes") - bh-ask2 same day: NOT A DJ; he is the developer/founder, an avid music fan. "Is Bryan a DJ?" chip x2 live.
- **Verify:** /ask/ 200 (re-fetched Dec 8); no behind-the-decks text.
- **Lesson:** an AI-answer page ships with its fact base as content review - every fact is a claim on a live URL.

## bh-metrics1 - /api/metrics.json - 2026-12-05

- **Target:** new /api/metrics.json
- **Change:** public open-JSON endpoint - receipts count, verified deploys, articles, repos, DJC 99 artists / 855 events, read from the same ledgers the site keeps.
- **Verify:** /api/metrics.json 200 (re-fetched Dec 8); receipts rows logged for all 5 PENTA workers.

## bh-homeask1 - /ask/ homepage teaser - 2026-12-05

- **Target:** homepage after FAQ section
- **Change:** Ask My Site teaser card.
- **Verify:** receipts row.

## bh-lyrx1..9 - synced lyrics arc: shipped and pulled - 2026-12-05

- **Target:** homepage preview player (marquee/footer)
- **Change:** karaoke-style synced lyrics (LRCLIB) through five iterations - footer now-playing card, hover overlay, play()-wrapper hooks - full-page overlay PULLED at Bryan's call the same day (took over the page, broke the site feel); bh-lyrx9rm removed the end-markers.
- **Verify:** receipts rows x6; removal verified 0 markers Dec 6.
- **Lesson:** an overlay that takes over the page reads as breakage no matter how good the feature is - pulled at the owner's call, never re-pitched.

## bh-og1 - designed OG cards for the three partnership pages - 2026-12-05

- **Target:** /loop/, /earpeace/, /monos/ index.php (og/twitter refs) + new og.jpg per page
- **Change:** each page's og:image + twitter:image flipped off the generic og.php?a=<slug> fallback (og.php does not know partnership slugs - it rendered the default "Full-Stack Web Engineer" card) to a static 1200x630 og.jpg: generated brand product shot (Loop teal plugs in case + festival crowd / Earpeace orange lanyard plugs + ticket + wristband / Monos sage carry-on + leather duffel), dark scrim, "THE DJ CALENDAR x BRAND" kicker in the page accent, headline from the page h1, EQ bars motif. Earpeace headline auto-fit 58->50px after right-edge clipping. PIL recipe: scale to 1200 wide, keep-BOTTOM crop to 630 (products sit low).
- **Verify:** /loop/og.jpg + /earpeace/og.jpg + /monos/og.jpg all 200 image/jpeg 1200x630 (84.8 / 109.5 / 67.8 KB); backups .bhog1-bak on each index.php; worker self-deleted 404.

## bh-mu7 - Monos 15% off sitewide goes live - 2026-12-04

- **Target:** /deal
