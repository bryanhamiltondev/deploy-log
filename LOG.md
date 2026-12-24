# Deploy Log

One entry per verified production deploy. Format spec in README.
Every entry: worker, date, target, change, verification method.

## bh-giftcatch2027 - Gift Catch game at /lab/gift-catch/ - 2026-12-23

- **Target:** lab/gift-catch/index.html (new), lab/gift-catch/og.jpg (new 1200x630), lab/index.html (hub card + counts + JSON-LD), llms.txt, ai.txt, sitemap.xml.
- **Change:** new /lab/gift-catch/ game page shipped via worker bh-giftcatch2027.php (199,122 B, token bh-GC27wake2027): C1 page written+verified (14,005 bytes, og.php absent), C2 og.jpg written+verified (1200x630 JPEG, 128,561 bytes), C3 lab hub patched (card added, Five->Six x3, JSON-LD parses), C4 llms.txt + ai.txt patched+verified, C5 sitemap patched+verified, C7 IndexNow ping for /lab/gift-catch/ HTTP 200. C6 receipts row SKIPPED by design (known receipts-keeper freeze risk; no x-ship bump per worker). RESULT: DONE, worker self-deleted.
- **Verification:** GO output Dec 23 ~21:14 EST (mode GO, root /home/thedjcal/bryanhamilton.info); live cache-busted ?zcb= check right after: https://bryanhamilton.info/lab/gift-catch/ HTTP 200, 15,119 B served, title "Gift Catch - Catch the Tumbling Presents | Bryan Hamilton"; og.jpg HTTP 200 image/jpeg; worker URL HTTP 404 (self-deleted).
