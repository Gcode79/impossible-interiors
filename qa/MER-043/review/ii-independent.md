# MER-040 / MER-043 independent QA

**Pass for tested client changes. Hold production sign-off.** Chromium 156.0.8078.79 with touch emulation, 568 px high. All requests intercepted locally. No real upload or message.

Run `python independent.py` from the evidence directory with patch, sha256sum, Playwright and Chromium. See independent.log. The script reverses pricing.patch on a temporary copy of live/assets/style.css and checks both original files against ii-qa/qa/MER-043/snapshot.sha256. Both matched. Compared live/home.html at 320 px with ii-verify/index.html at 320 and 375 px, each with its own CSS. Trigger header CTA, tap empty submit (blocked), fill synthetic fields and file, return malformed HTTP 200, close with Escape, reopen, retry without reselecting, return accepted QA-123, close and reopen again.

Captured page incorrectly denied recording, promised confirmation email on acceptance, then lost the receipt. Candidate gave an uncertain status and email link, retained the key on retry and displayed the reference after reopening. Receipt fit both screens. Page width equaled viewport. **Pricing fix verified.** The first comparison used an already patched stylesheet and measured only internal card overflow. The original card expanded beyond the viewport. At 320, 340 and 360 px the original document measured 374 px wide, with the pricing table ending at x=350. The candidate allows wrapping and document width matched all nine viewports (320, 340, 360, 375, 390, 719, 720, 768, 1280). At 320 the table now ends at x=276. Check actual fonts and long offers on devices.

## Remaining gates

- Reload regenerated the key on both versions. An edited photo on the same page still uses the original key by inspection. Verify server reconciliation for ambiguous responses, changed files, concurrent retries and refresh before claiming duplicate prevention. The fetch has no explicit timeout. Test a stalled connection and ensure check-by-email remains reachable.
- Receipt help address is plain text. Verify actual fallback routing, edge email decoding and accessibility with keyboard and screen reader. The surrounding card still promises 24 hours. Confirm fulfillment capacity.
- Confirm deployment source and rollback, then test controlled storage, reference lookup, notification delivery, limits, abuse controls, first-order eligibility and payment separately. No production behavior inferred.
