# Enquiry endpoint — build + enablement

**Status: BUILT in source, NOT enabled live.** The form, the endpoint, and the
schema are in this repo; nothing is deployed, no database exists yet, and the
live page does not carry the form as a working door. Enablement is a separate,
recorded step (below). Until it completes, the mailto path
(hello@sofritostudio.com) is the enquiry door this site stands behind.

Design + contract of record: the Proof Campaign site-mod package, step 2
(`endpoint-storage-plan.md`, 2026-11-06) and the feel-pass decision of
2026-11-08 (Placement: the form joins the existing pop-out card pattern as the
card's enquiry option; Feeling Standard motion; mailto retained).

## What is in the source

- `index.html` — the enquiry block (`#enquiry`) in the first-photo section,
  directly after the first-photo form's note: Email (required),
  "What are you looking to transform?" (required), Name (optional), a hidden
  honeypot, the success and failure states, and the mailto alternative. The
  block rides the pop-out card with the first-photo form (the card's enquiry
  option). Client script: `#enquiry-js` — success is shown ONLY on the
  endpoint's `accepted` response; Umami events `ii_enquiry_started`,
  `ii_enquiry_accepted` (accepted response only, never re-fired on a
  duplicate), `ii_email_clicked`; no PII in events.
- `functions/api/enquiry.js` — `POST /api/enquiry` (Pages Function).
  JSON only (else 415). Server validation governs (else 422, no record).
  Honeypot value → silent 200, no record. Sequence: validate → D1 insert
  commits → 200 `{status:"accepted", id}`. `Idempotency-Key` UNIQUE:
  a duplicate returns the original acceptance with `duplicate:true` and
  writes nothing (identity is always set server-side — the client's
  per-form-load key when sane, else a server UUID). Per-IP soft cap
  (10/hour, counted on a SHA-256 hash; no raw IPs stored). Insert failure →
  503 `{status:"unavailable"}`, no partial record. Missing store binding →
  503 — unavailability is never dressed as acceptance.
- `migrations/0001_ii_enquiries.sql` — the `ii_enquiries` table
  (`notify_status` starts `pending` on every record).

## The notification leg is not wired — on purpose

Each record carries `notify_status`, and notification is retried FROM the
record — but no sender is called by this code. The notify leg rides the
Register 35 sender decision plus $0-clearance account evidence for the named
sender (plan limits, remaining allowance, billing exposure — uncertain
exposure is a stop condition). A failed or unattempted notification never
touches the enquiry: the record stands, the visitor's outcome is unchanged.

## Enablement checklist (the separate recorded step)

1. Create the D1 database `ii-enquiries` on the studio Cloudflare account.
2. Apply the schema:
   `wrangler d1 execute ii-enquiries --remote --file=migrations/0001_ii_enquiries.sql`
3. Bind it to the Pages project `impossible-interiors` as `ENQUIRY_DB`
   (production environment).
4. Deploy the repo bundle under the fleet deployment SOP
   (recon → upload without deploying → read-back compare → flip → edge +
   real-browser verification; rollback = the previous production deployment).
5. Run the acceptance cases end-to-end on the live URL (valid / validation
   error / duplicate click / forced backend failure / record present with
   `notify_status: pending`) and file the receipts before the form is
   described anywhere as a working door.
6. Notification wiring (when the sender block clears): implement the send
   from the record, then run the plan's acceptance tests AT-DEDUP-1/2,
   AT-RECOVERY-1/2, AT-TRACK-1 before claiming any delivery guarantee.
