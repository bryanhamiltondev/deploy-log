# Deploy Log

One entry per verified production deploy. Format spec in README.
Every entry: worker, date, target, change, verification method.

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

[... remaining 105 existing entries unchanged ...]
