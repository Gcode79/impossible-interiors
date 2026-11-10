# Impossible Interiors

Impossible Interiors is a virtual-staging service for realtors, run by Sofrito Studio. A realtor sends photos of a vacant listing — or of a furnished room that needs a fresh look — and gets back professionally staged versions of the same photos: same room, same light, same architecture, with furniture and decor added. Every staged photo is overlay-checked against the original and labeled "Virtually Staged" for the MLS. Photos come back within 24 hours.

This repository holds the source of the venture's website (https://ii.sofritostudio.com). The venture's content page, @impossibleinteriors on Instagram and Threads, posts daily.

> **Scope — what this site does:** presents the offer, shows before/after samples, runs a six-question fit check, and takes staging enquiries by email.
>
> **Scope — what this site does NOT do:** it has no checkout, no accounts, no upload portal, and no database. Orders are arranged by email and fulfilled outside this site (see "Fulfillment"). Lead data is never stored here (see "What is NOT in this repo").

## Plans

Published pricing, exactly as it appears on the live page. The source of truth for pricing is the pricing section of `index.html` on the live site; this list mirrors it and does not override it.

- **Per photo** — $25 per photo.
- **Key Rooms** — 5 photos for $125.
- **Whole Listing** — 10 photos for $225.
- **First photo free** — on engagement, first order only.

Included at every level: the staged photo overlay-checked against the original, labeled "Virtually Staged," delivered within 24 hours.

## What the pipeline does

The end-to-end flow, as it actually works today:

1. **Visit** — a realtor lands on the home page and sees the offer and the before/after samples, including a draggable comparison slider.
2. **Fit check (optional)** — `quiz.html` asks six questions and gives an instant on-page result; no email is required to see it.
3. **Enquiry** — the working door today is email: the page's contact buttons open a pre-addressed email to hello@sofritostudio.com. The home page also carries a first-photo form (name, email, listing link, one photo) that posts to a form-relay service; its delivery has never been verified end-to-end, so email is the path the venture stands behind (see "Validation and known requirements").
4. **Order** — the order is agreed by email at the published prices. There is no on-site checkout.
5. **Staging and delivery** — the photos are staged and delivered through the venture's fulfillment path (see "Fulfillment"), back within 24 hours, each photo labeled "Virtually Staged."

A tracked enquiry form — a compact email-and-message form backed by its own endpoint and durable store (the Proof Campaign site-mod package) — is **built in this source and not enabled live**: the form, the Pages Function endpoint, and the database schema are in the tree, no database is bound yet, and the live page does not carry the form as a working door. Enablement is a separate, recorded step (see `docs/enquiry-endpoint.md`). Until it completes, nothing on the live page depends on it and the mailto path is the enquiry door this site stands behind.

## Architecture

A static site: plain HTML, CSS, and vanilla JavaScript, served as files. No framework, no build step, no dependencies. One server-side piece exists in source: the enquiry endpoint (a single Cloudflare Pages Function over a D1 database), built but not enabled — the deployed site runs with no bindings until the enablement step in `docs/enquiry-endpoint.md` is recorded. All pages share one stylesheet; each page carries its own small inline script (the home page's comparison slider, pop-out cards, and scroll-reveal motion layer; the quiz's scoring).

**Which build this source is:** the LIVE build — the Feeling Standard build deployed to Cloudflare Pages production on 2026-11-03 (deployment f2a3076b), verified file-for-file against the deployed bundle when this repository was created. It is not the accepted redesign concept (see "Validation and known requirements").

### Main modules — the full tree

- `README.md` — this file.
- `index.html` — the home page: offer, before/after samples and comparison slider, pricing, the first-photo form, the enquiry form (built, not enabled live), FAQ, and the pop-out cards that bring pricing, the quiz, and the forms to the visitor in place.
- `quiz.html` — the "Is virtual staging a good fit for your listing?" check: six questions, instant result, no email gate.
- `robots.txt` — crawler rules.
- `sitemap.xml` — the page list for search engines.
- `virtual-staging-cost/index.html` — the pricing guide: what virtual staging costs and how it compares with physical staging.
- `virtual-staging-disclosure-guide/index.html` — the disclosure guide: how to label virtually staged photos and stay within MLS rules.
- `assets/style.css` — the shared stylesheet for every page.
- `functions/api/enquiry.js` — the enquiry endpoint (a Pages Function): validates, durably records to D1, and only then confirms. Built, not enabled (no binding until the enablement step).
- `migrations/0001_ii_enquiries.sql` — the `ii_enquiries` table schema, applied to the `ii-enquiries` D1 database at enablement.
- `docs/enquiry-endpoint.md` — the enquiry build/enablement record: what is in the source, why the notification leg is unwired, and the enablement checklist.
- `assets/ii-emblem.png` — the venture's emblem, used in page headers and as the photos' corner mark.
- `assets/sample-before.jpg` / `assets/sample-after.jpg` — the hero before/after pair for the comparison slider.
- `assets/sample-living-before.jpg` / `assets/sample-living-after.jpg` — living-room sample pair.
- `assets/sample-bedroom-before.jpg` / `assets/sample-bedroom-after.jpg` — bedroom sample pair.
- `assets/sample-dining-before.jpg` / `assets/sample-dining-after.jpg` — dining-room sample pair.
- `assets/sample-kitchen-before.jpg` / `assets/sample-kitchen-after.jpg` — kitchen sample pair.
- `assets/favicon.ico`, `assets/favicon-32.png`, `assets/favicon-512.png`, `assets/apple-touch-icon.png` — the favicon set.
- `assets/fonts/great-vibes.woff2` — the script font for the brand wordmark; `assets/fonts/LICENSE-great-vibes.txt` — its license.

