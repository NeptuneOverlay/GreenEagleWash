# Green Eagle Wash — Legacy URL Registry

**Source of truth.** This file lists every URL Google Search Console has indexed historically that needs special handling on the new Firebase site. Do not delete anything from this list. Add to it when new GSC URLs surface.

**Last updated:** 2026-05-09

## Convention

Each row is one indexed URL. `Type` is one of:
- **REDIRECT** — Firebase Hosting `redirects[]` rule (301).
- **EXACT_PAGE** — Real HTML file lives at this exact path. Re-uploading the file is fine, but never delete it.
- **REDIRECT_REGEX** — Case-insensitive regex redirect (covers casing variants).

## New / replaced pages

| Path | File | Reason |
|---|---|---|
| `/pages/luxury.html` | `/pages/luxury.html` | exact-page restore (was soft-404 or missing) |
| `/privacy-policy.html` | `/privacy-policy.html` | exact-page restore (was soft-404 or missing) |
| `/pages/raleigh-nc.html` | `/pages/raleigh-nc.html` | exact-page restore (was soft-404 or missing) |
| `/pages/post-construction-cleanup.html` | `/pages/post-construction-cleanup.html` | exact-page restore (was soft-404 or missing) |
| `/pages/terms-of-service.html` | `/pages/terms-of-service.html` | exact-page restore (was soft-404 or missing) |

## 301 redirects (deployed in firebase config)

