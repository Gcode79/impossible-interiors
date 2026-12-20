# MER-043 evidence verification — independent re-check, 2026-12-19/20

Performed read-only in a fresh clone of Gcode79/impossible-interiors at candidate
tip 34c2d12 (branch codex/mer-043-qa-evidence), plus zero-cost fetches of the two
public live assets. No deployment, no site-source change, no Playwright installed.
This file is new evidence; it is intentionally NOT listed in SHA256SUMS (that
manifest belongs to the original evidence author and was not modified).

## 1. Manifest integrity — verified (locally)

All 17 evidence files were re-hashed against their manifests using the committed
(git-blob, LF) bytes, byte-safely via `git cat-file blob`:

    qa/MER-043/SHA256SUMS          8/8 files OK
    qa/MER-043/recovery/SHA256SUMS 6/6 files OK
    qa/MER-043/review/SHA256SUMS   3/3 files OK

Result: 0 mismatches. Note: a naive working-tree hash check shows 17/17
mismatches because this machine has core.autocrlf=true and the checkout is CRLF
while the manifests were computed over LF bytes. Anyone re-verifying on Windows
must hash the blob bytes (or set core.autocrlf=input), not the working tree.

## 2. Patch applicability — verified (locally), against live bytes

With LF patch bytes, `git apply --check` results:

| Patch | vs live-fetched bytes | vs repo committed bytes |
|---|---|---|
| ii-mobile.patch | applies cleanly | applies cleanly |
| intake.patch | applies cleanly | FAILS at hunk 806 |
| recovery.patch (on live + intake.patch) | applies cleanly | n/a |

This confirms the qa README claim that the patches target the public assets
fetched from https://ii.sofritostudio.com/, not this repository's HTML. The
receipt_note.py target sentence occurs exactly once in the live index.html.

Pitfall for re-verifiers: applying patches straight from a CRLF working tree
fails spuriously (context lines carry \r). Use `git cat-file blob` output.

## 3. snapshot.sha256 — partially verified

- assets/style.css: the live fetch hashes to db7155d8…efba — EXACT match to
  snapshot.sha256. (The repo's committed style.css does NOT match it.)
- index.html: the live fetch today hashes to cc397b36…7525, which does NOT
  match the snapshot value 3ab72390…441e recorded in snapshot.sha256, even
  though review/ii-independent.md states both originals matched at review time.
  Either live index.html changed after the review (cf-ray shows a live edge in
  HNL; no last-modified/etag exposed) or Cloudflare email-obfuscation variance
  altered the bytes. UNRESOLVED — the captured input files are not in the repo,
  so the byte-for-byte reconstruction claim in the qa README cannot be re-run.

## 4. Log-vs-bytes consistency — verified (locally)

The strings printed in ii-test.log, review/independent.log and
recovery/recovery-independent.log match the patched bytes exactly:

- Fallback text "We couldn't confirm receipt. Retry here with the same photo,
  or email hello@sofritostudio.com to check before sending another copy." =
  showUnconfirmed() added by intake.patch.
- Receipt text "Your photo was received. … We already have this submission.
  No need to send it again. Keep this receipt. For help, email
  hello@sofritostudio.com." = the DOM-built receipt in intake.patch /
  recovery.patch.
- Baseline fallback "That didn't go through — nothing was recorded. Check your
  connection…" = the pre-patch line intake.patch removes.
- recovery.patch's removed context is exactly the state intake.patch produces;
  recovery-independent.log's behavior deltas (stall restored, refresh same
  key, cancel stopped, changed-file confirm) map 1:1 onto the code recovery.patch
  adds (AbortController deadline, sessionStorage salt, busy guard, confirm()).
- independent.log baseline/candidate width numbers (page 374/right 350 →
  page 320/right 276 at 320px) agree with review/ii-independent.md.

## 5. Browser-level claims — NOT re-verified here

intake_check.py, recovery_check.py, recovery-independent.py and independent.py
require Python Playwright + /usr/bin/chromium (Linux). Neither Playwright nor a
suitable Chromium is installed on the verifying machine, and installing would
need separate authorization. The PASS lines in the logs therefore remain
"claimed by the evidence author, internally consistent, not independently
re-run." Chromium version in all logs: 156.0.8078.79.

## 6. Repo-vs-live drift — found, escalated (owner decision)

The live site has materially diverged from this repository:

- Live index.html: first-photo form posts to /api/intake (id="ff-form"); no
  formsubmit.co; the tracked enquiry form (eq-block) is GONE from live.
- Repo index.html: formsubmit.co first-photo form; eq-block tracked enquiry
  form present (built, disabled per README).
- Live style.css lacks the repo's eq-block CSS and adds
  form-hint/form-error/btn[disabled] rules. Diffs: index.html ≈ +142/−126
  lines, style.css +3/−26 lines between repo and live.
- recovery/TRANSFER.md records a live deployment acf16f17 (2026-12-17) using KV
  v2 and migration 0002 — neither exists in this repo (repo has only
  migrations/0001_ii_enquiries.sql, D1-based, and no bindings).

Per the repo README's own rule, the deployed bundle is the truth until
reconciled. Consequence: this repo is NOT currently a safe deploy source — a
deploy from it would regress the live intake form. Any further conversion-
readiness edits to index.html/style.css should wait for the reconciliation
decision (make the repo match live, or re-baseline deliberately).

## 7. Classification summary

- Manifest hash integrity: LOCALLY VERIFIED (17/17).
- Patch applicability to live bytes: LOCALLY VERIFIED.
- Log/patch string consistency: LOCALLY VERIFIED.
- Byte-for-byte snapshot reconstruction: NOT VERIFIABLE (inputs absent; live
  index.html no longer matches its snapshot hash).
- Browser behavior PASS claims: AUTHOR-CLAIMED, internally consistent, not
  re-run (no authorized Playwright/Chromium here).
- Repo↔live reconciliation: OPEN — reserved owner decision.
