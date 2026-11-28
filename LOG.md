# Deploy Log

One entry per verified production deploy. Format spec in README.
Every entry: worker, date, target, change, verification method.

---

## bhgifts1 - corner presents while the lightbox is open - 2026-11-28

- **Target:** homepage bh-sc2 lightbox (screen corners, OUTSIDE the card)
- **Change:** two fixed CSS-drawn present boxes - red/gold left, green/gold
  right, each with a lid (::before) and a three-loop bow (::after) - at the
  absolute screen corners (26px, mobile 10px), z-index 10000 (above the
  blackout at 9999, below the lights string), pointer-events: none, gated on
  html.sc-lb-open. Gentle 3.2s bob with opposite phases and a 2.5deg tilt;
  reduced-motion = static. Dies with the popup Dec 24.
  X-Ship-Rev r7->r8, receipts row, IndexNow 200, self-delete.
- **Verify:** cache-busted fetch: both class="bh-gift bh-gift-l/r" elements
  inside the sc-lightbox container, bh-gifts1-css block in head, receipts row,
  worker 404. Fixture-tested against BOTH host states (pre- and post-snow2)
  so run order could not break the inject.
- **Lesson:** when a worker injects inside a container that another pending
  worker also targets, fixture against every in-flight host state - needle on
  the container tag, not on the sibling element, keeps order irrelevant.

## bhsnow2 - heavier lightbox snow (3 layers) - 2026-11-28

- **Target:** homepage bh-sc2 lightbox backdrop (.sc-lb)
- **Change:** replaced the bh-snow1 block wholesale. Layer A 26->44 small
  slow flakes (24s), layer B 15->24 medium (14s), NEW layer C: 12 large
  bright fast flakes (9s, -3s delay) on an injected <i class="bh-snowc">
  inside .sc-lb (pseudo-elements cap at two per element). Same seamless
  120vh wrap + sway; dies with the popup Dec 24.
  X-Ship-Rev r6->r7, receipts row, IndexNow 200, self-delete.
- **Verify:** cache-busted fetch: all three sc-snow keyframes, bh-snowc
  element present, zero leftover placeholders, x-ship-rev r7, receipts row,
  worker 404.

## bhsnow1 - snow in the lightbox blackout - 2026-11-28

- **Target:** homepage bh-sc2 lightbox backdrop (.sc-lb)
- **Change:** two pure-CSS flake layers in .sc-lb::before/::after - above the
  #04060a blackout, behind the offer card, below the lights string. Layer A:
  26 small flakes, blur(1px), 26s fall. Layer B: 15 bigger/brighter flakes,
  15s fall, -7s delay. Box-shadow flake fields with a seamless 120vh wrap
  cycle and a gentle horizontal sway keyframe (translate3d), so it snows
  continuously with no visible loop point. No JS, no asset bump; dies with
  the popup on Dec 24. prefers-reduced-motion: no snow.
  X-Ship-Rev r5->r6, receipts row, IndexNow 200, self-delete.
- **Verify:** cache-busted fetch: bh-sc-snow block in served bytes
  (416,160 -> 420,706 B), both sc-snow keyframes, zero leftover
  placeholders, x-ship-rev: 2026-11-28-r6, receipts row, worker 404.
- **Lesson:** for a fixed overlay with its own z-index (9999), the stacking
  context is already established - pseudo-children at z-index:-1 paint above
  the element's own background but below in-flow card content, no new wrapper
  needed. Box-shadow flake fields need each flake duplicated at Y-120vh so
  the translate cycle wraps without a visible reset.

## bhstart1 - /web-developer/ start-here strip - 2026-11-28

- **Target:** web-developer/index.html (LED availability row)
- **Change:** "Start here:" strip directly under the ACCEPTING PROJECTS
  LEDs - three pinned war stories: LCP 7.0s->2.3s takedown,
  self-verifying deploy workers, 1,000 pages zero rich-result warnings.
  X-Ship-Rev r4->r5, receipts row, IndexNow 200, self-delete.
