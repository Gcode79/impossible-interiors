# Impossible Interiors

## 1. What this project is

Impossible Interiors is a virtual-staging service for realtors, run by Sofrito Studio. It takes photos of vacant listings — and furnished rooms that need a fresh look — and returns professionally staged versions of the same photos: same room, same light, same architecture, with furniture and decor added. Every staged photo is checked against the original and labeled "Virtually Staged" for the MLS.

It is for real-estate agents and brokerages who list empty or tired rooms and want listing photos that help a buyer feel the room — without renting furniture or waiting on a physical staging crew.

Status: live. The website below is up and takes staging enquiries, and the service's content page (@impossibleinteriors) posts daily. Photos come back within 24 hours.

## 2. Live surfaces

- Website: https://ii.sofritostudio.com (also served at impossible-interiors.pages.dev)
- Instagram: @impossibleinteriors
- Threads: @impossibleinteriors
- Enquiries: hello@sofritostudio.com

Published pricing, exactly as it appears on the site:

- $25 per photo
- Key Rooms — 5 photos for $125
- Whole Listing — 10 photos for $225
- First photo free on engagement (first order only)

## 3. What this repo contains

This repository holds the source of the live website — nothing else. The source represents the LIVE build: the Feeling Standard build deployed to Cloudflare Pages production on 2026-11-03 (deployment f2a3076b), verified file-for-file against the deployed bundle when this repo was created. It is a static site: no build step, no framework, no dependencies.

Concept B3 — the accepted redesign concept, visually accepted 2026-11-04 — is NOT deployed, is not what this source represents, and is not in this repo.

Full inventory of the tree:

- `README.md` — this file.
- `index.html` — the home page: the offer, before/after samples with a draggable comparison, pricing, the free-first-photo form, and the FAQ.
- `quiz.html` — the "Is virtual staging a good fit for your listing?" check: six questions, an instant on-page result, no email required.
- `robots.txt` — crawler rules for the site.
- `sitemap.xml` — the site's page list for search engines.
- `virtual-staging-cost/index.html` — the pricing guide page: what virtual staging costs and how it compares to physical staging.
- `virtual-staging-disclosure-guide/index.html` — the disclosure guide page: how to label virtually staged photos and stay on the right side of MLS rules.
- `assets/style.css` — the shared stylesheet for all pages.
- `assets/ii-emblem.png` — the Impossible Interiors emblem, used in the page headers and the photos' corner mark.
- `assets/sample-before.jpg` and `assets/sample-after.jpg` — the hero before/after pair (the same room, unstaged and staged) used by the home page's comparison slider.
- `assets/sample-living-before.jpg` and `assets/sample-living-after.jpg` — the living-room sample pair.
- `assets/sample-bedroom-before.jpg` and `assets/sample-bedroom-after.jpg` — the bedroom sample pair.
- `assets/sample-dining-before.jpg` and `assets/sample-dining-after.jpg` — the dining-room sample pair.
- `assets/sample-kitchen-before.jpg` and `assets/sample-kitchen-after.jpg` — the kitchen sample pair.
- `assets/favicon.ico`, `assets/favicon-32.png`, `assets/favicon-512.png`, `assets/apple-touch-icon.png` — the site's favicon set.
- `assets/fonts/great-vibes.woff2` — the script font used for the brand wordmark; `assets/fonts/LICENSE-great-vibes.txt` is its license.

## 4. What is NOT here, and where it lives

- Lead data — the venture's realtor lead book lives in the team's local EspoCRM instance. It is barred from this repository and is never committed anywhere in it.
- Staged-photo working files — client listing photos, staging work in progress, and the @impossibleinteriors content stock live in the venture's project workspace on the operator's machine, not in this repo.
- Design filings and build plans — mock-ups, decision sets, and endpoint plans for future site work live with the venture's project files, not here; only shipped site source is committed.
- Credentials — API keys, tokens, and passwords live in the team's secure credential vault. None are in this repo, and none ever ship inside site source.

## 5. How it runs

- Stack: static HTML, CSS, and vanilla JavaScript; fonts and images served as files. There is no build step and nothing to install.
- Hosting: Cloudflare Pages, project `impossible-interiors`, on the Sofrito Studio account. Domains: ii.sofritostudio.com (primary) and impossible-interiors.pages.dev.
- Deploy route: a finished, verified release bundle is uploaded directly to the Pages project under the fleet deployment SOP — upload, compare against the live site, then flip — and the live site is re-verified in a real browser afterwards.
- Source of truth: this repository is the source of record for the site. If the repo and the live site ever disagree, the deployed bundle is the truth until the two are reconciled.
