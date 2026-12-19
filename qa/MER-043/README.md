# MER-043 • Browser evidence and transfer patches

Never merge or publish this repository as the live site. The handover identifies the separate Pages tree. These narrow changes target the public assets fetched from https://ii.sofritostudio.com/ and /assets/style.css, not the obsolete GitHub HTML. snapshot.sha256 identifies the captured inputs. Edge email obfuscation can vary. The note script preserves the source link. The CSS patch retains commit 76c795cd093455c35900f144ffbf8f517ab2d6b3.

From a disposable copy of the owned-intake source, set QA to the absolute directory of this evidence. Stop if the source or handlers differ. In an offline test environment with Chromium and Python Playwright installed

    git apply --check "$QA/ii-mobile.patch" "$QA/intake.patch"
    git apply "$QA/ii-mobile.patch" "$QA/intake.patch"
    python "$QA/receipt_note.py"
    python "$QA/intake_check.py" index.html assets/style.css

ii-before.log records the reopening failure on the intermediate receipt-copy correction. ii-test.log covers the combined fix. The form and its receipt now move together. An uncertain response gives the customer a retry and email fallback. An accepted receipt no longer promises email delivery. Reference values render as text. The combined patch reconstructed the tested HTML and CSS byte for byte on the captured inputs.

The browser test dispatches synthetic submit events and intercepts all network requests. It covers client behavior only. Native validation, real uploads, storage, quota, notifications, first-order eligibility, payment and fulfillment require independent verification against the actual deployment. Keep the existing fallback and rollback version.
