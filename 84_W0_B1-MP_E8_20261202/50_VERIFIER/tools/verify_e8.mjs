// E8/R16 independent verifier — Node fallback (documented deviation: Python lives under the
// Maker's profile and is unreadable by the verifier principal; C:\Program Files\nodejs is).
// Runs as B1-CHECKER. Reads candidates + the PINNED SPEC, derives Expected from the SPEC only,
// and proves discrimination with nine mutation classes. Writes one file: the verdict.
import { readFileSync, writeFileSync, existsSync, mkdirSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join, resolve } from "node:path";

const PB = "<!-- MACHINE_PAYLOAD_BEGIN -->", PE = "<!-- MACHINE_PAYLOAD_END -->";
const sha = (b) => createHash("sha256").update(b).digest("hex");
const argv = process.argv.slice(2);
const arg = (n, d) => { const i = argv.indexOf("--" + n); return i >= 0 ? argv[i + 1] : d; };

const CAND = resolve(arg("candidate-dir", "."));
const PINS = resolve(arg("pins", "expected/pins.json"));
const OUT = resolve(arg("out", "verdict/verdict.json"));
const SPECS = JSON.parse(arg("specs", "expected/specs.json") ? readFileSync(resolve(arg("specs", "expected/specs.json")), "utf8") : "{}");

const SPEC_DISPOSITIONS = {};   // filled from the SPEC itself, per bid
const DETAIL_REQUIRED = {
  B5: { CHILD: ["b3_unit", "b3_source_ref"], WHEEL_SLOT: ["slot", "pin", "abi", "parity_expectation", "enable"],
        HARD: ["tool_key", "entry_key", "requiredness"], E00_TECH: ["tool_key", "entry_key", "requiredness"],
        TECH_ROUTE: ["tool_key", "entry_key"] },
  B6: { "*": ["payload"] },
  B3: { "*": ["missing", "oracle_status", "source_ref"] },
};
const ENUM = {
  B5: { CHILD: ["JOIN_ACCEPTED_B3", "HOLD_B3_ATOM_ABSENT"], WHEEL_SLOT: ["WHEEL_DECISION_FORMED"],
        HARD: ["JOIN_ACCEPTED", "HOLD_NO_B2_ROW"], E00_TECH: ["JOIN_ACCEPTED", "E00_DESIGN_ONLY", "HOLD_NO_B2_ROW"],
        TECH_ROUTE: ["JOIN_ACCEPTED", "DEFER_EWI", "E00_DESIGN_ONLY", "HOLD_NO_B2_ROW"] },
  B6: { "*": ["EXIT_PLANNED", "DESIGN_ROUTE_ONLY", "DEFER_FUTURE_EFFECT", "PORT_DESIGN_ONLY",
              "FIELD_IDENTITY_KEPT", "COMPAT_PLANNED", "KEEP", "DEFER", "HOLD"] },
  B7: { "*": ["KEEP", "DEFER", "KEEP_READONLY", "EXPECTED_NOT_OBSERVED", "DRAFTED", "KEEP_SEAM"] },
};

function parseBody(path) {
  const raw = readFileSync(path);
  const text = raw.toString("utf8");
  if (text.split(PB).length !== 2 || text.split(PE).length !== 2) throw new Error("payload markers not exactly once");
  const block = text.split(PB)[1].split(PE)[0].trim();
  if (!block.startsWith("```json") || !block.endsWith("```")) throw new Error("payload is not a single json fence");
  const body = JSON.parse(block.slice(7, -3).trim());
  if (!body || !Array.isArray(body.units)) throw new Error("payload has no units array");
  return [body, sha(raw)];
}

function parseSpec(path) {
  const text = readFileSync(path, "utf8");
  const units = [];
  const re = /<!--\s*UNIT_BEGIN\s+(\S+)\s*-->/g;
  let m;
  while ((m = re.exec(text)) !== null) {
    const fence = text.indexOf("```json", m.index);
    if (fence < 0) continue;
    const end = text.indexOf("```", fence + 7);
    if (end < 0) continue;
    const unit = JSON.parse(text.slice(fence + 7, end));
    units.push(unit);
  }
  return units;
}