| Source | Target | Type | Why |
|---|---|---|---|
| `/pressure-washing-house-raleigh-nc` | `/pages/housewashing-in-raleigh` | 301 | 907 impr |
| `/book-online` | `/pages/instant-quote.html` | 301 | 814 impr |
| `/raleigh-house-washing` | `/pages/housewashing-in-raleigh` | 301 | 656 impr |
| `/house-softwashing-raleigh` | `/pages/house-softwashing-raleigh` | 301 | 503 impr |
| `/driveway-and-sidewalk-cleaning-in-raleigh-nc` | `/pages/driveway-and-sidewalk-cleaning-in-raleigh-nc` | 301 | 371 impr |
| `/housewashing-in-raleigh` | `/pages/housewashing-in-raleigh` | 301 | 343 impr |
| `/service-page/pressure-washing-raleigh` | `/pages/service-page-pressure-washing-raleigh` | 301 | 255 impr |
| `/concrete-cleaning-in-raleigh-nc` | `/pages/concrete-cleaning-in-raleigh-nc` | 301 | 212 impr |
| `/pressure-washing-water-bills-in-nc` | `/blog/` | 301 | 112 impr |
| `/house-washing-in-clayton-nc` | `/pages/house-washing-in-clayton-nc` | 301 | 101 impr |
| `/pressure-cleaning-raleigh-nc` | `/pages/best-pressure-washing-raleigh-nc.html` | 301 | 76 impr |
| `/pressure-washing-raleigh-nc` | `/pages/best-pressure-washing-raleigh-nc.html` | 301 | 76 impr |
| `/house-wash-in-clayton-nc` | `/pages/house-washing-in-clayton-nc` | 301 | 67 impr |
| `/moving-out-house-wash-in-raleigh-nc` | `/pages/moving-out-house-wash-in-raleigh-nc` | 301 | 52 impr |
| `/best-pressure-washing-raleigh-nc` | `/pages/best-pressure-washing-raleigh-nc.html` | 301 | 238 impr soft-404 fix |
| `/pages/green-eagle-pressure-washing-llc` | `/pages/about.html` | 301 | 67 impr soft-404 fix |
| `/pages/pressure-washing-projects` | `/pages/our-work.html` | 301 | 13 impr soft-404 fix |
| `/pages/book-online` | `/pages/instant-quote.html` | 301 | 6 impr soft-404 fix |
| `/pages/pressure-washing-garner-nc` | `/pages/city-quote-pages-garner.html` | 301 | 4 impr soft-404 fix |
| `/pages/pressure-washing-garner-nc.html` | `/pages/city-quote-pages-garner.html` | 301 | 1 impr soft-404 fix |
| `/pages/deals-specials` | `/pages/instant-quote.html` | 301 | 2 impr soft-404 fix |
| `/pages/interesting-topics-pressure-washing-nc` | `/blog/` | 301 | 1 impr soft-404 fix |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-garner,-nc` | `/pages/city-quote-pages-garner.html` | 301 | 34 impr |
| `/faq` | `/pages/faq.html` | 301 | 32 impr |
| `/house-wash-and-deck-cleaning-in-knightdale-nc` | `/pages/city-quote-pages-knightdale.html` | 301 | 32 impr |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-clayton,-nc` | `/pages/city-quote-pages-clayton.html` | 301 | 29 impr |
| `/big-house-wash-and-deck-cleaning-in-chapel-hill-nc` | `/pages/city-quote-pages-chapel-hill.html` | 301 | 29 impr |
| `/why-dirty-siding-can-lead-to-hoa-fines` | `/blog/hoa-pressure-washing-wake-county.html` | 301 | 27 impr |
| `/commercial-pressure-washing-holly-springs-nc` | `/pages/city-quote-pages-holly-springs.html` | 301 | 19 impr |
| `/service-page/roof-cleaning-raleigh` | `/blog/roof-cleaning-soft-washing-guide.html` | 301 | 18 impr |
| `/commercial-pressure-washing-garner-nc.html` | `/pages/city-quote-pages-garner.html` | 301 | 13 impr |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-holly-springs,-nc` | `/pages/city-quote-pages-holly-springs.html` | 301 | 13 impr |
| `/raleigh-nc/concrete-cleaning-battle-ridge-raleigh-nc` | `/pages/concrete-cleaning-in-raleigh-nc` | 301 | 12 impr |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-wake-forest,-nc` | `/pages/city-quote-pages-wake-forest.html` | 301 | 11 impr |
| `/commercial-pressure-washing-garner-nc` | `/pages/city-quote-pages-garner.html` | 301 | 11 impr |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-fuquay-varina,-nc` | `/pages/city-quote-pages-fuquay-varina.html` | 301 | 8 impr |
| `/driveway-cleaning-pressure-washing` | `/pages/driveway-cleaning-pressure-washing` | 301 | 7 impr |
| `/interesting-topics-pressure-washing-nc` | `/blog/` | 301 | 6 impr |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-wendell,-nc` | `/pages/city-quote-pages-wendell.html` | 301 | 6 impr |
| `/raleigh-nc/house-washing-idlewood-village-raleigh-nc` | `/pages/housewashing-in-raleigh` | 301 | 5 impr |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-zebulon,-nc` | `/pages/city-quote-pages-zebulon.html` | 301 | 5 impr |
| `/house-soft-washing` | `/pages/house-softwashing-raleigh` | 301 | 4 impr |
| `/house-and-gutter-whitening-garner-nc` | `/pages/city-quote-pages-garner.html` | 301 | 4 impr |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-morrisville,-nc` | `/pages/city-quote-pages-morrisville.html` | 301 | 4 impr |
| `/commercial-pressure-washing-fuquay-varina-nc` | `/pages/city-quote-pages-fuquay-varina.html` | 301 | 4 impr |
| `/raleigh-nc/house-washing-battle-ridge-raleigh-nc` | `/pages/housewashing-in-raleigh` | 301 | 3 impr |
| `/house-wash-in-knightdale-nc` | `/pages/city-quote-pages-knightdale.html` | 301 | 3 impr |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-house-washing-in-golden-plantation,-clayton,-nc` | `/pages/city-quote-pages-clayton.html` | 301 | 3 impr |
| `/deals-specials` | `/pages/instant-quote.html` | 301 | 3 impr |
| `/commercial-pressure-washing-holly-springs-nc.html` | `/pages/city-quote-pages-holly-springs.html` | 301 | 2 impr |
| `/city-quote-pages/pressure-washing-holly-springs-nc` | `/pages/city-quote-pages-holly-springs.html` | 301 | 2 impr |
| `/raleigh-nc/driveway-cleaning-idlewood-village-raleigh-nc` | `/pages/driveway-and-sidewalk-cleaning-in-raleigh-nc` | 301 | 2 impr |
| `/raleigh-nc/driveway-cleaning-edge-of-auburn-raleigh-nc` | `/pages/driveway-and-sidewalk-cleaning-in-raleigh-nc` | 301 | 2 impr |
| `/terms` | `/pages/terms-of-service` | 301 | 1 impr |
| `/raleigh-nc/surface-cleaning-neuse-river-trail-raleigh-nc` | `/pages/concrete-cleaning-in-raleigh-nc` | 301 | 1 impr |
| `/raleigh-nc/house-washing-edge-of-auburn-raleigh-nc` | `/pages/housewashing-in-raleigh` | 301 | 1 impr |
| `/raleigh-nc/house-washing-auburn-raleigh-nc` | `/pages/housewashing-in-raleigh` | 301 | 1 impr |
| `/raleigh-nc/driveway-cleaning-auburn-raleigh-nc` | `/pages/driveway-and-sidewalk-cleaning-in-raleigh-nc` | 301 | 1 impr |
| `/raleigh-nc/concrete-cleaning-white-oak-crossing-raleigh-nc` | `/pages/concrete-cleaning-in-raleigh-nc` | 301 | 1 impr |
| `/green-eagle-pressure-washing-llc/pressure-washing-&-power-washing-in-knightdale,-nc` | `/pages/city-quote-pages-knightdale.html` | 301 | 1 impr |

## Case-insensitive regex redirects

These cover the same paths as above but match any capitalization.

| Pattern | Target |
|---|---|
| `(?i)^/best-pressure-washing-raleigh-nc/?$` | `/pages/best-pressure-washing-raleigh-nc.html` |
| `(?i)^/pressure-washing-house-raleigh-nc/?$` | `/pages/housewashing-in-raleigh` |
| `(?i)^/raleigh-house-washing/?$` | `/pages/housewashing-in-raleigh` |
| `(?i)^/house-washing-in-clayton-nc/?$` | `/pages/house-washing-in-clayton-nc` |
| `(?i)^/concrete-cleaning-in-raleigh-nc/?$` | `/pages/concrete-cleaning-in-raleigh-nc` |

## Rules going forward

1. Every deploy MUST preserve the existing `redirects[]` array. Sync with `firebase target:apply` or pull the live version's config first.
2. When you delete a URL or rename a page, add a redirect entry here BEFORE the next deploy.
3. When new GSC URLs surface (re-run audit monthly), add their handling to this file and to firebase.json.
4. Never edit existing entries silently. Append a deprecation note instead.

## 2026-05-09 round 2 — soft-404 cleanup (28 redirects)

These were files in the deployed version whose content was the Firebase default 404 page. Redirected to closest live equivalent.

| Source | Target | Type |
|---|---|---|
| `/pages/booking-services` | `/pages/instant-quote.html` | 301 |
| `/pages/booking-services.html` | `/pages/instant-quote.html` | 301 |
| `/pages/courses` | `/` | 301 |
| `/pages/courses.html` | `/` | 301 |
| `/pages/get-a-quote` | `/pages/instant-quote.html` | 301 |
| `/pages/get-a-quote.html` | `/pages/instant-quote.html` | 301 |
| `/pages/green-eagle-pressure-washing-llc-about-us` | `/pages/about.html` | 301 |
| `/pages/green-eagle-pressure-washing-llc-contact-us` | `/pages/contact.html` | 301 |
| `/pages/green-eagle-pressure-washing-llc-free-quote` | `/pages/instant-quote.html` | 301 |
| `/pages/members-area` | `/` | 301 |
| `/pages/our-services` | `/pages/our-work` | 301 |
| `/pages/pages-about` | `/pages/about.html` | 301 |
| `/pages/pages-blog` | `/blog/` | 301 |
| `/pages/pages-contact-us` | `/pages/contact.html` | 301 |
| `/pages/pages-faq` | `/pages/faq.html` | 301 |
| `/pages/portfolio-collections` | `/pages/our-work` | 301 |
| `/pages/portfolio-projects` | `/pages/our-work` | 301 |
| `/pages/pressure-washing-apex-nc` | `/pages/city-quote-pages-apex.html` | 301 |
| `/pages/pressure-washing-cary-nc` | `/pages/city-quote-pages-cary.html` | 301 |
| `/pages/pressure-washing-fast-track-course` | `/` | 301 |
| `/pages/pressure-washing-job-board` | `/` | 301 |
| `/pages/pressure-washing-jobs` | `/` | 301 |
| `/pages/privacy-policy` | `/privacy-policy` | 301 |
| `/pages/project-pages` | `/pages/our-work` | 301 |
| `/pages/project-pictures` | `/pages/our-work` | 301 |
| `/pages/yard-signs` | `/` | 301 |
| `/pages/privacy.html` | `/privacy-policy` | 301 |
| `/pages/services.html` | `/pages/our-work` | 301 |

## 2026-05-09 round 3 — header rules added

Added `Cache-Control: no-cache, no-store, must-revalidate` for all HTML serving paths so users see fresh content.
