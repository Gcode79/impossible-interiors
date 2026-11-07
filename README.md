# Impossible Interiors

Impossible Interiors is a virtual-staging service for vacant real-estate listings, run by Sofrito Studio. This repository holds the source of its website.

- Live site: https://ii.sofritostudio.com
- Instagram and Threads: @impossibleinteriors

## What this repository holds

The static source of the live site — HTML, CSS, images, and fonts, with no build step. The tree as first committed is the Feeling Standard build deployed to production on 2026-11-03 (Cloudflare Pages deployment f2a3076b), verified file-for-file against the deployed bundle at the initial commit.

Pages: the home page (index.html), the listing-check quiz (quiz.html), and the two guides under virtual-staging-cost/ and virtual-staging-disclosure-guide/.

## What this repository does not hold

- Concept B3, the accepted redesign concept (visually accepted 2026-11-04). It is NOT deployed and is not site source; it lives in the venture's project files.
- Lead data, enquiry records, or any CRM material.
- Staged-photo working files, client photos, or generated content stock.
- Credentials, keys, or secrets of any kind.

## Published pricing (as it appears on the site)

- $25 per photo
- Key Rooms — 5 photos for $125
- Whole Listing — 10 photos for $225
- First photo free on engagement (first order only)

Every staged photo is overlay-checked against the original and labeled "Virtually Staged" for the MLS. Back in 24 hours.

## How the site deploys

The site runs on Cloudflare Pages (project: impossible-interiors, domains ii.sofritostudio.com and impossible-interiors.pages.dev). Deploys are direct uploads of a verified release bundle under the fleet deployment SOP (upload, compare against live, then flip). This repository is the source of record; if the repository and the live site ever disagree, the deployed bundle is the truth until the two are reconciled.