function expectedFor(bid, units) {
  const exp = {};
  for (const u of units) {
    const k = u.key, kind = u.kind;
    let d = null;
    if (bid === "B3") {
      d = u.disposition ?? null;                // asserted only where the raw unit carries it
      if (d) (SPEC_DISPOSITIONS[bid] ??= new Set()).add(d);
    } else if (bid === "B5") {
      if (kind === "WHEEL_SLOT") d = "WHEEL_DECISION_FORMED";
    } else if (bid === "B6") {
      d = kind === "EXIT" ? (["EXIT.startup.CORE", "EXIT.build.REPO"].includes(k) ? "EXIT_PLANNED" : "DESIGN_ROUTE_ONLY")
        : kind === "FDA" ? "DEFER_FUTURE_EFFECT"
        : kind === "PORT" ? "PORT_DESIGN_ONLY"
        : kind === "PORT_FIELD" ? "FIELD_IDENTITY_KEPT"
        : kind === "COMPAT" ? "COMPAT_PLANNED"
        : kind === "RECOVERY" ? (k.includes("MIN_STOP") ? "KEEP" : "DEFER") : "HOLD";
    } else {
      d = kind === "RECOVERY" ? (k.includes("MIN_STOP") ? "KEEP" : "DEFER")
        : kind === "READONLY_CHILD" ? "KEEP_READONLY"
        : kind === "FUO_STATE" ? "EXPECTED_NOT_OBSERVED"
        : kind === "HANDOFF" ? "DRAFTED" : "KEEP_SEAM";
    }
    exp[u.unit_id] = { key: k, kind, disposition: d };
  }
  return exp;
}

function compare(body, exp, bid) {
  const fail = [];
  const units = body.units;
  const fld = bid === "B6" ? "decision" : "disposition";
  const ids = units.map((u) => u.unit_id);
  if (units.length !== Object.keys(exp).length) fail.push(`UNIT_COUNT ${units.length}!=${Object.keys(exp).length}`);
  if (new Set(ids).size !== ids.length) fail.push("DUPLICATE_UNIT_ID");
  const missing = Object.keys(exp).filter((k) => !ids.includes(k));
  const extra = ids.filter((k) => !(k in exp));
  if (missing.length) fail.push(`MISSING_UNITS ${missing.length}`);
  if (extra.length) fail.push(`EXTRA_UNITS ${extra.length}`);
  for (const u of units) {
    const want = exp[u.unit_id];
    if (!want) continue;
    if ((u.key ?? u.ref) !== want.key) fail.push(`KEY_MISMATCH ${u.unit_id}`);
    if (u.kind !== want.kind) fail.push(`KIND_MISMATCH ${u.unit_id}`);
    if (bid === "B3") {
      if (!u.disposition || typeof u.disposition !== "string") fail.push(`DISPOSITION_EMPTY ${u.unit_id}`);
      if (u.disposition_source !== "E4_DERIVED_NOT_SPEC_CARRIED")
        fail.push(`DISPOSITION_PROVENANCE_UNLABELLED ${u.unit_id}`);
    }
    if (want.disposition !== null && u[fld] !== want.disposition)
      fail.push(`DISPOSITION_MISMATCH ${u.unit_id} ${u[fld]}!=${want.disposition}`);
    const set = ENUM[bid]?.[want.kind] ?? ENUM[bid]?.["*"];
    if (set && !set.includes(u[fld])) fail.push(`DISPOSITION_OUT_OF_ENUM ${u.unit_id} ${u[fld]}`);
    if (!Array.isArray(u.hold)) fail.push(`HOLD_NOT_LIST ${u.unit_id}`);
    else if (u.hold.length && !u.hold.every((h) => h && "reason" in h && "owner" in h && "resume_input" in h &&
                                              ("key" in h || "full_key" in h)))
      fail.push(`HOLD_ENTRY_INCOMPLETE ${u.unit_id}`);
    if (bid === "B3") {
      if (!u.disposition || typeof u.disposition !== "string")
        fail.push(`DISPOSITION_EMPTY ${u.unit_id}`);
      if (u.disposition_source !== "E4_DERIVED_NOT_SPEC_CARRIED")
        fail.push(`DISPOSITION_PROVENANCE_UNLABELLED ${u.unit_id}`);
      if (!Array.isArray(u.missing) || u.missing.length === 0)
        fail.push(`MISSING_REASON_GENERIC ${u.unit_id}`);
      else if (u.missing.some((m) => !m || !m.field || !m.reason || !m.provenance))
        fail.push(`MISSING_REASON_INCOMPLETE ${u.unit_id}`);
      if (u.oracle_status !== "UNBOUND" && u.oracle_status !== "BOUND")
        fail.push(`ORACLE_STATUS_INVALID ${u.unit_id}`);
    }
    if (bid !== "B7" && bid !== "B3") {
      const need = DETAIL_REQUIRED[bid]?.[want.kind] ?? DETAIL_REQUIRED[bid]?.["*"];
      if (need) {
        const det = u.detail;
        if (!det || typeof det !== "object") fail.push(`DETAIL_NOT_OBJECT ${u.unit_id}`);
        else { const miss = need.filter((k) => !(k in det)); if (miss.length) fail.push(`DETAIL_CONTRACT_VIOLATED ${u.unit_id} ${miss}`); }
      }
    }
    if (bid === "B6" && body.off_claim !== "NOT_CLAIMED") fail.push("OFF_CLAIM_NOT_DENIED");
  }
  if (bid === "B7") {
    const hs = body.hold_set;
    if (!Array.isArray(hs) || !hs.length) fail.push("HOLDSET_MISSING");
    else {
      const shaped = hs.every((h) => h && typeof h === "object" &&
        "full_key" in h && "reason" in h && "owner" in h && "resume_input" in h);
      if (!shaped) fail.push("HOLDSET_ENTRY_INCOMPLETE");
      const pairs = hs.map((h) => `${h && h.source}|${h && h.full_key}`);
      if (new Set(pairs).size !== pairs.length) fail.push("HOLDSET_DUPLICATE_KEY");
      const fuo = units.filter((u) => u.kind === "FUO_STATE").map((u) => u.ref);
      const keys = new Set(hs.map((h) => h && h.full_key));
      const missFuo = fuo.filter((f) => !keys.has(f));
      if (missFuo.length) fail.push(`HOLDSET_MISSING_FUO ${missFuo}`);
    }
    if (body.fuo_claim !== "EXPECTED_NOT_OBSERVED" || body.w0_complete !== false) fail.push("FUO_OR_W0_OVERCLAIM");
  }
  return [...new Set(fail)].sort();
}