- **Verify:** cache-busted fetch: strip in served bytes (34,256 -> 34,971 B,
  +715 = the strip), x-ship-rev: 2026-11-28-r5 header, receipts row,
  worker 404 after run.
- **Lesson:** v1 DRY-FAILed with READ FAIL - it targeted web-developer.html
  flat at root. Served-URL-as-filename is the trap: any /slug/ URL is
  slug/index.html on disk; grep notes for a file's real path before writing
  any worker path. Also rebuilt the needle ASCII-only positional
  ('ACCEPTING PROJECTS' + next </div>, distance-capped) - the v1 ledrow
  exact-match carried a U+00B7 middle dot, the same character that mangled
  in transit on WD-SEXY1.

## bhsc19 - lightbox quote removal - 2026-11-28

- **Target:** homepage bh-sc2 lightbox, blockquote.sc-lb-quote
- **Change:** removed the "I personally wear these every day..." blockquote
  element entirely; card now flows from certification badges to features list.
- **Verify:** quote text absent from served homepage bytes. Receipts row +1.

## bhsexa1 + bhsexa1b + bhsexa1c - sexy batch A: view-source banner, streak + clock chips, gallery footer link - 2026-11-28

- **Target:** homepage head, LED bay, footer, two new JS assets
- **Change:** figlet "BRYAN HAMILTON" + "You read source. I like you already."
  banner as a closed HTML comment in <head>; bh-streak.js (ship streak from
  receipts ledger) + bh-clock.js (local-time footer chip, "still shipping"
  11pm-5am) script tags; OG Gallery footer link under Receipts.
- **Verify:** banner art + taglines inside a properly closed comment in served
  bytes; both JS files serving at fixture byte sizes; chips render in LED bay
  and footer. Receipts row +1.
- **Lesson:** the builder held the full banner in a variable the template never
  referenced - fixture asserted the always-ships marker, not the payload, so a
  visibly broken page passed green. Rule: asserts verify payload CONTENT, and
  comment-shaped injects assert BOTH opener and closer (bhsexa1 shipped raw
  figlet text in <head>; browsers render stray head text at page top).

## bhsexb1 - response-header deploy fingerprints - 2026-11-28

- **Target:** .htaccess
- **Change:** x-deployed-by: one-human, x-ship-rev: 2026-11-28-r1 (purge-
  verification marker; every future deploy bumps it), x-ship-count: 177,
  x-vibe: calibrated. Closes the loop on the CL caching thread: the revision
  marker rides the normal cacheable surface.
- **Verify:** curl -I shows all four x-* headers on plain AND cache-busted
  fetches.

## bhsexc1 - /og-gallery/ page - 2026-11-28

- **Target:** new /og-gallery/ (og-gallery/index.html)
- **Change:** 36-card wall built from og-manifest.json, every card linked to
  its article. Full SAGA: canonical, og/twitter (og.php?a=og-gallery),
  CollectionPage + ItemList(36) + BreadcrumbList JSON-LD, llms.txt + ai.txt
  entries, sitemap url, IndexNow 200.
- **Verify:** page live at 19,611 B, card image + article URLs spot-checked
  200, all SAGA surfaces patched.

## bhogfx1 - og-gallery literal newline fix - 2026-11-28

- **Target:** /og-gallery/ card grid
- **Change:** builder double-escaped the card loop's newlines, shipping 36
  literal "\n" strings rendered as visible text. Two guarded passes (35
  between-card literals + 1 after last card).
- **Verify:** cache-busted fetch, literal \n count 0.
- **Lesson:** a builder bug that escapes TEXT also escapes newlines - assert
  byte-level escapes, not just element counts.

## bhlcpfix1 - lightbox LCP fix - 2026-11-28

