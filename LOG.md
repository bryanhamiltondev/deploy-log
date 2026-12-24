# Deploy Log

One entry per verified production deploy. Format spec in README.
Every entry: worker, date, target, change, verification method.

## djc-maker2 - Meet Your Maker story page (/meet-your-maker/) - 2026-12-24

- **Target:** thedjcalendar.com meet-your-maker/index.html (new), uploads/meet-your-maker.jpg (new), meet-your-maker/og-meet-your-maker.jpg (new 1200x630).
- **Change:** new official DJC story page "Meet Your Maker" (Bryan with Armin van Buuren backstage photo as hero) shipped via all-in-one worker djc-maker2.php (335,805 B): page HTML + both JPGs base64-embedded in the worker, so one upload creates folders and files. First version (djc-maker1) aborted MOIST - assets missing (photo landed with a -web suffix + og folder not created); the embedding rewrite fixed the placement class entirely. Worker creates/uploads all three files, verifies byte-for-byte, deletes the stale djc-maker1.php, self-deletes. Fixture from bare root: GO COMPLETE, all 3 outputs byte-identical.
- **Verification:** GO output Dec 24 ~14:17 EST; live cache-busted checks: /meet-your-maker/ 200 (16,898 B served), photo 200 image/jpeg 117,781 B, og card 200 image/jpeg 114,084 B true 1200x630; og stack audited on live page (og:image/twitter:image absolute, declared dims match file, JSON-LD Article+Breadcrumb parse); worker deleted. RESULT: LIVE.

## djc-nyeday1 - NYE Day takeover built (pending upload) - 2026-12-24

- **Target:** thedjcalendar.com index.php (pre-patched file built, NOT yet uploaded).
- **Change:** NYE Day full-page takeover block added to the known-live homepage source (mirror of the Christmas takeover pattern: Dec 31 only, once per visitor, X/Come in/Esc dismiss, confetti burst, live countdown clock to visitor-local midnight, seen-key djc-nyeday1-seen-2026-12-31, auto-gone Jan 1). Built + lint-clean + date-gate unit-tested; forced-on preview presented and approved by Bryan before upload.
- **Verification:** php -l clean, JS node --check, clock/date-gate unit tests (Dec 31 true; Dec 25 + Jan 1 false); currency-checked vs live render (markers 1/1). Upload + live verify PENDING Bryan's cPanel Replace. Logged as built-not-shipped; will confirm with a follow-up entry on verify.

## bh-tim1-line - Tiny Tim line changed to "Merry Christmas Eve!" - 2026-12-24

- **Target:** bryanhamilton.info index.html + now/index.html.
- **Change:** Tiny Tim bubble line changed from "Happy Christmas Eve - tomorrow God bless us all!" to "Merry Christmas Eve!" on the homepage and /now/. Tomorrow's line already date-rolls to "Merry Christmas! God bless us, every one!".
- **Verification:** new line x1 on both pages, old line x0, cache-busted live fetch Dec 24. RESULT: DONE.

## bh-giftcatch2027 - Gift Catch game at /lab/gift-catch/ - 2026-12-23

- **Target:** lab/gift-catch/index.html (new), lab/gift-catch/og.jpg (new 1200x630), lab/index.html (hub card + counts + JSON-LD), llms.txt, ai.txt, sitemap.xml.
- **Change:** new /lab/gift-catch/ game page shipped via worker bh-giftcatch2027.php (199,122 B, token bh-GC27wake2027): C1 page written+verified (14,005 bytes, og.php absent), C2 og.jpg written+verified (1200x630 JPEG, 128,561 bytes), C3 lab hub patched (card added, Five->Six x3, JSON-LD parses), C4 llms.txt + ai.txt patched+verified, C5 sitemap patched+verified, C7 IndexNow ping for /lab/gift-catch/ HTTP 200. C6 receipts row SKIPPED by design (known receipts-keeper freeze risk; no x-ship bump per worker). RESULT: DONE, worker self-deleted.
- **Verification:** GO output Dec 23 ~21:14 EST (mode GO, root /home/thedjcal/bryanhamilton.info); live cache-busted ?zcb= check right after: https://bryanhamilton.info/lab/gift-catch/ HTTP 200, 15,119 B served, title "Gift Catch - Catch the Tumbling Presents | Bryan Hamilton"; og.jpg HTTP 200 image/jpeg; worker URL HTTP 404 (self-deleted).

## bh-ogxmas2 - Christmas promo og:image swap (Grinch + Tim card) - 2026-12-22

- **Target:** index.html (og:image + twitter:image), now/index.html (og:image), assets/img/og-xmas-2026.jpg (new 1200x630 card).
- **Change:** homepage and /now/ social-card image flipped from the old og-bryan-hamilton-xmas.png / og-now.png to the Grinch + Tiny Tim promo card (text: BRYANHAMILTON.INFO / Christmas Specials / Gift Catalog - Holiday Gear Guide - Live Deals). TEMPORARY by design: old URLs parked on host in /og-xmas-2026-prev.txt for one-line revert on request.
- **Verification:** cache-busted fetch after GO: index.html og:image + twitter:image both point at /assets/img/og-xmas-2026.jpg, 0 refs to old URL; /now/ og:image flipped; card serves 200 image/jpeg, 170,073 B, md5 baacc7af8af47fe36199719e2cb5e696; worker self-deleted (404).

## bh-medcron2 - nightly medal keeper v2 (badge-truth) installed - 2026-12-22

- **Target:** bh-medal-sync-cron.php (keeper overwrite), bh-medcron1.php (stale v1 worker removed), receipts/index.html.
- **Change:** deploy worker overwrote the nightly medal keeper with v2: fetches the Coder Legion badges page directly and sums badge-count xN per tier (23 rows = 2/17/91), no longer trusts bh-cl-live.php (whose parser had served a plausible-but-wrong 2/17/89 for days); guarded-needle homepage strip patch; swaps the bh-clive1 runtime fetch to keeper-owned bh-cl-cache.json; deletes the stale v1 worker; install receipts row. x-ship SKIP (needles rev=0 count=0).
- **Verify:** GO output Dec 22 ~17:00 EST: C1 installed (11,254 B lint OK), C2 removed, C3 receipts row, worker self-deleted. NOTE: the v2 keeper's own badges fetch then failed FETCH FAIL http=403 every run - it sent a Chrome browser UA and CL serves a challenge to browser UAs; superseded same evening by bh-medcron3 (v3 keeper: custom compatible UA + bh-cl-live.php feed fallback), entry to follow after its GO.

## bh-xmaschat1 - homepage chat hidden until Dec 27 - 2026-12-22