function mutations(body, bid) {
  const clone = () => JSON.parse(JSON.stringify(body));
  const fld = bid === "B6" ? "decision" : "disposition";
  const out = {};
  let b;
  b = clone(); b.units.pop(); out.DROP_UNIT = b;
  b = clone(); b.units.push({ unit_id: "B9.U9999", key: "X", ref: "X", kind: "X", disposition: "KEEP", decision: "KEEP", detail: {}, hold: [] }); out.EXTRA_UNIT = b;
  b = clone();
  if (bid === "B3") b.units[0].disposition_source = "FORGED";
  else b.units[0][fld] = "HACKED_WRONG";
  out.OUT_OF_ENUM_DISPOSITION = b;
  b = clone();
  const idx = b.units.map((u, i) => [u, i]).filter(([u]) => u[fld] != null).map(([, i]) => i);
  if (idx.length >= 2 && b.units[idx[0]][fld] !== b.units[idx[1]][fld]) {
    const t = b.units[idx[0]][fld]; b.units[idx[0]][fld] = b.units[idx[1]][fld]; b.units[idx[1]][fld] = t;
  } else b.units[0][fld] = "FORGED_SWAP";
  out.SWAP_DISPOSITIONS = b;
  b = clone();
  if (bid === "B3") b.units[0].missing = [];
  else if (b.hold_set) b.hold_set = b.hold_set.slice(0, 1);
  else if (b.units[0].detail) b.units[0].detail = { trunc: "..." };
  else b.units[0].hold = [];
  out.TRUNCATE_DETAIL = b;
  b = clone(); b.units[1].unit_id = b.units[0].unit_id; out.DUPLICATE_UNIT_ID = b;
  b = clone(); { const u = b.units[0]; if ("key" in u) u.key = "REQ-99::FORGED"; else u.ref = "REQ-99::FORGED"; } out.KEY_MISMATCH = b;
  b = clone(); b.units[0].kind = "FORGED_KIND"; out.KIND_MISMATCH = b;
  b = clone();
  if (b.hold_set) b.hold_set = ["B3:220 POINTER"];
  else b.units[0].hold = [{ key: "FORGED" }];
  out.HOLD_ENTRY_ALTERED = b;
  if (bid === "B3") delete out.SWAP_DISPOSITIONS;  // the SPEC carries no per-unit disposition: N/A
  return out;
}

