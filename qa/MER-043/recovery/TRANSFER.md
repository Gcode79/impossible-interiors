# MER-043 browser recovery supplement

Applies after the previously reviewed mobile CSS, receipt and fallback changes. The local input is ii-verify/index.html reconstructed from the public HTML and earlier patches. No deployed Pages source or backend is supplied. The Master Execution Registry MER-043 records deployment acf16f17 on 2026-12-17 at 01:45 HST with KV v2 and migration 0002, and 692d9cc3 as rollback. Neither reference establishes byte identity with the edge-transformed HTML. Never upload this snapshot or substitute the historical repository.

From a disposable copy of the canonical source after applying the earlier corrections, set QA to this evidence directory. Inspect the diff against the source and stop on mismatched handlers.

    git apply --check "$QA/recovery.patch"
    git apply "$QA/recovery.patch"
    python "$QA/recovery_check.py" .

Only index.html changes. The test uses Python Playwright and /usr/bin/chromium, intercepting networking. It compresses the 90-second deadline to 150 ms. Independent reproduction uses recovery-independent.py from a parent containing ii-verify and ii-recovery directories with baseline and updated HTML.

The client derives an opaque UUID-shaped key from exact contact fields and file bytes plus a browser-local random salt. No raw contact fields or image bytes are saved in browser storage. The proposed salt and pending marker have a 24-hour inactivity check, pending confirmation is tab-specific, and changing the file or details after an ambiguous result asks before sending another request. Blocked storage, different profiles, expired salt and browser resets cannot guarantee retry identity. Parallel tabs can still send two requests with one key. Server deduplication and conflict handling, storage limits, abuse checks and notification and fulfillment evidence remain release gates. Confirm the server's key lifetime and file limit, verify Turnstile configuration and explicitly test an upload whose response is lost after server commit. No live upload, payment or deployment.