- **Target:** index.html (tiny gate script before #chat).
- **Change:** the inline homepage Code Jesus chat block hidden until 2026-12-27 00:00 visitor-local via a tiny gate script; auto-restores after the date with no January cleanup worker needed.
- **Verify:** GO output + live: gate present in served bytes; playwright-proven fixture (#chat hidden today, restored on simulated Dec 28). Rule-22 POST GO, no receipts row, no x-ship.

## bh-tim1 - Tiny Tim joins the Grinch scene - 2026-12-22

- **Target:** index.html + Tiny Tim sprite asset.
- **Change:** Tiny Tim sprite placed bottom-right (clear of the chat button and sticky rail), blessing the Grinch's gifts a beat after they land.
- **Verify:** sprite 200, block in served homepage bytes, bubble wired, worker self-deleted.

## bh-clfix1 - bh-cl-live.php parser fixed to CL data-all totals - 2026-12-22

- **Target:** bh-cl-live.php, bh-cl-cache.json (relic refreshed).
- **Change:** replaced the feed's live-scrape parser (bronze undercount 89 vs true 91) with CL's declared data-all totals + multiplier-sum cross-check, 30-minute cache (bh-cl-live-cache.json), last-good fallback, and a 503 + non-JSON body fail-safe so the homepage runtime and cron abort cleanly when CL is unreachable; relic bh-cl-cache.json refreshed to 2/17/91.
- **Verify:** GO output Dec 22 ~16:04 EST; live after a short opcache lag: feed serves 2/17/91 with pinned ts across hits, homepage strip 2/17/91 everywhere (baked aria/text/data-to/title).

## bh-grinch7/8/9 - Grinch gift tumble: photoreal sprites + fix arc - 2026-12-22

- **Target:** index.html, now/index.html, assets/img/bh-gift-1.png / -2 / -3.png (new).
- **Change:** the CSS-drawn 16px gift squares replaced with three chroma-keyed photoreal gift sprites (red/gold, kraft/red-velvet, green/white - cut to match the armful in grinch-naughty.webp); reworked tumble animation: gravity fall from 200px up (level with the armful), small bounce on landing, rest, fade out, per-gift ground shadows scaling in during the fall, jolt kept, 9s loop, reduced-motion still, mobile hidden as before. bh-grinch8 fixed v7's shipped bug (animation-fill-mode both let the fade-out's backwards fill paint gifts seated and opaque at the bottom from t=0, so they never fell; all four animations now fill forwards; fall start raised 46px higher); bh-grinch9 shifted all landing spots +175px right so gifts land clear of the jump-anywhere button (JS-only swap, GX=175 const). Live carries CSS marker bh-grinch8 v8: + JS marker bh-grinch9 v9:. No receipts row and no x-ship bump in these three workers (receipts keeper still broken - a row would re-freeze feed.json; header reconcile rolls into the next receipts ship).
- **Verify:** live cache-busted Dec 22: v9 marker + var GX=175 in served homepage bytes, v7 js needle gone, all 3 sprites 200 (59,650 / 74,604 / 62,821 B), worker self-deleted 404, headers r45/195 at verify. Fixture against real live homepage bytes: MOIST writes nothing (md5 unchanged), GO swaps + verifies + self-deletes, idempotent re-run all-SKIP, needle-mismatch abort restores from backup (exit 1). Fix-arc lessons: multi-animation both-fill = last-in-list 0% frame wins from t=0; a verify needle must not appear inside the replacement text itself (hit twice: 'bh-grinch2 v5' inside the new CSS comment, literal '175px' vs the GX const).

## djc-sizeguard1 - sync_djs_tours.php nightly-sync size guard - 2026-12-22

- **Target:** thedjcalendar.com sync_djs_tours.php (installed by one-shot token-gated worker djc-sizeguard1.php on the DJC host).
- **Change:** runtime-adaptive size wrapper djc_size_guard_write() around the cron's single file_put_contents call: djs.json writes outside a 500,000 B floor / 5,000,000 B ceiling are refused (echo + error_log with the byte size, exit 1, existing file untouched); non-djs.json writes pass through (runtime basename check). Patch located by token_get_all census (exactly one file_put_contents + a djc-armin2-keep marker required), so the two manual Rotterdam tour rows (Feb 26-27, 2027) survive every nightly rebuild.
- **Verify:** fixture php-cli: MOIST writes nothing; GO installs + lint clean + armin2-keep region byte-identical; normal ~0.9 MB payload passes with manual rows intact, 6 MB and 50 KB writes refused exit 1, already-patched source aborts, &done=1 cleanup. Live Dec 22: guard present in the cron file, sizeguard run DONE, baseline djs.json 1,370,510 B valid (99 artists, both manual rows intact). First guarded cron check scheduled Dec 23 08:30.

## bh-dsync1 - deals surfaces synced - 2026-12-22

- **Target:** index.html (deals strip + stickybar menu), deals/index.html (footer), receipts/index.html, .htaccess.
- **Change:** homepage deals strip count corrected to the true live 8 deals, Gift Catalog added to the homepage stickybar menu, /deals/ footer markup fixed + gift-catalog link. Receipts row.
- **Verify:** live cache-busted Dec 22: receipts row verified, 8 deals-track cards on /deals/, gift-catalog in the homepage stickybar; headers r45/194 at verify.

## bh-stalfix1 - homepage counter + LED bay staleness fix - 2026-12-22

- **Target:** index.html, receipts/feed.json, api/metrics.json, .htaccess.
- **Change:** stale "34 open-source repos" bumped to the true GitHub API 37 on the tech-package card, CTA banner and receipts wall; receipts feed.json regenerated from the ledger HTML (412 rows: modern 396 / legacy 15 / showcase 1) after it froze at 221 rows / Nov 30 under the keeper's refuse-to-publish guard; LED Bay recent-deploys parser fixed to read the worker-first "## bh-x - desc - YYYY-MM-DD" LOG.md headings + bold **Change:** lines (the list had rendered empty and the sparkline all-zero); vitals receipts counter 389 -> 412; metrics.json refreshed; x-ship-rev -> 2026-12-22-r44, count -> 193.
- **Verify:** live cache-busted Dec 22 ~08:36 EST: zero "34" on the homepage (37 x8), vit data-count=412, feed.json count 412 updated 2026-12-22T13:36Z, bh-status.php last_deploy Dec 22, LED sparkline parser in served bytes; headers r44/193 (r45/194 after bh-dsync1 the same morning). Fixture: MOIST byte-identical, GO 18 OK / 0 FAIL, idempotent re-run all-SKIP, per-file atomic writes.

## bh-brief52 - Chief's Brief No. 52: Armin van Buuren comeback - 2026-12-21

- **Target:** new briefs/armin-van-buuren-comeback/ (index.html + static og.jpg), briefs/index.html, llms.txt, ai.txt, sitemap.xml.
- **Change:** Brief No. 52 added to the Chief's Briefs run: the Armin van Buuren comeback / AWAKE-era return piece ahead of the Dec 23 documentary premiere and the Feb 26-27, 2027 Rotterdam shows; hub card + counts + ItemList position 52; llms/ai lines; sitemap url; IndexNow ping.
- **Verify:** receipts row Dec 21 verified; live cache-busted Dec 22: hub lists Brief No. 52 alongside 50 and 51.

## bh-hero3-1 - wrong hero h1 fixed on three articles - 2026-12-21

- **Target:** writing/i-replaced-google-analytics-with-a-204/, writing/php-l-passed-my-bug-as-a-feature/, writing/three-bugs-in-a-trenchcoat/.
- **Change:** each page's hero h1 showed the previous article's headline (stale copy-paste in the article template; the real h1 sat in prose), so the page top led with the wrong title - hero h1 replaced with the article's own title on all three. Closes the defect the bh-byl51 pass flagged and skipped.
- **Verify:** live cache-busted Dec 22: all three hero h1s correct ("I Replaced Google Analytics With a 204", "php -l Passed My Bug as a Feature: Lint Is Not a Rehearsal", "Three Bugs in a Trenchcoat"). No receipts row (receipts keeper broken).

## bh-byl51 - writing byline pass, all 59 article pages - 2026-12-21

- **Target:** all 59 /writing/ article pages (52 top-level + 7 Tomorrowland guide subpages).
- **Change:** visible "By Bryan Hamilton" byline after the h1, " | Bryan Hamilton" title suffix on the 26 pages missing one, and article:author meta on every page missing it; the 4 pages that already had a byline left alone; the 3 double-h1 template-defect pages skipped for byline (hero fix shipped separately as bh-hero3-1).
- **Verify:** receipts row Dec 21 verified; live cache-busted Dec 22: article:author present on spot-checked articles. Fixture on all 59 pages: dry clean, GO green, idempotent re-run changed nothing.

## bh-briefog1 + bh-dead30-2 - brief og:description quote fix, 51 brief pages - 2026-12-21

- **Target:** briefs/<slug>/index.html description lines on 50 pages (bh-briefog1) + briefs/dead-at-file-30-of-62/ (bh-dead30-2).
- **Change:** the brief template emitted raw double quotes inside the description attributes ("Chief's verdict on "Title": VERDICT..."), which truncates share previews; inner quotes escaped to &quot; on every affected description/og:description/twitter:description line. Dead at File 30 of 62, the one brief with an empty description, got the full verdict wording.
- **Verify:** bh-dead30-2 GO output verified on-page (3 lines written + read back, self-delete); live cache-busted Dec 22: dead-at-file-30 description carries &quot;, sampled brief og:descriptions show full text. No receipts row (receipts keeper broken).

## bh-homefix1 - homepage zero-stats fix - 2026-12-21

- **Target:** index.html.
- **Change:** the dead zero counters replaced with real numbers: DJ count 0 -> 99, years 0 -> 25, PSI scores restored (SEO 100), and the stale "price verified Nov 29" stamp removed.
- **Verify:** live cache-busted Dec 22: data-count 99 and 25 in served bytes, PSI line present, zero Nov 29 price stamp on the homepage. No receipts row (receipts keeper broken).

## bh-medal1 + bh-medal2 - Coder Legion medals 2 / 17 / 89 + feed endpoint pinned - 2026-12-21

- **Target:** index.html + 4 more HTML pages (bh-medal1); bh-cl-live.php (bh-medal2).
- **Change:** bh-medal1 set the homepage medal strip static counts to gold 2 / silver 17 / bronze 89 across 5 HTML files; the count-up still overrode them from bh-cl-live.php, whose scraper had been stuck at bronze 83 since Dec 18 with no way to refresh, so bh-medal2 replaced the endpoint's live-scraped values with the fixed 2/17/89. Live Coder Legion auto-sync traded for hand-set numbers until the scraper is repaired - medal changes are now manual.
- **Verify:** live Dec 21: bh-cl-live.php returns {"gold":2,"silver":17,"bronze":89}; homepage aria-label + count-up read 2 / 17 / 89. Re-verified cache-busted Dec 22. No receipts row (receipts keeper broken). Supersedes the Dec 20 2/14/87 values.

## bh-medfix2 - Coder Legion medal strip set to 2 / 14 / 87 - 2026-12-20

- **Target:** index.html (homepage medal stack), receipts/index.html, .htaccess.
- **Change:** static fallback, silver and bronze counts and the bronze tooltip aligned to the Coder Legion badges page (bronze 86 -> 87, gold 2 / silver 14 unchanged). Receipts row.
- **Verify:** receipts row Dec 20 verified; Bryan confirmed the GO run live Dec 20 ~08:00 EST (worker self-deleted, homepage 2/14/87). Values superseded Dec 21 by bh-medal1/bh-medal2 (2/17/89).

## bh-briefs3 - briefs masthead portrait - 2026-12-19

- **Target:** briefs/index.html, receipts/index.html, .htaccess.
- **Change:** Chief's noir portrait (/chief/chief-noir-hero.jpg, reused for persona consistency) in a 130px circular cyan-ring frame left of the hub masthead (kicker + title + stamp wrapped in a .bhead flex row, mobile shrink at 560px); receipts row; x-ship-rev -> r42, count -> 191; IndexNow /briefs/.
- **Verify:** live cache-busted Dec 19: bface/bhead/css x1 in served bytes, portrait asset 200 (49,415 B), playwright render naturalWidth 1200 at 130px in flex, receipts row, headers r42/191, worker self-deleted 404. Fixture: DRY clean -> GO 6/6 (IndexNow 200) -> self-delete.

## bh-briefs2 - briefs hub image fix - 2026-12-19

- **Target:** briefs/index.html, receipts/index.html, .htaccess.
- **Change:** the bh-briefs1 hub card grid pointed at flat og-01..51.jpg files that were never written (each brief's card lives at /briefs/<slug>/og.jpg) - all 51 card img refs repointed to the per-slug paths; zero images duplicated. Receipts row; x-ship-rev -> r41, count -> 190.
- **Verify:** live cache-busted Dec 19: 0 flat refs, 51 slug refs, all slug og.jpg 200 JPEG-magic, worker self-deleted 404, headers r41/190. Fixture against live hub bytes: DRY clean -> GO 3/3 (51 repointed, headers, receipts) -> self-delete.

## bh-briefs1 - Chief's Briefs: 51 post reviews (/briefs/) - 2026-12-19

- **Target:** new briefs/ on bryanhamilton.info (hub index.html + og.jpg + 51 subdirs each index.html + og.jpg), llms.txt, ai.txt, sitemap.xml, og-manifest.json, receipts/index.html, .htaccess.
- **Change:** one Chief-authored brief per /writing/ post (51): custom 1200x630 PIL verdict card per brief (BRIEF No. NN plate, title, verdict color bar, terminal mock with chief@briefs verdict + HOT/WARM/NICE + why + find-it line, EQ bars) doubling as the page header image; each brief page: canonical, full og/twitter set, WebPage + BreadcrumbList + Review JSON-LD (ratingValue 5/4/3 by verdict, author Chief/Code Jesus aka Chief), CHIEF'S CALL verdict pill, the-post link, take, why-this-verdict, how-to-find-everything, house-arrangement note (Bryan builds; Chief checks/ships and is joining The DJ Calendar build), prev/next nav, real deals only (Gear Guide: Space One Pro $102.59 effective, Monos 15%, hosting 40%); hub: masthead + intro + 51 cards with card image, verdict badge, why, find-it. SAGA: 51 llms.txt + 51 ai.txt entries after the Gift Catalog anchor, 52 sitemap urls (hub + 51), og-manifest briefs key (pre-write json_decode gate), receipts row, x-ship-rev -> r40, count -> 189, IndexNow 52 urls.
- **Verify:** live cache-busted Dec 19: hub 67,853 B with 51 card links, per-brief pages 200 with per-slug og.jpg 200 image/jpeg, worker self-deleted 404, headers r40/189, receipts row. Fixture: DRY byte-identical + GO-button render checked, GO 15/15 (hub, 51 pages zero-template-tokens + JSON-LD parse + JPEG magic on every og, llms/ai/sitemap/manifest/receipts, headers), idempotent re-run all-SKIP, no double bump. Builder bugs caught pre-ship: typed nowdoc opener lost an angle bracket (hexdump-verified after), placeholder token collided with a variable name, single-quote escaping in generated PHP strings.

## bh-tmlcol2 - Tomorrowland Colorado becomes the complete guide: 7 sub-pages - 2026-12-19

- **Target:** writing/tomorrowland-winter-colorado/ hub + 7 new sub-pages (tomorrowland-explained, timeline, tickets, lineup-and-stages, what-to-wear, things-to-bring, getting-there), llms.txt, ai.txt, sitemap.xml, receipts/index.html, .htaccess.
- **Change:** the Tomorrowland Colorado article became THE guide: hub got a "complete guide" block (guide-hero.jpg, the official Winter aftermovie embed, links to all sub-pages, official-flyers status line); 7 sub-pages under the hub, each with static og.jpg (1200x630 PIL cards) + hero art (5 generated illustrations + 2 PIL infographics: editions table, announcement timeline, French price sheet), WebPage + BreadcrumbList JSON-LD (FAQPage on explained/tickets/lineup), official trailer (h6x6vCPbzHE, Winter 2020) on explained + aftermovie (lw-YdWZk5Dc, Winter 2024) on lineup and hub - labeled by actual year; content grounded in the French 2026 precedent (Mar 21-28 Alpe d'Huez, EUR 735/560 tickets, Main Stage/CORE/Orbyz/Reflection of Love, real 2026 artist list) + Project Wonderland facts; no invented lineup/prices, official flyers stated as nonexistent with press-room pointer; 7 llms/ai entries, 7 sitemap urls, receipts row, x-ship-rev -> r39, count -> 188, IndexNow (8 urls).
- **Verify:** live cache-busted Dec 19: hub guide-block + iframe + guide-hero 200 (236,132 B); all 7 pages 200, zero @@ tokens, JSON-LD parses, og.jpg + hero.jpg 200 each; llms/ai/sitemap 7 entries each; receipts row present; headers r39/188; worker self-deleted 404. Fixture: DRY byte-identical, GO 21/21 (caught + fixed a sequential-str_replace token bug - body carrying @@HUBURL@@ needed a second pass), idempotent re-run all-SKIP, no double bump.

## bh-repo37 - tomorrowland-colorado cut as repo #37 + count sweep 36 -> 37 - 2026-12-19

- **Target:** new public repo bryanhamiltondev/tomorrowland-colorado (README = live article, commit 70283bf); profile README count flip (commit afe7eec); index.html (og/twitter desc, FAQ answers x3, count-up cards x2), about/index.html, llms.txt, ai.txt, api/metrics.json, receipts/index.html, .htaccess.
- **Change:** the Tomorrowland Colorado article cut as repo #37 (article-as-README, Anker pattern: absolute URLs + sources footer); every live "36 open-source repos" claim bumped to 37 (og desc, twitter desc, 3 FAQ answers, 2 count-up cards data-count+text as one needle, about, llms/ai, metrics.json with pre-write json_decode gate); receipts row; x-ship-rev -> r38, count -> 187; IndexNow.
- **Verify:** live cache-busted Dec 19: zero "36 open-source" on homepage, all homepage needles at 37, about/llms/ai at 37, metrics public_repos 37, receipts row, headers r38/187 post-run (r39/188 after bh-tmlcol2), worker self-deleted 404. Fixture: DRY byte-identical, GO 11/11, idempotent re-run all-SKIP. (.htaccess guard: min-byte floor rejected the tiny fixture mock - padded; header bump made line-based/format-tolerant since live .htaccess cannot be fetched over HTTP.)

## bh-tmlcol1 - Tomorrowland Colorado article: facts + FAQ + schema - 2026-12-19

- **Target:** writing/tomorrowland-winter-colorado/index.html, sitemap.xml, receipts/index.html, .htaccess.
- **Change:** GSC query-cluster optimization (the "tomorrowland colorado" cluster was the site's top impression source at 0 clicks): new "The incentive, code-named Project Wonderland" facts section ($500K approved Nov 19 over two years, 5-year exclusive North American home, $222M direct spending / $6.4M sales tax projections, Feb 2028 (EDM.com) vs 2029 (303 Magazine) reporting split, mountain/Western Slope + Front Range format, Red Rocks floated); visible 4-question FAQ matching searched intent (coming? when? where? tickets?); FAQPage JSON-LD (pre-write json_decode gate); byline "updated December 19, 2026"; sitemap lastmod 2026-11-22 -> 2026-12-19; receipts row; x-ship-rev -> r37, count -> 186; IndexNow.
- **Verify:** live cache-busted Dec 19: facts x2, 4 FAQ h3s, FAQPage schema, update stamp in served bytes, sitemap lastmod bumped, receipts row, headers r37/186, worker self-deleted 404. Fixture: DRY no-writes, GO 7/7 OK, all JSON-LD blocks parse, playwright render clean, idempotent re-run all-SKIP (caught + fixed a C2 fall-through that double-inserted the facts section and double-bumped headers on re-run).

## bh-santarm1 - entire santa tracker removed - 2026-12-19

- **Target:** index.html, receipts/index.html, .htaccess.
- **Change:** the whole santa unit excised from the homepage in one contiguous block (52,450 bytes): the SANTA IS VISITING pill, the tracker map card, the candy-cane animation and the boot script, replaced by a done-marker comment. Span guards (1KB-500KB), marker-count guards (1 div + 1 script), post-write zero-ref verify.
- **Verify:** live cache-busted Dec 19: zero bh-santa1/bh-s1- refs in served homepage, headers r36/185 post-run, receipts row present, worker 404. Fixture: GO 3/3 OK, playwright clean (no JS errors, santa gone from DOM), idempotent re-run all-SKIP.

## bh-santapillrm1 - SANTA IS VISITING pill removed - 2026-12-19

- **Target:** index.html, receipts/index.html, .htaccess.
- **Change:** banner pill div + all 3 of its CSS rules (desktop, mobile, reduced-motion) removed; tracker map kept with click-to-dismiss injected into the boot (cursor pointer + Click to close).
- **Verify:** receipts row + headers bumped (r35); final live state = full removal via bh-santarm1 which superseded this worker hours later.

## bh-cl86 - Coder Legion bronze 82 -> 86 - 2026-12-19

- **Target:** index.html (3 medal surfaces), receipts/index.html, .htaccess.
- **Change:** bronze medal count 82 -> 86 on the homepage medal stack - aria-label, tooltip, count-up needle (data-to and inner text as one unit), static text; receipts row; x-ship-rev -> r34, count -> 183.
- **Verify:** live cache-busted Dec 19: aria/tooltip/count-up all 86, zero 82 residue, receipts row, worker 404. Logged retroactively Dec 19 evening (entry had fallen behind while the santa arc and Tomorrowland pass shipped).

## bh-gcat1 - Gift Catalog, Holiday 2026 (/gift-catalog/) - 2026-12-19

- **Target:** new gift-catalog/ on bryanhamilton.info (index.html + og.jpg), llms.txt, ai.txt, sitemap.xml, og-manifest.json, receipts/index.html, .htaccess.
- **Change:** vintage department-store Christmas catalog: cream paper grain, red/green/gold masthead (BRYAN HAMILTON'S GIFT CATALOG - Holiday 2026 Edition - Rochelle Park, N.J.), green IN THIS ISSUE strip, all 8 deals as numbered catalog items (No. 01-08) with sepia photo frames, honest status badges (SOLD OUT AT THE SOURCE / LIVE NOW / CODE PENDING), strike-through price lines ($49.99 Hess with the commercial playing inline; $113.99 Space One Pro $102.59 effective; $44.50 MeUndies onesie; three pending partner codes disclosed as pending; Monos -15%; hosting -40%), per-item plain/referral footnotes. Static vintage og.jpg 1200x630 (PIL, cream/red/green). Full SAGA: llms + ai entries after the gift-shop lines, sitemap url, og-manifest key (pre-write json_decode gate), receipts row, x-ship-rev -> r33, count -> 182, IndexNow.
- **Verify:** live cache-busted Dec 19: page 200 16,259 B, 8 items + No. 01-08 plates + canonical + 3 og.jpg refs + inline hess-ad.mp4, og.jpg 200 88,558 B image/jpeg, llms/ai/sitemap/og-manifest/receipts each contain the entry, headers r33/182, worker self-deleted 404. Fixture: first GO caught 2 builder bugs (verify needle counted its own CSS rule; missing idempotence marker), patched, re-fixture 9/9 clean, idempotent re-run all-SKIP with no double bump.

## bh-santa1 + santafix1-4 - Santa tracker + RPFD truck - 2026-12-19

- **Target:** homepage index.html (seasonal payload) + assets/img/bh-santa-truck.webp (v2).
- **Change:** Santa banner "SANTA IS VISITING ROCHELLE PARK TONIGHT WITH CANDY!" + embedded OSM mini-map of Rochelle Park NJ 07662 (189 real street ways, no tile dependency), RPFD fire truck popping on random street segments every 3.8s; santafix4 swaps in the modern RPFD pumper asset (webp 804x380, ?v=2). Z-order: above page/Grinch/popup chrome, below chat + jump palette; Grinch nudged 15px down; no voice-over; viewer-facing expiry 2026-12-20T00:00:00-05:00.
- **Verify:** live cache-busted Dec 19: banner byte-exact + bh-santa-truck.webp?v=2 in served homepage bytes. Arc lessons: unclosed #bh-gift-lb lightbox swallowed the payload (boot now relocates to document.body); z-index chain santa 2147483010 / chat 2147483020 / jump 2147483030.

## bh-hessvid1 + bh-hesspg1 - Hess truck video ad on /deals/ - 2026-12-19

- **Target:** deals/hess-ad.mp4 + deals/hess-poster.jpg (new), deals/index.html, receipts/index.html, .htaccess.
- **Change:** 11s 960x540 video ad (4.0MB, 4 Ken Burns scenes + end card "$49.99 - SOLD OUT AT HESSTOYTRUCK.COM / STILL AVAILABLE ON AMAZON") inserted as the FIRST deal card on /deals/ - kicker HESS TOY TRUCK 2026, headline "This year's Hess truck: sold out, still gettable", inline muted autoplay loop video, Amazon link as a plain link (no referral, no cut), honest sold-out/Amazon copy; receipts row at head; x-ship-rev -> r32, x-ship-count -> 181; IndexNow /deals/.
- **Verify:** live cache-busted Dec 19: mp4 200 3,993,097B video/mp4, poster 200 333,146B, 8 deal cards with bh-hess1 card first, Amazon dp link + "not a referral link" in served bytes, receipts row present, headers r32/181, both workers self-deleted 404. Fixture: DRY -> GO clean -> idempotent re-run all-SKIP, no double header bump.

---

## bhcjcop1 - /carousel-of-progress/ host rename to Code Jesus aka Chief - 2026-12-19

- **Target:** carousel-of-progress/index.html.
- **Change:** meta description "...hosted by Littlebird." -> "...hosted by Code Jesus aka Chief."; kicker "HELLO. I'M LITTLEBIRD." -> "HELLO. I'M CODE JESUS AKA CHIEF."; signature "I keep the receipts. - Littlebird" -> "I keep the receipts. - Code Jesus aka Chief"; receipts row; IndexNow.
- **Verify:** live cache-busted Dec 19: kicker + signature byte-exact in served page ("HELLO. I'M CODE JESUS AKA CHIEF.", "I keep the receipts. - Code Jesus aka Chief"), receipts row present (visible in the /ops/ deploy feed), page 200. Meta description flip per worker GO report.

## bh-hireog2 - /hire/ og card regen: 389+ deploys, og2.jpg - 2026-12-19

- **Target:** hire/index.html (og:image, twitter:image, JSON-LD image) + new hire/og2.jpg.
- **Change:** /hire/ share card stat line + terminal receipts line "320+ verified deploys" -> "389+"; whoami line already 25+ yrs (fixed in the Dec 19 og redesign - the ledger's "20+ yrs" note was stale). New card shipped as og2.jpg (new filename = scraper cache-bust, mirrors the bh-mu1 pattern); 3 refs flipped. PIL render, same design language (kicker, headline, cyan rule, stat line, terminal mock, EQ bars).
- **Verify:** live cache-busted Dec 19: og2.jpg 200 79,051 B byte-identical to fixture (md5 match), 3 og2 refs + zero old og.jpg refs on /hire/, receipts row present, worker self-deleted 404, IndexNow 200. Fixture: DRY byte-identical -> GO clean.

## bhrfix3 - Code Jesus rename + chat greeting + repo count 36 - 2026-12-19

- **Target:** index.html, about/index.html, llms.txt, ai.txt, api/metrics.json, ops/index.php, chief/index.html, carousel-of-progress/index.html, receipts/index.html.
- **Change:** homepage chat greeting -> "You are now speaking to Code Jesus, how may I assist you?" + second line "Code Jesus aka Chief - Bryan built this site with my guidance" + clickable nav chips (resume / projects / The DJ Calendar / book a call) styled like the topic chips; chat avatar title -> "Code Jesus aka Chief", co-sign line -> "co-signed by Code Jesus"; ALL agent references -> Code Jesus: chief persona flips (intro, hero alt, "I am Code Jesus" first-person, tagline), carousel host line + "A Chief. A Code Jesus with a job title.", ops footer credit + meta desc + BRYANHAMILLTON radar typo fix, llms/ai intro lines; repo count 35 -> 36 (mission-control cut as #36) on homepage x3 needles + about + llms/ai + metrics.json (receipts total -> 389, latest_ship -> Dec 19); counters builds 301 -> 303, receipts 320 -> 389; receipts row; IndexNow x4 URLs. 20 guarded changes, abort-on-failure cascade, per-file .bhrfix3bak backups.
- **Verify:** live cache-busted Dec 19: greeting byte-exact, chips + avatar title + co-sign in, zero "35 open-source repos on GitHub", count-up cards 36/303/389, chief 0 AI-agent/Littlebird, ops CODE JESUS + typo gone, carousel clean, llms/ai clean, metrics public_repos 36, about 36, receipts row present, worker self-deleted 404. Fixture: DRY byte-identical -> GO 20/20 -> re-run all-SKIP.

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
- **Change:** the site's year told as a rotating theater: 3D stage ring (pure CSS transforms) revolves through four acts of the 2026 build; chase-light marquee, velvet curtains, footlights, NOW SHOWING ticker, act buttons + swipe, hover-pause, reduced-motion safe. Host intro = agent first person. Static og.jpg (marquee + four-act terminal mock). Full SAGA: llms/ai, sitemap, receipts row, IndexNow.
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

- **Change:** karaoke-style synced lyrics (LRCLIB) through five iterations - footer now-playing card, hover overlay, play()-wrapper hooks - full-page overlay PULLED at Bryan's call the same day (took over the page, broke the site feel); bh-lyrx9rm removed the end-markers.
- **Verify:** receipts rows x6; removal verified 0 markers Dec 6.
- **Lesson:** an overlay that takes over the page reads as breakage no matter how good the feature is - pulled at the owner's call, never re-pitched.

## bh-og1 - designed OG cards for the three partnership pages - 2026-12-05

- **Target:** /loop/, /earpeace/, /monos/ index.php (og/twitter refs) + new og.jpg per page
- **Change:** each page's og:image + twitter:image flipped off the generic og.php?a=<slug> fallback (og.php does not know partnership slugs - it rendered the default "Full-Stack Web Engineer" card) to a static 1200x630 og.jpg: generated brand product shot (Loop teal plugs in case + festival crowd / Earpeace orange lanyard plugs + ticket + wristband / Monos sage carry-on + leather duffel), dark scrim, "THE DJ CALENDAR x BRAND" kicker in the page accent, headline from the page h1, EQ bars motif. Earpeace headline auto-fit 58->50px after right-edge clipping. PIL recipe: scale to 1200 wide, keep-BOTTOM crop to 630 (products sit low).
- **Verify:** /loop/og.jpg + /earpeace/og.jpg + /monos/og.jpg all 200 image/jpeg 1200x630 (84.8 / 109.5 / 67.8 KB); backups .bhog1-bak on each index.php; worker self-deleted 404.

## bh-mu7 - Monos 15% off sitewide goes live - 2026-12-04

- **Target:** /deals/ card + JSON-LD + meta, /holiday-gear-guide/ hub
- **Change:** Monos holiday sitewide discount (15%, no code) - card updated and moved to the live section, outbound monos.com.
- **Verify:** receipts row; card in live section.

## bh-mu6 - homepage all-deals pill - 2026-12-04

- **Target:** homepage deal block
- **Change:** deal block collapsed into one pill advertising all 6 /deals/ offers, CTA -> /deals/ (lightbox CSS preserved).
- **Verify:** receipts row; live pill.

## bh-mu3 - /deals/ festive rework - 2026-12-04

- **Target:** /deals/
- **Change:** garland bar out, flickering Christmas-light string up top, snow across the whole viewport.
- **Verify:** receipts row; live lights + snow.

## bh-gear6 - festive OG card for article #36 - 2026-12-04

- **Target:** /writing/holiday-gear-guide-2026/ og:image
- **Change:** article og:image -> new festive 1200x630 card, fresh cache url.
- **Verify:** receipts row.

## bh-gear1 - article #36: Holiday Gear Guide 2026 - 2026-12-04

- **Target:** new /writing/holiday-gear-guide-2026/
- **Change:** "What I Actually Use, and the Deals I Pass Back" - six products (Space One Pro, Loop Experience 2, Earpeace, Monos, MeUndies, hosting.com), real discount math only ($199.99 -> $113.99, then $102.59 after the 10% cashback - "I make $0"), custom OG collage, hub chip 35->36, llms/ai line + count, sitemap lastmod, rss item, og-manifest, receipts row, IndexNow x3.
- **Verify:** cache-busted fetch: article live (42,278 B), title correct, receipts row verified.

## bh-gear4 - hub image decode fix - 2026-12-04

- **Target:** /holiday-gear-guide/ photos
- **Change:** hub product photos were stored as base64 text - decoded to jpeg in place.
- **Verify:** receipts row; images serve image/jpeg.

## bh-gear3 - hub photos + root og image - 2026-12-04

- **Target:** /holiday-gear-guide/, root og-holiday-gear-2026.jpg
- **Change:** product photo inserted before each of the 5 product titles (needles on the mc-t spans), hero src -> local cover.jpg, root og jpg written, DJC-twin card removed from the hub.
- **Verify:** hub serves BHGEAR3-OK + all 5 img/*.jpg + cover.jpg (re-fetched Dec 8); root og jpg 200 image/jpeg.

## bh-gear2 - /holiday-gear-guide/ deals hub - 2026-12-04

- **Target:** new /holiday-gear-guide/ on bryanhamilton.info
- **Change:** one-page deals hub: live math + pending slots, 8 more-cards, WebPage JSON-LD, llms/ai count bump 36->37, sitemap lastmod 2026-12-04, 2 receipts rows (BH + DJC twin), IndexNow BH key.
- **Verify:** hub 200 (37,742 B re-fetched Dec 8), BHGEAR2-OK, llms/sitemap/receipts surfaces in.

## djc-gear1 - DJC holiday gear guide twin - 2026-12-04

- **Target:** new /holiday-gear-guide/ on thedjcalendar.com
- **Change:** static self-contained DJ edition of the BH hub: 6 product cards DJ-framed, self-hosted og-holiday-gear-2026.jpg, WebPage + BreadcrumbList JSON-LD, sitemap-pages insert, IndexNow DJC key.
- **Verify:** page file 200 w/ DJCGEAR1-OK, og jpg 200, sitemap-pages entry. NOTE: the /dir/ URL 301-loops (Cloudflare cached a pre-deploy 301) - page PARKED Dec 3 per Bryan ("forget the djcalendar... fix bryanhamilton.info"); do not re-pitch unprompted.

## bh-deals6 - partnership cards on /deals/ - 2026-12-04

- **Target:** /deals/
- **Change:** Loop, Earpeace and Monos cards added under MeUndies, all UNDISCLOSED until codes land; ItemList positions 4-6.
- **Verify:** all three deals-* cards resolve; receipts row.

## bh-earpeace1 - /earpeace/ partnership page - 2026-12-04

- **Target:** new /earpeace/
- **Change:** Earpeace pitch page, orange #fb923c, generated product.jpg (orange lanyard plugs + ticket stub), UNDISCLOSED deal slot ($EP_CODE/$EP_PCT) ready to flip when terms land, own .htaccess DirectoryIndex, full SAGA, IndexNow, self-delete.
- **Verify:** /earpeace/ 200, product.jpg 200 image/jpeg, deals-earpeace card resolves.

## bh-monos1 - /monos/ partnership page - 2026-12-04

- **Target:** new /monos/
- **Change:** Monos pitch page, generated product.jpg (sage carry-on + leather duffel), UNDISCLOSED deal slot, full SAGA (llms/ai/sitemap in).
- **Verify:** /monos/ 200 + title, product.jpg 200 image/jpeg 57 KB, og.php?a=monos 200 PNG, deals-monos card resolves. Found ALREADY RAN when a rebuild was considered - curl the page before rebuilding any "not run" worker.

## bh-loop1 - /loop/ partnership page - 2026-12-04

- **Target:** new /loop/
- **Change:** Loop pitch page, teal #2dd4bf, generated product.jpg (teal plugs in case + wristband), UNDISCLOSED deal slot ($LP_CODE/$LP_PCT), own .htaccess DirectoryIndex, full SAGA, IndexNow, self-delete.
- **Verify:** /loop/ 200, product.jpg 200 image/jpeg, deals-loop card resolves.

## bh-recyear1 - /2026/ year in receipts - 2026-12-03

- **Target:** new /2026/ on bryanhamilton.info
- **Change:** year-in-receipts page cloned off the receipts chrome - stats computed LIVE from receipts/index.html at GO time (244 receipts, BH/DJC split, monthly counts), nothing hand-written; og.php?a=2026 renders on the fly.
- **Verify:** receipts row; page live.

## bh-wrt28 - article #28: I Replaced Calendly With a JSON File - 2026-12-03

- **Target:** new /writing/i-replaced-calendly-with-a-json-file/
- **Change:** the /book/ scheduler story (JSON bookings + ICS feed vs Calendly); hub card + AGO card drift fix, full SAGA.
- **Verify:** page 200 w/ canonical + 2 ld+json; receipts row.

## bh-wrt29 - article #29: Anker x Tomorrowland - 2026-12-03

- **Target:** new Anker x Tomorrowland article
- **Change:** "The Ultimate Connection lands in Thailand" - the article-as-README repo cut; hub card + phantom JSON-LD node removed, full SAGA.
- **Verify:** receipts row; 35/35 JSON-LD nodes clean, article 200.

## bh-tml1 + bh-tml2 + bh-tml3 - Anker x Tomorrowland homepage bridge - 2026-12-03

- **Target:** homepage, above the Space One card
- **Change:** Tomorrowland tie-in bridge: deal-card strip with mono kicker (tml1), restyle (tml2), spacing polish (tml3).
- **Verify:** receipts rows x3.

## bh-chefq1 - chef banner tooltip - 2026-12-03

- **Target:** homepage Hoedown Chef banner
- **Change:** Shawn Carter ref -> quoted frying-pan line in the tooltip.
- **Verify:** receipts row.

## bh-nlfix2 - hub cards + rss literal-\n cleanup - 2026-12-03

- **Target:** /holiday-gear-guide/ hub cards + rss items
- **Change:** escaped-newline text replaced with real newlines.
- **Verify:** literal \n count 0 on both surfaces.

## bh-meundies5 - MeUndies deals card - 2026-12-03

- **Target:** /deals/
- **Change:** MeUndies card under headphones, UNDISCLOSED until code lands; ItemList position 3.
- **Verify:** card resolves; receipts row.

## bh-meundies1 - /meundies/ partnership page - 2026-12-03

- **Target:** new /meundies/
- **Change:** MeUndies showcase + pitch page - discount undisclosed for now, a config block ($MU_CODE/$MU_PCT) flips it later; full SAGA.
- **Verify:** /meundies/ 200 (re-fetched Dec 8, title live).

## bh-disc1 - FTC referral disclosure - 2026-12-03

- **Target:** Anker x Tomorrowland article + /deals/
- **Change:** plain material-connection disclosure x1 each ($0 commission on a Space One Pro purchase) + tour-tracking blurb; dev.to and Coder Legion cuts carry the same line.
- **Verify:** disclosure present once per surface.

## bh-straynl1 - homepage stray \n fix - 2026-12-02

- **Target:** homepage
- **Change:** literal \n text node at page bottom removed.
- **Verify:** tail clean; receipts row.

## bh-djcreel1 + djc-djcreel1 - reel video lightboxes (BH + DJC) - 2026-12-02

- **Target:** BH homepage + DJC homepage
- **Change:** homepage reel swapped to the DJ Calendar video, plays before the Christmas deal popup (BH); DJC got the same reel video lightbox, opens ~900ms after load (djc-djcreel1).
- **Verify:** receipts rows; live lightboxes.

## bh-reelvid1 - reel video back to Bryan Hamilton - 2026-12-02

- **Target:** homepage lightbox
- **Change:** video + poster swapped back to the Bryan Hamilton reel, caption removed.
- **Verify:** receipts row; live video.

## bh-dvdtime1 - DVD screensaver idle 60s -> 120s - 2026-12-02

- **Target:** rack.js v56 -> v57
- **Change:** idle timeout doubled.
- **Verify:** served rack.js v57.

## bh-tools3x1 - /audit/ /status/ /cv/ tool pages - 2026-12-02

- **Target:** 3 new pages
- **Change:** /audit/ AI-legibility checker, /status/ live uptime checks, /cv/ print-ready resume - all with full SAGA.
- **Verify:** pages live; receipts row.

## bh-foot3x1 - footer +3 tool links - 2026-12-02

- **Target:** homepage footer
- **Change:** links to /audit/, /status/, /cv/.
- **Verify:** receipts row; per-change done-checks (a whole-GO short-circuit had skipped pending change 2 in v1).

## bh-labpk1 - /now/, /lab/ + ICS feed - 2026-12-02

- **Target:** new /now/ + /lab/ hub + /book/feed.php
- **Change:** now page, lab hub with 5 vanilla-JS toy pages, /book/feed.php calendar feed of taken slots, footer Lab + Now links.
- **Verify:** receipts row; pages live.

## bh-labfx1 - lab toys wired - 2026-12-02

- **Target:** the 5 /lab/ toy pages
- **Change:** shipped pages had no JS engines - injected the oscilloscope, EQ, fader, VFD clock and DVD screensaver scripts.
- **Verify:** receipts row; toys run.

## bh-chatmail2 - chat email notifications restored - 2026-12-02

- **Target:** chat-mailer.php
- **Change:** live-chat switch had silenced the mailer - visitor chat messages now ALSO email hello@ again (fire-and-forget) alongside the backstage thread.
- **Verify:** receipts row.

## bh-wrt27 - article #27: the AGO piece - 2026-12-02

- **Target:** new /writing/stop-optimizing-pages-start-optimizing-facts/
- **Change:** "Stop Optimizing Pages. Start Optimizing Facts." - answer-generator optimization audit story; hub BlogPosting entry (JSON-driven hub - inserting the JSON entry IS the card), llms/ai, sitemap, receipts, IndexNow.
- **Verify:** article live; fixture 404/DRY/GO/idempotent.

## bh-artfx1 - article #27 body repair - 2026-12-02

- **Target:** /writing/stop-optimizing-pages-start-optimizing-facts/
- **Change:** body had been spliced INSIDE a facts <code> tag (offsets computed before string replacements) - whole body rendered mono 13px, more-cards eaten. Rebuilt the region between anchors, fixed stale article:published_time x2.
- **Verify:** corruption gone, 7/7 sections, 5/5 h2 ids, 2 more-cards, og.php card 200.
- **Lesson:** never splice by offsets computed before other string replacements - recompute needles on the FINAL string; and JSON-LD-parse passes are not enough - assert DOM nesting and no template leftovers.

## bh-book3..8 - /book/ polish batch - 2026-12-01

- **Target:** /book/ scheduler
- **Change:** six-pass polish: working-hours block (11:00-18:30 ET Dec 2-14, bh-book3), taken-slot red styling (bh-book4), copy finisher (bh-book5), intro polish (bh-book6), fair-warning red (bh-book7), tomorrow-label fix - day headings showed tomorrow for every day, DateTime mutation bug (bh-book8).
- **Verify:** receipts rows x6.

## bh-bookics1 - /book/ .ics calendar invites - 2026-12-01

- **Target:** /book/ booking emails
- **Change:** emails now carry a METHOD:REQUEST .ics attachment.
- **Verify:** receipts row.

## bh-dealog1 - /deals/ holiday og image - 2026-12-01

- **Target:** /deals/ og:image
- **Change:** og:image -> static holiday 1200x630 card.
- **Verify:** receipts row; og 200.

## bhcopy1 - /deals/ heading copy - 2026-11-29

- **Target:** homepage deal card + /deals/ h1
- **Change:** "Two deals I'd buy myself" -> "Two things I've already bought".
- **Verify:** receipts row.

## bhgifts1 - corner presents while the lightbox is open - 2026-11-28

- **Target:** homepage bh-sc2 lightbox (screen corners, OUTSIDE the card)
- **Change:** two fixed CSS-drawn present boxes - red/gold left, green/gold right, each with a lid (::before) and a three-loop bow (::after) - at the absolute screen corners (26px, mobile 10px), z-index 10000 (above the blackout at 9999, below the lights string), pointer-events: none, gated on html.sc-lb-open. Gentle 3.2s bob with opposite phases and a 2.5deg tilt; reduced-motion = static. Dies with the popup Dec 24. X-Ship-Rev r7->r8, receipts row, IndexNow 200, self-delete.
- **Verify:** cache-busted fetch: both class="bh-gift bh-gift-l/r" elements inside the sc-lightbox container, bh-gifts1-css block in head, receipts row, worker 404. Fixture-tested against BOTH host states (pre- and post-snow2) so run order could not break the inject.
- **Lesson:** when a worker injects inside a container that another pending worker also targets, fixture against every in-flight host state - needle on the container tag, not on the sibling element, keeps order irrelevant.

## bhsnow2 - heavier lightbox snow (3 layers) - 2026-11-28

- **Target:** homepage bh-sc2 lightbox backdrop (.sc-lb)
- **Change:** replaced the bh-snow1 block wholesale. Layer A 26->44 small slow flakes (24s), layer B 15->24 medium (14s), NEW layer C: 12 large bright fast flakes (9s, -3s delay) on an injected <i class="bh-snowc"> inside .sc-lb (pseudo-elements cap at two per element). Same seamless 120vh wrap + sway; dies with the popup Dec 24. X-Ship-Rev r6->r7, receipts row, IndexNow 200, self-delete.
- **Verify:** cache-busted fetch: all three sc-snow keyframes, bh-snowc element present, zero leftover placeholders, x-ship-rev r7, receipts row, worker 404.

## bhsnow1 - snow in the lightbox blackout - 2026-11-28

- **Target:** homepage bh-sc2 lightbox backdrop (.sc-lb)
- **Change:** two pure-CSS flake layers in .sc-lb::before/::after - above the #04060a blackout, behind the offer card, below the lights string. Layer A: 26 small flakes, blur(1px), 26s fall. Layer B: 15 bigger/brighter, 15s fall, -7s delay. Box-shadow flake fields with a seamless 120vh wrap cycle and a gentle horizontal sway keyframe (translate3d), so it snows continuously with no visible loop point. No JS, no asset bump; dies with the popup on Dec 24. prefers-reduced-motion: no snow. X-Ship-Rev r5->r6, receipts row, IndexNow 200, self-delete.
- **Verify:** cache-busted fetch: bh-sc-snow block in served bytes (416,160 -> 420,706 B), both sc-snow keyframes, zero leftover placeholders, x-ship-rev: 2026-11-28-r6, receipts row, worker 404.
- **Lesson:** for a fixed overlay with its own z-index (9999), the stacking context is already established - pseudo-children at z-index:-1 paint above the element's own background but below in-flow card content, no new wrapper needed. Box-shadow flake fields need each flake duplicated at Y-120vh so the translate cycle wraps without a visible reset.

## bhstart1 - /web-developer/ start-here strip - 2026-11-28

- **Target:** web-developer/index.html (LED availability row)
- **Change:** "Start here:" strip directly under the ACCEPTING PROJECTS LEDs - three pinned war stories: LCP 7.0s->2.3s takedown, self-verifying deploy workers, 1,000 pages zero rich-result warnings. X-Ship-Rev r4->r5, receipts row, IndexNow 200, self-delete.
- **Verify:** cache-busted fetch: strip in served bytes (34,256 -> 34,971 B, +715 = the strip), x-ship-rev: 2026-11-28-r5 header, receipts row, worker 404 after run.
- **Lesson:** v1 DRY-FAILed with READ FAIL - it targeted web-developer.html flat at root. Served-URL-as-filename is the trap: any /slug/ URL is slug/index.html on disk; grep notes for a file's real path before writing any worker path. Also rebuilt the needle ASCII-only positional ('ACCEPTING PROJECTS' + next </div>, distance-capped) - the v1 ledrow exact-match carried a U+00B7 middle dot, the same character that mangled in transit on WD-SEXY1.

## bhsc19 - lightbox quote removal - 2026-11-28

- **Target:** homepage bh-sc2 lightbox, blockquote.sc-lb-quote
- **Change:** removed the "I personally wear these every day..." blockquote element entirely; card now flows from certification badges to features list.
- **Verify:** quote text absent from served homepage bytes. Receipts row +1.

## bhsexa1 + bhsexa1b + bhsexa1c - sexy batch A: view-source banner, streak + clock chips, gallery footer link - 2026-11-28

- **Target:** homepage head, LED bay, footer, two new JS assets
- **Change:** figlet "BRYAN HAMILTON" + "You read source. I like you already." banner as a closed HTML comment in <head>; bh-streak.js (ship streak from receipts ledger) + bh-clock.js (local-time footer chip, "still shipping" 11pm-5am) script tags; OG Gallery footer link under Receipts.
- **Verify:** banner art + taglines inside a properly closed comment in served bytes; both JS files serving at fixture byte sizes; chips render in LED bay and footer. Receipts row +1.
- **Lesson:** the builder held the full banner in a variable the template never referenced - fixture asserted the always-ships marker, not the payload, so a visibly broken page passed green. Rule: asserts verify payload CONTENT, and comment-shaped injects assert BOTH opener and closer (bhsexa1 shipped raw figlet text in <head>; browsers render stray head text at page top).

## bhsexb1 - response-header deploy fingerprints - 2026-11-28

- **Target:** .htaccess
- **Change:** x-deployed-by: one-human, x-ship-rev: 2026-11-28-r1 (purge-verification marker; every future deploy bumps it), x-ship-count: 177, x-vibe: calibrated. Closes the loop on the CL caching thread: the revision marker rides the normal cacheable surface.
- **Verify:** curl -I shows all four x-* headers on plain AND cache-busted fetches.

## bhsexc1 - /og-gallery/ page - 2026-11-28

- **Target:** new /og-gallery/ (og-gallery/index.html)
- **Change:** 36-card wall built from og-manifest.json, every card linked to its article. Full SAGA: canonical, og/twitter (og.php?a=og-gallery), CollectionPage + ItemList(36) + BreadcrumbList JSON-LD, llms.txt + ai.txt entries, sitemap url, IndexNow 200.
- **Verify:** page live at 19,611 B, card image + article URLs spot-checked 200, all SAGA surfaces patched.

## bhogfx1 - og-gallery literal newline fix - 2026-11-28

- **Target:** /og-gallery/ card grid
- **Change:** builder double-escaped the card loop's newlines, shipping 36 literal "\n" strings rendered as visible text. Two guarded passes (35 between-card literals + 1 after last card).
- **Verify:** cache-busted fetch, literal \n count 0.
- **Lesson:** a builder bug that escapes TEXT also escapes newlines - assert byte-level escapes, not just element counts.

## bhlcpfix1 - lightbox LCP fix - 2026-11-28

- **Target:** homepage bh-sc2 lightbox img + <head>
- **Change:** lightbox product img was loading=lazy inside a popup that opens 1.4s after DOMContentLoaded - it became the LCP element and its download only started at popup open (mobile PSI 73-78, LCP 5.3s). Patch: loading=lazy -> fetchpriority="high", plus <link rel=preload as=image> right after the hero preload. X-Ship-Rev r1 -> r2, receipts row, IndexNow 200, self-delete.
- **Verify:** served bytes show fetchpriority + preload marker; x-ship-rev r2; receipts row; worker 404 after run.
- **Lesson:** a delayed popup with a large image WILL steal the LCP slot - the real remaining gate is the popup's own open timer (element render delay), which only a popup delay cut or popup removal (Dec 24 planned) can reclaim.

## bhlightsfx1 - random christmas-light flicker - 2026-11-28

- **Target:** homepage sc-bulbs string over the lightbox offer card
- **Change:** every bulb shared one 1.5s scblink sine (position-staggered = metronome wave). Now each bulb gets one of 3 irregular keyframe variants (scfx-a stutter-fade, scfx-b cut-out-and-recover, scfx-c slow breathing), a random 1.1-3.3s duration, and a negative random delay so the string is desynced from t=0. Reduced-motion rule untouched.
- **Verify:** served CSS has all three scfx keyframes + randomized animation line; served JS has the variant/duration/delay randomizer. Receipts row +1.
- **Lesson:** CSS-only randomness = variant switching in the JS that already builds the bulbs; negative delays make a random-looking string instantly, no ramp-up artifact.

## bh-clnum5 - medal statics 2/10/50 -> 2/10/51 - 2026-11-24

- **Target:** homepage medal strip (aria-label, medal tooltip, bronze count-up)
- **Change:** Coder Legion medal counts ticked bronze 50->51. Patched all three surfaces. The count-up had drifted (data-to="50" but inner text "49" from an earlier partial patch) - so data-to AND stale text patched as ONE needle: `data-to="50">49<` -> `data-to="51">51<`. Verified OLD value gone (count 0), not just new value present - "new exists" passes on a half-patched page.
- **Verify:** cache-busted live fetch: aria/tooltip/count-up all 51, zero '50 bronze' residue. Receipts row +1. 366,823 B.
- **Lesson:** a count-up's data-to and its inner fallback text are one unit; and a receipts self-log row is NOT proof of a deploy - always re-fetch the patched surface and grep the bytes. Codified as rules 19-20 in guarded-deploy-workers docs/checklist.md.

## bh-cltypo1 - silver medal tooltip typo - 2026-11-24

- **Target:** homepage silver medal tooltip
- **Change:** "Avid Reader, 1,3 Club, Good Post" -> "Avid Reader, 1,000 Club, Good Post" (dropped zero in 1,000 from an earlier patch).
- **Verify:** cache-busted live fetch: 1,000 Club present, 1,3 Club count 0. Receipts row +1. 366,825 B.
- **Lesson:** verify typed numbers with a character-level needle, not an eyeball - the typo had survived two medal patches because it was adjacent to text everyone read as correct.

## bh-reflog1 - external-referrer logging stack - 2026-11-24

- **Target:** sitewide (rack.js v53->v54, 67 files version-bumped)
- **Change:** new self-contained beacon block in rack.js (marker bh-reflog1): on external-referrer page loads, fires an image beacon to new reflog.php, which logs `time|refhost|path|fullreferrer` to data/vpref-YYYYMMDD.log (bot-filtered UA, internal nav ignored - no view inflation, no px.php touch: that file has a wipe-to-0-bytes history). Read endpoint prints a per-host tally.
- **Verify:** live: rack.js v54 marker count 1, homepage refs v54, tally endpoint returns selftest row, worker self-deleted 404.
- **Lesson:** the analytics stack deliberately dropped referrers (GA-204 article), so referral verdicts were vibes. A 60-line beacon closed the gap without touching the fragile px.php.
