// POST /api/enquiry — Impossible Interiors enquiry endpoint.
// Contract: endpoint-storage-plan.md (site-mod package step 2, 2026-11-06),
// built 2026-11-08 under Joshua's feel-pass decision (DECISION-20261108).
//
// Sequence (the record is the conversion — never the click):
//   validate -> DURABLY RECORD (D1 insert commits) -> confirm (200).
// The client shows its success state ONLY on this endpoint's "accepted"
// response. Insert failure -> 503, no partial record, no success anywhere.
//
// Notification: the record carries notify_status ("pending" at insert).
// The notify leg itself is deliberately NOT wired here — it rides the
// Register 35 sender decision + $0-clearance evidence (plan section 1A);
// the enquiry never depends on it.
//
// Binding: env.ENQUIRY_DB — a D1 database ("ii-enquiries"), bound at
// enablement time; schema in migrations/0001_ii_enquiries.sql.

const SOURCE = "ii.sofritostudio.com enquiry form v1";
const MAX_PER_IP_PER_HOUR = 10;

function json(status, body) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}

function validEmail(v) {
  if (typeof v !== "string") return false;
  const s = v.trim();
  if (!s || s.length > 254) return false;
  if (/\s/.test(s) || (s.match(/@/g) || []).length !== 1) return false;
  return /.+@.+\..+/.test(s);
}

async function ipHash(request) {
  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(ip));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

export async function onRequestPost({ request, env }) {
  const ct = (request.headers.get("Content-Type") || "").toLowerCase();
  if (!ct.startsWith("application/json")) {
    return json(415, { status: "unsupported_media_type" });
  }
  if (!env || !env.ENQUIRY_DB) {
    // No store bound: the honest answer is unavailability, never acceptance.
    return json(503, { status: "unavailable" });
  }

  let body;
  try {
    body = await request.json();
  } catch {
    return json(422, { errors: { form: "That submission could not be read — check the fields and try again." } });
  }
  if (!body || typeof body !== "object") {
    return json(422, { errors: { form: "That submission could not be read — check the fields and try again." } });
  }

  // Honeypot: any value -> silent 200, no record, bots learn nothing.
  if (typeof body.company === "string" && body.company.trim() !== "") {
    return json(200, { status: "accepted" });
  }

  // Server-side validation governs (client checks are a courtesy).
  const errors = {};
  const email = typeof body.email === "string" ? body.email.trim() : "";
  const message = typeof body.message === "string" ? body.message.trim() : "";
  const name = typeof body.name === "string" ? body.name.trim() : "";
  if (!validEmail(email)) errors.email = "Enter the email we should reply to — a valid address, with an @ and a domain.";
  if (!message) errors.message = "Tell us in a line or two what you'd like transformed — this can't be empty.";
  else if (message.length > 1000) errors.message = "Keep it to a short message — a line or two is plenty.";
  if (name.length > 100) errors.name = "Name is longer than we can store — a shorter form is fine.";
  if (Object.keys(errors).length) return json(422, { errors });

  // Idempotency identity is always set server-side (plan AT-TRACK-1):
  // the client's per-form-load key when it sends a sane one, else ours.
  let key = request.headers.get("Idempotency-Key") || "";
  if (!/^[A-Za-z0-9-]{8,128}$/.test(key)) key = crypto.randomUUID();

  const db = env.ENQUIRY_DB;
  try {
    const existing = await db
      .prepare("SELECT id FROM ii_enquiries WHERE idempotency_key = ?")
      .bind(key)
      .first();
    if (existing) {
      return json(200, { status: "accepted", id: existing.id, duplicate: true });
    }

    // Per-IP soft cap (contract section 2), counted on a hash — no raw IPs stored.
    const hash = await ipHash(request);
    const hourAgo = new Date(Date.now() - 3600_000).toISOString();
    const recent = await db
      .prepare("SELECT COUNT(*) AS n FROM ii_enquiries WHERE ip_hash = ? AND created_at > ?")
      .bind(hash, hourAgo)
      .first();
    if (recent && recent.n >= MAX_PER_IP_PER_HOUR) {
      return json(429, { status: "slow_down" });
    }

    const id = crypto.randomUUID();
    await db
      .prepare(
        "INSERT INTO ii_enquiries (id, idempotency_key, created_at, email, name, message, source, notify_status, ip_hash) VALUES (?, ?, ?, ?, ?, ?, ?, 'pending', ?)"
      )
      .bind(id, key, new Date().toISOString(), email, name || null, message, SOURCE, hash)
      .run();
    // The insert has committed — only now is the enquiry accepted.
    return json(200, { status: "accepted", id });
  } catch (err) {
    // A UNIQUE race resolves as the duplicate it is; anything else is a
    // recording failure: 503, no partial record, no success state.
    if (String(err && err.message).includes("UNIQUE")) {
      try {
        const row = await db
          .prepare("SELECT id FROM ii_enquiries WHERE idempotency_key = ?")
          .bind(key)
          .first();
        if (row) return json(200, { status: "accepted", id: row.id, duplicate: true });
      } catch { /* fall through to 503 */ }
    }
    return json(503, { status: "unavailable" });
  }
}
