# MER-043 keyboard recovery

The previous patch leaves initial focus on the page behind the enquiry dialog. Its selector matches the hidden intake key first. After submission, disabling and then hiding the form can also leave keyboard users without a focused control or receipt.

This supplement targets the previously captured recovery output only. It focuses the name field, keeps Tab navigation on visible interactive controls, restores focus on Escape and focuses the error or accepted receipt. The hidden intake key and honeypot are unchanged. The dedicated keyboard test uses blocked networking, synthetic responses, Chromium, and Python Playwright.

Run from this directory with INPUT pointing to the offline recovery fixture containing index.html and assets/style.css, after applying the previous recovery patches in order.

    sha256sum -c SHA256SUMS
    python keyboard.py "$INPUT"
    python verify.py "$INPUT"
    python verify.py ../../.. --hash-only

The first browser command should reproduce the initial focus failure. The verifier copies only two hash-checked assets into a temporary directory, applies the supplement there and checks the exact result before testing. It refuses the stale repository root in the last command. No deployment artifact is produced. A mismatch requires a manual source comparison. Never refresh the hashes merely to accept a new capture.

Only offline behavior can be graded. Preserve the release hold, rollback 692d9cc3 and the provenance record in ../VERIFICATION-2026-12-19.md. Canonical source, actual assistive technology, Turnstile, backend idempotency, notification delivery and real uploads remain unverified.
