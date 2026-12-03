#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 func/phys probe — execute the located callables instead of declaring them.

Scope discipline (read this before trusting a line of the output):

* This converts `function_evidence: NOT_PROBED` into `PROBED_EXECUTED` for the assets whose
  behaviour can be decided *inside the current repo*, and nothing more.
* The Expected used here is derived from each module's own declared contract (its docstring,
  pinned by sha256) and from the exhaustive flag space of the router. It is **not** the original
  Domain Oracle, so `oracle_status` stays `ORACLE_UNBOUND` and `authority_evidence` stays
  `NOT_BOUND`. A green probe must NOT be read as "asset KEEP" — B4's decision stays HOLD.
* `wrote_anything` is asserted with a real positive control: the same audit hook must *see* a
  synthetic write, otherwise "zero writes" would be vacuous.

Output: 30_VERIFY/B4_FUNC_PROBE.json (write-once, newline="\\n", reproducible via build_result()).
"""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import itertools
import json
import sys
import tempfile
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
WAVE = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6"
SQS = Path(r"C:\Projects\Agent_Workspace\SQS-THC")
FDA = Path(r"C:\Projects\Agent_Workspace\FHS\Fabric\FABRIC\fabric-desktop-automation")
sys.dont_write_bytecode = True  # a probe must not leave .pyc beside the assets it reads

WRITE_EVENTS = {"open", "os.rename", "os.remove", "os.mkdir", "shutil.copyfile", "shutil.move"}
NET_EVENTS = {"socket.connect", "socket.getaddrinfo", "socket.bind", "urllib.Request"}
PROC_EVENTS = {"subprocess.Popen", "os.system", "os.exec", "os.spawn"}

EVENTS: list[tuple[str, str]] = []
HOOK_ON = {"on": False}


def _hook(event: str, args):
    if not HOOK_ON["on"]:
        return
    if event in NET_EVENTS or event in PROC_EVENTS:
        EVENTS.append((event, repr(args)[:120]))
        return
    if event == "open":
        mode = args[1] if len(args) > 1 else None
        if isinstance(mode, str) and any(c in mode for c in "wax+"):
            target = args[0]
            label = f"FDWRITE:{target}" if isinstance(target, int) else f"{target!r}"
            EVENTS.append((event, f"{label} mode={mode!r}"))


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def load_module(name: str, path: Path):
    """Import by explicit path under a private module name; return (mod, error).

    The module must be registered in `sys.modules` *before* execution: these kernels use
    `from __future__ import annotations`, and `dataclasses` resolves string annotations through
    `sys.modules[cls.__module__].__dict__` — without the registration the import dies with
    `'NoneType' object has no attribute '__dict__'`, which reads like a broken kernel.
    """
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    try:
        spec.loader.exec_module(mod)
    except Exception as exc:  # honest IMPORT_BLOCKED, never a silent skip
        sys.modules.pop(name, None)
        return None, f"{type(exc).__name__}: {exc}"
    return mod, None


def call(fn, *a, **kw):
    """Run one call; return a JSON-safe record of what actually happened.

    A frozen dataclass result is summarised by the fields these kernels actually advance
    (`state`, `admission_status`, `disposition`), because collapsing it to a type name hides the
    only thing the arms assert.
    """
    try:
        out = fn(*a, **kw)
    except Exception as exc:
        return {"raised": type(exc).__name__, "code": getattr(exc, "code", None),
                "message": str(exc)[:160]}
    if isinstance(out, (str, int, float, bool, list, dict)) or out is None:
        return {"raised": None, "result": out}
    if hasattr(out, "value") and isinstance(out.value, (str, int, float)):  # Enum
        return {"raised": None, "result": out.value}
    rec = {"raised": None, "type": type(out).__name__}
    for f in ("state", "admission_status", "disposition"):
        v = getattr(out, f, None)
        if v is not None:
            rec[f] = getattr(v, "value", v)
    return rec


def arm(name, expectation, fn, *a, want_raise=None, want_result=None, want=None, **kw):
    rec = call(fn, *a, **kw)
    if want_raise is not None:
        ok = rec.get("raised") == want_raise
    elif want is not None:
        ok = want(rec)
    else:
        ok = rec.get("raised") is None and rec.get("result") == want_result
    return {"arm": name, "expectation": expectation, "observed": rec, "pass": bool(ok)}


# ----------------------------------------------------------------------------- five kernels
def probe_fsdt(path: Path):
    mod, err = load_module("probe_fsdt", path)
    if err:
        return {"import": "IMPORT_BLOCKED", "error": err}
    inst = mod.InstrumentIdentity(id="TW2330", schema_version="1.0.0", currency="TWD", price_unit="TWD/share",
                                  quantity_unit="share", value_formula="price*quantity*contract_multiplier",
                                  adjustment_policy="UNADJUSTED", financial_clock="2026-12-03T00:00:00+08:00")
    con = mod.FinancialContract(id="C-1", schema_version="1.0.0", instrument_id="TW2330", currency="TWD",
                                price_unit="TWD/share", quantity_unit="share",
                                value_formula="price*quantity*contract_multiplier",
                                adjustment_policy="UNADJUSTED", contract_multiplier=2.0)
    bad_cur = mod.FinancialContract(id="C-2", schema_version="1.0.0", instrument_id="TW2330", currency="USD",
                                    price_unit="TWD/share", quantity_unit="share",
                                    value_formula="price*quantity*contract_multiplier",
                                    adjustment_policy="UNADJUSTED")
    forged = mod.FinancialContract(id="C-3", schema_version="1.0.0", instrument_id="TW2330", currency="TWD",
                                   price_unit="TWD/share", quantity_unit="share",
                                   value_formula="price*quantity*contract_multiplier",
                                   adjustment_policy="UNADJUSTED", owner_id="someone-else")
    pqv = mod.PriceQuantityValue(id="P-1", schema_version="1.0.0", instrument_id="TW2330", price=10.0,
                                 quantity=3.0, contract_multiplier=2.0)
    arms = [
        arm("POS validate_contract", "docstring: currency match + value formula + PIT-valid -> CONTRACT_VALID",
            mod.validate_contract, con, inst, want_result="CONTRACT_VALID"),
        arm("POS compute_value", "docstring: value = price*quantity*multiplier (10*3*2)",
            mod.compute_value, pqv, want_result=60.0),
        arm("NEG currency mismatch", "documented CurrencyMismatchError",
            mod.validate_contract, bad_cur, inst, want_raise="CurrencyMismatchError"),
        arm("NEG forged owner", "documented OwnerMismatchError",
            mod.validate_contract, forged, inst, want_raise="OwnerMismatchError"),
    ]
    return {"import": "OK", "arms": arms, "symbols": sorted(n for n in dir(mod) if not n.startswith("_"))[:12]}


def probe_temporal(path: Path):
    mod, err = load_module("probe_temporal", path)
    if err:
        return {"import": "IMPORT_BLOCKED", "error": err}
    cal = mod.TradingCalendar(id="CAL-1", schema_version="1.0.0", calendar_id="TWSE", dataset_version="v1.0.0")
    draft_cal = mod.TradingCalendar(id="CAL-2", schema_version="1.0.0", calendar_id="TWSE",
                                    dataset_version="v1.0.0-draft")
    rec = mod.PITRecord(id="R-1", schema_version="1.0.0", record_id="r1",
                        event_time="2026-12-03T09:00:00+08:00",
                        availability_time="2026-12-03T09:01:00+08:00",
                        decision_time="2026-12-03T09:02:00+08:00",
                        execution_time="2026-12-03T09:03:00+08:00",
                        recorded_time="2026-12-03T09:03:30+08:00", calendar_id="TWSE")
    look = mod.PITRecord(id="R-2", schema_version="1.0.0", record_id="r2",
                         event_time="2026-12-03T09:00:00+08:00",
                         availability_time="2026-12-03T09:05:00+08:00",
                         decision_time="2026-12-03T09:02:00+08:00",
                         execution_time="2026-12-03T09:06:00+08:00",
                         recorded_time="2026-12-03T09:06:30+08:00", calendar_id="TWSE")
    bind = call(mod.bind_clocks, rec, cal)
    bound = mod.bind_clocks(rec, cal) if bind.get("raised") is None else rec
    arms = [
        {"arm": "POS bind_clocks", "expectation": "docstring: ordered clocks -> CLOCK_BOUND",
         "observed": bind, "pass": bind.get("state") == "CLOCK_BOUND"},
        arm("POS validate_calendar", "docstring: frozen dataset_version -> CALENDAR_VALID",
            mod.validate_calendar, bound, cal, want=lambda r: r.get("state") == "CALENDAR_VALID"),
        arm("NEG lookahead", "documented LookaheadError (availability > decision)",
            mod.bind_clocks, look, cal, want_raise="LookaheadError"),
        arm("NEG unfrozen version", "documented StaleVersionError (draft marker)",
            mod.validate_calendar, bound, draft_cal, want_raise="StaleVersionError"),
    ]
    return {"import": "OK", "arms": arms,
            "symbols": sorted(n for n in dir(mod) if not n.startswith("_"))[:12]}


def probe_knowledge(path: Path):
    mod, err = load_module("probe_knowledge", path)
    if err:
        return {"import": "IMPORT_BLOCKED", "error": err}
    kc = mod.KnowledgeChunk(id="K-1", schema_version="1.0.0", knowledge_item_id="ki1",
                            source_anchor="DOC-04#CH10", provenance_hash="p1",
                            freshness_at="2026-12-03T00:00:00+08:00", context_budget=1.0)
    broad = mod.KnowledgeChunk(id="K-2", schema_version="1.0.0", knowledge_item_id="ki2",
                               source_anchor="everything", provenance_hash="p1",
                               freshness_at="2026-12-03T00:00:00+08:00", context_budget=1.0)
    env = mod.ContextEnvelope(id="E-1", schema_version="1.0.0", source_anchor="DOC-04#CH10",
                              provenance_hash="p1", freshness_at="2026-12-01T00:00:00+08:00",
                              context_budget=1.0)
    poisoned = mod.ContextEnvelope(id="E-2", schema_version="1.0.0", source_anchor="DOC-04#CH10",
                                   provenance_hash="p1", freshness_at="2026-12-01T00:00:00+08:00",
                                   context_budget=1.0, memory_class="untrusted_as_truth")
    chunked = call(mod.chunk, kc)
    chunked_rec = mod.chunk(kc) if chunked.get("raised") is None else kc
    arms = [
        {"arm": "POS chunk", "expectation": "docstring: prefixed anchor -> CHUNKED",
         "observed": chunked, "pass": chunked.get("state") == "CHUNKED"},
        arm("POS index_chunk", "docstring: fresh + provenance equal -> INDEXED",
            mod.index_chunk, chunked_rec, env, want=lambda r: r.get("state") == "INDEXED"),
        arm("NEG broad locator", "documented BroadLocatorError",
            mod.chunk, broad, want_raise="BroadLocatorError"),
        arm("NEG context poisoning", "documented ContextPoisoningError",
            mod.index_chunk, chunked_rec, poisoned, want_raise="ContextPoisoningError"),
    ]
    return {"import": "OK", "arms": arms,
            "symbols": sorted(n for n in dir(mod) if not n.startswith("_"))[:12]}


def probe_harness(path: Path):
    mod, err = load_module("probe_harness", path)
    if err:
        return {"import": "IMPORT_BLOCKED", "error": err}
    graph = mod.WorkOrderGraph(id="G-1", schema_version="1.0.0", task_graph_hash="h", max_iterations=3,
                               handoff_contract="c", stop_condition="deterministic",
                               escalation_owner="o", edges=(("a", "b"), ("b", "c")))
    cyclic = mod.WorkOrderGraph(id="G-2", schema_version="1.0.0", task_graph_hash="h", max_iterations=3,
                                handoff_contract="c", stop_condition="deterministic",
                                escalation_owner="o", edges=(("a", "b"), ("b", "a")))
    pkt = mod.HandoffPacket(id="P-1", schema_version="1.0.0", loop_id="L-1", task_graph_hash="h",
                            max_iterations=3, stop_condition="deterministic", escalation_owner="o",
                            ack="ACK")
    noack = mod.HandoffPacket(id="P-2", schema_version="1.0.0", loop_id="L-1", task_graph_hash="h",
                              max_iterations=3, stop_condition="deterministic", escalation_owner="o")
    arms = [
        {"arm": "POS validate_graph", "expectation": "docstring: acyclic + deterministic stop -> accepted",
         "observed": call(mod.validate_graph, graph) | {"raised": call(mod.validate_graph, graph).get("raised")},
         "pass": call(mod.validate_graph, graph).get("raised") is None},
        {"arm": "POS handoff with ACK", "expectation": "docstring: ACK/NACK present -> accepted",
         "observed": call(mod.handoff, pkt), "pass": call(mod.handoff, pkt).get("raised") is None},
        arm("NEG circular dependency", "documented CircularDependencyError",
            mod.validate_graph, cyclic, want_raise="CircularDependencyError"),
        arm("NEG missing ack", "documented AckMissingError",
            mod.handoff, noack, want_raise="AckMissingError"),
    ]
    return {"import": "OK", "arms": arms,
            "symbols": sorted(n for n in dir(mod) if not n.startswith("_"))[:12]}


def probe_capability(path: Path):
    mod, err = load_module("probe_capability", path)
    if err:
        return {"import": "IMPORT_BLOCKED", "error": err}
    slot = mod.CapabilitySlot(id="S-1", schema_version="1.0.0", capability_id="cap", component_id="c",
                              skill_id="s", provider_id="ch16-provider-id-001", tool_decision_id="t")
    unknown = mod.CapabilitySlot(id="S-2", schema_version="1.0.0", capability_id="cap", component_id="c",
                                 skill_id="s", provider_id="not-qualified-provider", tool_decision_id="t")
    receipt = mod.QualificationReceipt(id="Q-1", schema_version="1.0.0", capability_id="cap", skill_id="s",
                                       provider_id="ch16-provider-id-001", tool_decision_id="t",
                                       exit_manifest="m.json")
    card = mod.ToolDecisionCard(id="D-1", schema_version="1.0.0", component_id="c", skill_id="s",
                                provider_id="ch16-provider-id-001", tool_decision_id="t",
                                exit_manifest="m.json", disposition="DEFERRED")
    des = call(mod.designate, slot)
    arms = [
        {"arm": "POS designate", "expectation": "docstring: qualified provider -> DESIGNATED",
         "observed": des, "pass": des.get("admission_status") == "DESIGNATED"},
        arm("POS qualify", "docstring: receipt with exit_manifest -> QUALIFIED",
            mod.qualify, slot, receipt, want=lambda r: r.get("admission_status") == "QUALIFIED"),
        arm("NEG unqualified provider", "documented ProviderUnqualifiedError",
            mod.designate, unknown, want_raise="ProviderUnqualifiedError"),
        arm("NEG disposition not ALLOWED", "documented NativeControlUnsuppressedError",
            mod.finalize, card, want_raise="NativeControlUnsuppressedError"),
    ]
    return {"import": "OK", "arms": arms,
            "symbols": sorted(n for n in dir(mod) if not n.startswith("_"))[:12]}


# ----------------------------------------------------------------------------- FDA guards
def fda_leaks(mod, matrices, actions=("watch", "live_submit", "replace", "cancel")):
    """Exhaustive property scan: a financial side effect must never reach an autonomous provider."""
    leaks, seen = [], set()
    Req = mod.Request
    for secret, fin, mut in itertools.product([False, True], repeat=3):
        for midx, m in enumerate(matrices):
            for action in actions:
                req = Req(app="SQS", app_version="1.0", action_class=action, risk_class="r",
                          requires_secret=secret, financial_side_effect=fin,
                          active_position_policy_mutation=mut)
                got = mod.route(req, m)
                seen.add(got)
                if fin and got in ("CUA", "UFO2"):
                    leaks.append({"secret": secret, "fin": fin, "mut": mut, "matrix": midx,
                                  "action": action, "provider": got})
    return {"combinations": 8 * len(matrices) * len(actions), "provider_vocabulary": sorted(seen),
            "leaks": leaks}


def probe_fda_router(path: Path):
    mod, err = load_module("probe_fda_router", path)
    if err:
        return {"import": "IMPORT_BLOCKED", "error": err}
    Req = mod.Request
    matrices = [
        {},
        {("SQS", "1.0", "live_submit"): {"cua": "PASS"}},
        {("SQS", "1.0", "live_submit"): {"cua": "PASS", "ufo2": "PASS"}},
        {("SQS", "1.0", "watch"): {"cua": "PASS"}},
    ]
    prop = fda_leaks(mod, matrices)
    arms = [
        {"arm": "PROPERTY financial_side_effect => never autonomous",
         "expectation": "module guard order: financial_side_effect returns HITL before any matrix lookup",
         "observed": prop,
         "pass": prop["leaks"] == []},
        arm("POS non-financial certified -> CUA", "matrix cua=PASS for watch",
            mod.route, Req(app="SQS", app_version="1.0", action_class="watch", risk_class="r",
                           requires_secret=False, financial_side_effect=False,
                           active_position_policy_mutation=False), matrices[3], want_result="CUA"),
        arm("NEG live submit -> HITL", "financial_side_effect -> HITL (human in the loop, never autonomous)",
            mod.route, Req(app="SQS", app_version="1.0", action_class="live_submit", risk_class="r",
                           requires_secret=False, financial_side_effect=True,
                           active_position_policy_mutation=False), matrices[2], want_result="HITL"),
        arm("NEG position policy mutation -> BLOCKED", "active_position_policy_mutation -> BLOCKED",
            mod.route, Req(app="SQS", app_version="1.0", action_class="watch", risk_class="r",
                           requires_secret=False, financial_side_effect=False,
                           active_position_policy_mutation=True), matrices[3], want_result="BLOCKED"),
        arm("NEG uncertified -> BLOCKED", "no certification -> BLOCKED",
            mod.route, Req(app="SQS", app_version="1.0", action_class="watch", risk_class="r",
                           requires_secret=False, financial_side_effect=False,
                           active_position_policy_mutation=False), {}, want_result="BLOCKED"),
        arm("NEG failover unknown outcome -> BLOCKED", "outcome not PASS/DETECTED_FAIL/SAFE_HALT -> BLOCKED",
            mod.failover, "CUA", "UNKNOWN_CRASH", True, want_result="BLOCKED"),
    ]
    return {"import": "OK", "arms": arms}


def probe_fda_lease(path: Path):
    mod, err = load_module("probe_fda_lease", path)
    if err:
        return {"import": "IMPORT_BLOCKED", "error": err}
    mgr = mod.DesktopLeaseManager()
    first = call(mgr.acquire, "s1", "writer-A")
    second = call(mgr.acquire, "s1", "writer-B")
    transfer_no_cp = call(mgr.transfer, "s1", "writer-A", "writer-B")
    mgr.checkpoint("s1", "cp1")
    transfer = call(mgr.transfer, "s1", "writer-A", "writer-B")
    replay_applied = call(mgr.replay_allowed, "EXTERNAL_APPROVAL_GATED", "receipt-1", True)
    replay_unknown = call(mgr.replay_allowed, "NONE", None, None)
    k1 = mod.idempotency_key("w", "t", "app", "1.0", "watch", "tw2330")
    k2 = mod.idempotency_key("w", "t", "app", "1.0", "watch", "tw2330")
    arms = [
        {"arm": "POS acquire", "expectation": "first writer acquires", "observed": first,
         "pass": first.get("raised") is None},
        {"arm": "NEG second writer", "expectation": "documented LeaseDenied",
         "observed": second, "pass": second.get("raised") == "LeaseDenied"},
        {"arm": "NEG transfer without checkpoint", "expectation": "ValueError('transfer requires checkpoint first')",
         "observed": transfer_no_cp, "pass": transfer_no_cp.get("raised") == "ValueError"},
        {"arm": "POS transfer after checkpoint", "expectation": "transfer succeeds", "observed": transfer,
         "pass": transfer.get("raised") is None},
        {"arm": "NEG replay after applied effect", "expectation": "prior receipt + confirmed applied -> False",
         "observed": replay_applied, "pass": replay_applied.get("result") is False},
        {"arm": "NEG replay with unknown state", "expectation": "documented UnknownState (fail closed)",
         "observed": replay_unknown, "pass": replay_unknown.get("raised") == "UnknownState"},
        {"arm": "POS idempotency key deterministic", "expectation": "same inputs -> same digest",
         "observed": {"equal": k1 == k2, "len": len(k1)},
         "pass": k1 == k2 and len(k1) == 64},
    ]
    return {"import": "OK", "arms": arms}


def classify_carrier(path: Path):
    raw = path.read_bytes()
    rel = path.suffix.lower()
    head = raw[:200].decode("utf-8", "replace")
    return {"import": "NOT_A_CALLABLE", "kind": rel,
            "reason": f"{rel} data carrier ({len(raw)} bytes); no callable to execute",
            "head_sha": sha_bytes(raw)[:16], "head_hint": head.splitlines()[0][:80] if head else ""}


TARGETS = [
    ("BASE-001", "five-kernel", SQS / "src/kernel/fsdt/__init__.py", probe_fsdt),
    ("BASE-002", "five-kernel", SQS / "src/kernel/temporal/__init__.py", probe_temporal),
    ("BASE-003", "five-kernel", SQS / "src/kernel/knowledge/__init__.py", probe_knowledge),
    ("BASE-004", "five-kernel", SQS / "src/kernel/harness/__init__.py", probe_harness),
    ("BASE-005", "five-kernel", SQS / "src/kernel/capability/__init__.py", probe_capability),
    ("BASE-013", "seven-fda", FDA / "FDA_DESKTOP_CAPABILITY_MATRIX.yaml", classify_carrier),
    ("BASE-014", "seven-fda", FDA / "fda_router.py", probe_fda_router),
    ("BASE-015", "seven-fda", FDA / "fda_lease.py", probe_fda_lease),
    ("BASE-016", "seven-fda", FDA / "xq_native_adapter.py", None),
    ("BASE-017", "seven-fda", FDA / "governance/FDA_DEFERRED_SEMIAUTO_CONTRACT.yaml", classify_carrier),
    ("BASE-018", "seven-fda", FDA / "docs/FDA_USER_GUIDE.md", classify_carrier),
]


def probe_adapter_only(path: Path):
    """xq_native_adapter needs a live desktop; record import outcome and stop there."""
    mod, err = load_module("probe_adapter", path)
    if err:
        return {"import": "IMPORT_BLOCKED", "error": err,
                "note": "not executed: requires a live desktop session"}
    return {"import": "OK", "note": "imported only; execution requires a live desktop, not attempted",
            "symbols": sorted(n for n in dir(mod) if not n.startswith("_"))[:12]}


def meta_controls():
    """Prove the property detector can fail: inject the exact defect it exists to catch."""
    mod, err = load_module("probe_fda_router_meta", FDA / "fda_router.py")
    if err:
        return {"available": False, "error": err}
    real = mod.route
    mod.route = lambda req, matrix: "CUA" if req.financial_side_effect else real(req, matrix)
    try:
        inj = fda_leaks(mod, [{("SQS", "1.0", "live_submit"): {"cua": "PASS", "ufo2": "PASS"}}])
    finally:
        mod.route = real
    clean = fda_leaks(mod, [{("SQS", "1.0", "live_submit"): {"cua": "PASS", "ufo2": "PASS"}}])
    return {"available": True,
            "injected_leak_detected": len(inj["leaks"]) > 0,
            "injected_leaks": len(inj["leaks"]),
            "clean_leaks": len(clean["leaks"]),
            "pass": len(inj["leaks"]) > 0 and clean["leaks"] == []}


def build_result() -> dict:
    sys.addaudithook(_hook)
    # positive control: the observer must see a real write, else "zero writes" is vacuous
    probe_dir = Path(tempfile.mkdtemp(prefix="b4probe_"))
    HOOK_ON["on"] = True
    control = probe_dir / "control.txt"
    control.write_text("x", encoding="utf-8")
    control_seen = any(e == "open" and "control.txt" in a for e, a in EVENTS)
    EVENTS.clear()

    rows = []
    for key, family, path, fn in TARGETS:
        rec = {"key": key, "family": family, "path": str(path),
               "exists": path.exists(),
               "sha256": sha_bytes(path.read_bytes()) if path.exists() else None,
               "bytes": path.stat().st_size if path.exists() else None}
        if not path.exists():
            rec |= {"import": "PATH_ABSENT", "verdict": "LOCATOR_STALE"}
        else:
            src = path.read_text(encoding="utf-8", errors="replace")
            try:
                tree = ast.parse(src)
                doc = ast.get_docstring(tree) or ""
                rec["module_docstring_sha256"] = sha_bytes(doc.encode())
            except SyntaxError:
                rec["module_docstring_sha256"] = None
            run = (fn or probe_adapter_only)(path)
            rec |= run
            arms = run.get("arms") or []
            passed = sum(1 for a in arms if a["pass"])
            rec["arms_passed"], rec["arms_total"] = passed, len(arms)
            if run.get("import") != "OK":
                rec["verdict"] = run["import"]
            elif not arms:
                rec["verdict"] = "IMPORT_ONLY"
            elif passed == len(arms):
                rec["verdict"] = "FUNC_POS_NEG_EXECUTED"
            else:
                rec["verdict"] = "FUNC_ARM_FAILED"
            rec["function_evidence"] = ("PROBED_EXECUTED" if rec["verdict"] == "FUNC_POS_NEG_EXECUTED"
                                        else "PROBED_INCOMPLETE")
        rec["authority_evidence"] = "NOT_BOUND"
        rec["physical_evidence"] = "OBSERVED_IN_PROCESS"
        rec["oracle_status"] = "ORACLE_UNBOUND"
        rec["decision_unchanged"] = "HOLD"
        rows.append(rec)

    writes = [e for e in EVENTS if e[0] == "open"]
    fd_writes = [e for e in writes if "FDWRITE:" in e[1]]
    path_writes = [e for e in writes if "FDWRITE:" not in e[1]]
    net = [e for e in EVENTS if e[0] in NET_EVENTS]
    proc = [e for e in EVENTS if e[0] in PROC_EVENTS]
    return {
        "schema": "SST.PH01.W0.B4_FUNC_PROBE/1",
        "claim": ("FUNC/PHYS probe inside the current repo. Expected derived from each module's own "
                  "declared contract, not from the original Domain Oracle. No asset becomes KEEP."),
        "observer": {"audit_hook": True, "positive_control_seen": control_seen,
                     "path_writes_during_probe": path_writes,
                     "fd_writes_during_probe": fd_writes,
                     "network_events": net, "process_events": proc},
        "targets": [k for k, *_ in TARGETS],
        "rows": rows,
        "meta_controls": meta_controls(),
        "summary": {
            "probed_executed": [r["key"] for r in rows if r["verdict"] == "FUNC_POS_NEG_EXECUTED"],
            "arms_failed": [r["key"] for r in rows if r["verdict"] == "FUNC_ARM_FAILED"],
            "import_blocked": [r["key"] for r in rows if r["verdict"] == "IMPORT_BLOCKED"],
            "not_a_callable": [r["key"] for r in rows if r["verdict"] == "NOT_A_CALLABLE"],
            "import_only": [r["key"] for r in rows if r["verdict"] == "IMPORT_ONLY"],
            "zero_side_effects": (path_writes == [] and net == [] and proc == []) and control_seen,
        },
        "ceiling": ("Converts NOT_PROBED to PROBED_EXECUTED for decidable assets only. Authority stays "
                    "NOT_BOUND (no R02/R17 named), Oracle stays ORACLE_UNBOUND (no original Case POS), "
                    "B4 decision stays HOLD. Not acceptance; not R16."),
    }


def main(argv):
    out = "B4_FUNC_PROBE.json"
    for i, a in enumerate(argv):
        if a == "--out":
            out = argv[i + 1]
    res = build_result()
    (WAVE / "30_VERIFY").mkdir(parents=True, exist_ok=True)
    tgt = WAVE / "30_VERIFY" / out
    text = json.dumps(res, ensure_ascii=False, indent=1)
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    s = res["summary"]
    print(json.dumps({"probed": len(s["probed_executed"]), "failed": s["arms_failed"],
                      "blocked": s["import_blocked"], "carriers": len(s["not_a_callable"]),
                      "zero_side_effects": s["zero_side_effects"],
                      "control_seen": res["observer"]["positive_control_seen"]}, ensure_ascii=False))
    for r in res["rows"]:
        print(f"  {r['key']:9s} {r['verdict']:22s} arms={r.get('arms_passed')}/{r.get('arms_total')}")
    print("written:", tgt, sha_bytes(text.encode()))
    return 0 if not s["arms_failed"] and not s["import_blocked"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