- **Target:** homepage bh-sc2 lightbox img + <head>
- **Change:** lightbox product img was loading=lazy inside a popup that opens
  1.4s after DOMContentLoaded - it became the LCP element and its download only
  started at popup open (mobile PSI 73-78, LCP 5.3s). Patch: loading=lazy ->
  fetchpriority="high", plus <link rel=preload as=image> right after the hero
  preload. X-Ship-Rev r1 -> r2, receipts row, IndexNow 200, self-delete.
- **Verify:** served bytes show fetchpriority + preload marker; x-ship-rev r2;
  receipts row; worker 404 after run.
- **Lesson:** a delayed popup with a large image WILL steal the LCP slot - the
  real remaining gate is the popup's own open timer (element render delay),
  which only a popup delay cut or popup removal (Dec 24 planned) can reclaim.

## bhlightsfx1 - random christmas-light flicker - 2026-11-28

- **Target:** homepage sc-bulbs string over the lightbox offer card
- **Change:** every bulb shared one 1.5s scblink sine (position-staggered =
  metronome wave). Now each bulb gets one of 3 irregular keyframe variants
  (scfx-a stutter-fade, scfx-b cut-out-and-recover, scfx-c slow breathing), a
  random 1.1-3.3s duration, and a negative random delay so the string is
  desynced from t=0. Reduced-motion rule untouched.
- **Verify:** served CSS has all three scfx keyframes + randomized animation
  line; served JS has the variant/duration/delay randomizer. Receipts row +1.
- **Lesson:** CSS-only randomness = variant switching in the JS that already
  builds the bulbs; negative delays make a random-looking string instantly,
  no ramp-up artifact.

## bh-clnum5 - medal statics 2/10/50 -> 2/10/51 - 2026-11-24

- **Target:** homepage medal strip (aria-label, medal tooltip, bronze count-up)
- **Change:** Coder Legion medal counts ticked bronze 50->51. Patched all three
  surfaces. The count-up had drifted (data-to="50" but inner text "49" from an
  earlier partial patch) - so data-to AND stale text patched as ONE needle:
  `data-to="50">49<` -> `data-to="51">51<`. Verified OLD value gone (count 0),
  not just new value present - "new exists" passes on a half-patched page.
- **Verify:** cache-busted live fetch: aria/tooltip/count-up all 51, zero
  '50 bronze' residue. Receipts row +1. 366,823 B.
- **Lesson:** a count-up's data-to and its inner fallback text are one unit;
  and a receipts self-log row is NOT proof of a deploy - always re-fetch the
  patched surface and grep the bytes. Codified as rules 19-20 in
  guarded-deploy-workers docs/checklist.md.

## bh-cltypo1 - silver medal tooltip typo - 2026-11-24

- **Target:** homepage silver medal tooltip
- **Change:** "Avid Reader, 1,3 Club, Good Post" -> "Avid Reader, 1,000 Club,
  Good Post" (dropped zero in 1,000 from an earlier patch).
- **Verify:** cache-busted live fetch: 1,000 Club present, 1,3 Club count 0.
  Receipts row +1. 366,825 B.
- **Lesson:** verify typed numbers with a character-level needle, not an
  eyeball - the typo had survived two medal patches because it was adjacent
  to text everyone read as correct.

## bh-reflog1 - external-referrer logging stack - 2026-11-24

- **Target:** sitewide (rack.js v53->v54, 67 files version-bumped)
- **Change:** new self-contained beacon block in rack.js (marker bh-reflog1):
  on external-referrer page loads, fires an image beacon to new reflog.php,
  which logs `time|refhost|path|fullreferrer` to data/vpref-YYYYMMDD.log
  (bot-filtered UA, internal nav ignored - no view inflation, no px.php
  touch: that file has a wipe-to-0-bytes history). Read endpoint prints a
  per-host tally.
- **Verify:** live: rack.js v54 marker count 1, homepage refs v54, tally
  endpoint returns selftest row, worker self-deleted 404.
- **Lesson:** the analytics stack deliberately dropped referrers (GA-204
  article), so referral verdicts were vibes. A 60-line beacon closed the gap
  without touching the fragile px.php.
