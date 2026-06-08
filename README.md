# Green Eagle Wash — Site Operations & Safe Deploy Guide

Live site: https://greeneaglewash.com
Firebase project / hosting site: `green-eagle-wash` (~724 files, migrated from Wix)

This repo is the operations source of truth for the live site: the deploy tooling,
the page/URL maps, and the rules that keep deploys from breaking the site. It is NOT a
full mirror of the 724 live files (those live on Firebase Hosting). Do not run a plain
`firebase deploy` from this repo — that would wipe the site. See "Cardinal rules" below.

## Why this exists
The site kept breaking because changes were made directly on production with no version
control and Firebase deploys replace the WHOLE site at once. A single deploy that shipped
an incomplete config once dropped the entire redirects array (88 redirects -> 0), which
404'd every legacy/indexed URL. This repo + the surgical deploy method below stop that.

## Cardinal rules (read before any change)
1. NEVER full-replace deploy. Never `firebase deploy` from an incomplete folder. Use the
   surgical method in `deploy.py` / `deploy2.py` / `deploy3.py`: it reuses EVERY existing
   live file by hash and only changes the specific files/config you intend.
2. The redirects live ONLY in the hosting config (firebase.json `redirects`). There are
   ~133 of them. Never drop or shrink that array. Always union, never replace.
3. Always keep `cleanUrls: true`. The whole site serves clean URLs; dropping it 404s
   everything.
4. Every deploy must VERIFY after release and AUTO-ROLLBACK if a known-good existing page
   (homepage, /pages/about, a city page, /blog/) stops returning 200. The deploy scripts do this.
5. Commit the change here BEFORE deploying.

## How to deploy a change (the safe method)
The deploy scripts run in Google Cloud Shell (which has valid `gcloud` credentials) and use
the Firebase Hosting REST API to "clone-and-patch": get the current version's full file
manifest, reuse all existing file hashes, upload only the new/changed files, swap in the
merged config, finalize, release, verify, and roll back on failure.

1. Edit/extend a copy of `deploy3.py` (smallest example) with your change.
2. In Cloud Shell: `python3 your_deploy.py`
3. Confirm the VERIFY line shows all 200 and "SUCCESS".

- `deploy.py`  — restored the 88 redirects + 10 commercial pages + luxury + homepage headline.
- `deploy2.py` — rebuilt commercial pages on the real site template; aggregated all ~245
  Our Work articles onto one page with photo thumbnails; fixed the `.reveal` opacity bug.
- `deploy3.py` — redirected paginated `our-work-2..23` to the main catalog + cleaned the sitemap.

## Brand constants
- Phone: (919) 951-9225  |  Address: 6712 Vernie Drive, Raleigh, NC 27603
- GA4: G-GENJ1BYKL9  |  Microsoft Clarity: vzz9b0tgcl  |  Meta Pixel: 431690326430403
- Colors: primary #1B7A2B, dark #145F20, light #4CAF50, accent #ED5829
- Fonts: Sora (headings), Inter (body)
- Images are hosted on static.wixstatic.com (Wix migration leftover)
- Do NOT use the word "Durham" in copy. Service area is Wake County / Raleigh + surrounds.
- No em dashes in content.

## Maps
- `WEBSITE_STRUCTURE.md` — inventory of all page categories/paths.
- `LEGACY_URLS.md` — every legacy Wix URL and how it is redirected. Add to it when URLs change.

## Known follow-ups
- Build a true 1:1 mirror of all 724 live files into this repo (needs a one-time careful export).
- Our Work page has no footer (pre-existing).