## Requirements

- To view or edit: any text editor and a modern browser. Nothing to install.
- To deploy: access to the Sofrito Studio Cloudflare account (Pages project `impossible-interiors`) — deployment is an approved, operator-run step (see "Build and deployment").

## Local development

There is no build. To preview the site exactly as served, run any static file server from the repo root, for example:

```
python3 -m http.server 8000
```

then open http://localhost:8000. Serve it over HTTP rather than opening the files directly — the pages assume root-relative serving, as on the live site. Edit, refresh, and check the page in a real browser before anything ships; a page that merely loads is not the bar (motion, pop-outs, and the slider must all behave).

## Environment and secrets

**None in force.** The site has no environment variables and no secrets of its own, and the source contains no keys or tokens. The Cloudflare Pages project currently carries no env vars and no attached stores; the one binding the source expects — `ENQUIRY_DB`, the `ii-enquiries` D1 database — is attached only at the recorded enablement step (see `docs/enquiry-endpoint.md`).

The one external endpoint named in the source is the first-photo form's action, a form-relay URL (formsubmit.co) printed in `index.html`. It is public by design — it ships in the served HTML — and is not a credential.

Credentials for the accounts around this project (Cloudflare, the form relay, the mailbox) live in the team's secure credential vault, never in this repository.

## Fulfillment

Orders are fulfilled through a project in Mise Portal (miseportal.com), Sofrito Studio's client platform: the listing's photos are staged as project work there, quality-checked against the originals (same room, same light, furniture inside the room's real lines, nothing structural changed), labeled "Virtually Staged," and delivered to the realtor from that project within 24 hours of the order.

Payment is arranged by email at the published prices in "Plans"; this website takes no payment and holds no card details.

## Validation and known requirements

Named honestly — the open items around this site:

- **Concept B3 is accepted, not deployed.** The redesign concept (the B line) was visually accepted on 2026-11-04. Acceptance covered the concept only: it does not verify the build, does not prove any page behavior, and authorizes no deployment. The live site remains the build in this repo until a separate, approved deploy says otherwise.
- **The first-photo form's delivery is unverified.** The form on the home page posts to a form-relay service whose activation for the venture's mailbox has never been proven with a test submission. Until it is proven end-to-end, email (the mailto path) is the enquiry door the venture stands behind, and the form is not described anywhere as a working door.
- **The tracked enquiry form is built, not enabled.** The form, its endpoint, and its durable store's schema are in this source (feel-passed 2026-11-08; local end-to-end proof filed with its build PR). No D1 database is created or bound yet, so the live page does not carry the form as a working door; enablement is a separate recorded step. Its notification leg is additionally unwired by design: it waits on the fleet's sender decision and $0-clearance account evidence, and the enquiry record never depends on it.

## Build and deployment

- **Build:** none — the repo tree is the deployable bundle, file for file.
- **Hosting:** Cloudflare Pages, project `impossible-interiors`. Domains: ii.sofritostudio.com (primary) and impossible-interiors.pages.dev.
- **Deploy route:** the fleet deployment SOP — recon the live state and prime a rollback copy, upload the verified bundle without deploying, read it back against live, flip, then verify at the edge and in a real browser. A finished, verified build deploys without a separate ceremony; nothing deploys unbuilt or unverified.
- **Source of truth:** this repository is the source of record. If the repo and the live site ever disagree, the deployed bundle is the truth until the two are reconciled.

## Security and operational notes

- No credentials, keys, or tokens are committed — ever. The repo is private by fleet rule.
- No lead data, enquiry records, or client photos are committed (see the next section).
- The first-photo form collects a name, an email, a listing link, and one photo, and sends them to the venture's own mailbox (hello@sofritostudio.com) via the relay named above. It carries a honeypot field against bots. No other personal data is collected by the site; there are no accounts and no tracking of individuals.
- Changes to pricing, offer terms, or anything money-shaped are the founder's decisions, not drive-by edits: the page's published prices change only on his word.

## What is NOT in this repo, and where it lives

- **Lead data** — the venture's realtor lead book lives in the team's local EspoCRM instance. Barred from this repository.
- **Staged-photo working files** — client listing photos, staging work in progress, finished deliveries, and the @impossibleinteriors content stock live in the venture's project workspace on the operator's machine.
- **Design filings and plans** — the decision set (including Concept B3), mock-ups, and the tracked-form package live with the venture's project files. Only shipped site source is committed here.
- **Credentials** — in the team's secure credential vault, as above.

## Further reading

- The site's own guides, live: [What virtual staging costs](https://ii.sofritostudio.com/virtual-staging-cost/) and the [virtual staging disclosure guide](https://ii.sofritostudio.com/virtual-staging-disclosure-guide/).
- The parent studio: [sofritostudio.com](https://sofritostudio.com).
- Project governance (the venture's SOP, decision sets, and build plans) lives with the venture's project files in the operator's workspace — ask the operator for the current document rather than trusting any copy.