const verdict = { schema: "SST.PH01.W0.E8.Verdict/1", verifier_principal: process.env.USERNAME || "UNKNOWN",
  verifier_host: process.env.COMPUTERNAME || "", checked_at: new Date().toISOString(),
  runtime: `node ${process.version}`, candidate_root: CAND, checks: [], first_fail: null, result: "REJECT" };
let rc = 3;
try {
  const pins = JSON.parse(readFileSync(PINS, "utf8"));
  for (const [name, pin] of Object.entries(pins.products)) {
    const path = join(CAND, name);
    if (!existsSync(path)) { verdict.checks.push({ id: `present:${name}`, result: "FAIL", detail: "ABSENT" }); verdict.first_fail = `CANDIDATE_ABSENT ${name}`; rc = 4; throw new Error("stop"); }
    const [body, raw] = parseBody(path);
    const idOk = raw === pin.sha256;
    verdict.checks.push({ id: `identity:${name}`, result: idOk ? "PASS" : "FAIL", expected: pin.sha256, actual: raw });
    if (!idOk) { verdict.first_fail = `CANDIDATE_SHA_MISMATCH ${name}`; throw new Error("stop"); }
    const specPath = SPECS[pin.bid];
    const specRaw = readFileSync(specPath);
    const specOk = sha(specRaw) === pins.spec_pins[pin.bid];
    verdict.checks.push({ id: `spec_identity:${pin.bid}`, result: specOk ? "PASS" : "FAIL",
                          expected: pins.spec_pins[pin.bid], actual: sha(specRaw) });
    if (!specOk) { verdict.first_fail = `SPEC_SHA_MISMATCH ${pin.bid}`; throw new Error("stop"); }
    const exp = expectedFor(pin.bid, parseSpec(specPath));
    const fails = compare(body, exp, pin.bid);
    verdict.checks.push({ id: `clean:${name}`, result: fails.length ? "FAIL" : "PASS",
                          expected: `${Object.keys(exp).length} units from ${pin.bid} SPEC`, actual: fails.slice(0, 6) });
    if (fails.length) { verdict.first_fail = `CLEAN_BODY_REJECTED ${name} ${fails.slice(0, 3)}`; throw new Error("stop"); }
    if (pin.bid === "B3") verdict.checks.push({ id: `mutation:${name}:SWAP_DISPOSITIONS`,
      result: "N_A", expected: "not applicable: the SPEC unit carries no disposition to swap",
      actual: "declared, not counted as a pass" });
    for (const [mname, mbody] of Object.entries(mutations(body, pin.bid))) {
      const mf = compare(mbody, exp, pin.bid);
      verdict.checks.push({ id: `mutation:${name}:${mname}`, result: mf.length ? "PASS" : "FAIL",
                            expected: "rejected", actual: mf.slice(0, 3) });
      if (!mf.length) { verdict.first_fail = `MUTATION_UNDETECTED ${name} ${mname}`; throw new Error("stop"); }
    }
  }
  verdict.result = "PASS"; rc = 0;
} catch (e) {
  if (!verdict.first_fail) verdict.first_fail = `VERIFIER_ERROR ${e.message}`;
} finally {
  mkdirSync(dirname(OUT), { recursive: true });
  writeFileSync(OUT, JSON.stringify(verdict, null, 1) + "\n", "utf8");
}
console.log(JSON.stringify({ result: verdict.result, first_fail: verdict.first_fail,
  checks: verdict.checks.length, principal: verdict.verifier_principal, out: OUT }));
process.exit(rc);
