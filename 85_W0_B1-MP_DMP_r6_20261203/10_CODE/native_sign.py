#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Native detached signing: ssh-keygen -Y sign / -Y verify. Replaces the localhost broker path.

Modes
  selftest          prove the mechanism on a throwaway key in scratch (no secret involved):
                    POS sign+verify, and negative arms for tampered bytes, wrong namespace,
                    wrong principal, and a foreign key. A verifier that accepts any of those is
                    not a verifier.
  sign <payload>    sign a frozen payload with the Owner key, then verify it and emit a detached
                    receipt. Requires the key to be already unlocked (ssh-agent) — this program
                    never reads, stores or transmits a passphrase. If the key is locked it fails
                    closed with KEY_LOCKED and nothing is produced.
  verify <payload> <sig>   verify only.

Trust root: ~/.ssh/sst_allowed_signers, derived mechanically from the Owner's PUBLIC key.
Principal and namespace are declared constants; the candidate never supplies its own trust root.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SSH = "ssh-keygen"
KEY = Path(os.path.expanduser("~/.ssh/sst_owner_ed25519"))
ALLOWED = Path(os.path.expanduser("~/.ssh/sst_allowed_signers"))
PRINCIPAL = "sst-owner@sqs-thc"
NAMESPACE = "sst-a6"
W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
OUT = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "30_VERIFY"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def run(args, stdin_bytes=None):
    p = subprocess.run(args, input=stdin_bytes, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout, p.stderr.decode("utf-8", "replace")


def write_allowed(pub_path: Path, dest: Path = ALLOWED):
    """Mechanical: principal + the Owner's public key. Contains no secret."""
    pub = pub_path.read_text(encoding="utf-8").strip()
    dest.write_text(f"{PRINCIPAL} {pub}\n", encoding="utf-8", newline="\n")
    return dest


def sign(payload: Path, key: Path = KEY, ns: str = NAMESPACE):
    if not key.exists():
        return {"ok": False, "first_fail": "KEY_ABSENT", "key": str(key)}
    # Fail closed rather than prompt: -P "" would be a guess, and a tty prompt would hang.
    rc, _o, err = run([SSH, "-y", "-P", "", "-f", str(key)])
    if rc != 0:
        return {"ok": False, "first_fail": "KEY_LOCKED",
                "detail": "private key is passphrase-protected and no unlocked agent is available; "
                          "run `ssh-add ~/.ssh/sst_owner_ed25519` in your own shell, then retry",
                "stderr": err.strip()[:200]}
    sig = payload.with_suffix(payload.suffix + ".sig")
    rc, o, err = run([SSH, "-Y", "sign", "-f", str(key), "-n", ns, str(payload)])
    if rc != 0 or not sig.exists():
        return {"ok": False, "first_fail": "SIGN_FAILED", "stderr": err.strip()[:200]}
    return {"ok": True, "sig_path": str(sig)}


def verify(payload: Path, sig: Path, allowed: Path = ALLOWED, principal=PRINCIPAL,
           ns: str = NAMESPACE):
    rc, o, err = run([SSH, "-Y", "verify", "-f", str(allowed), "-I", principal, "-n", ns,
                      "-s", str(sig)], stdin_bytes=payload.read_bytes())
    return rc == 0, (o.decode("utf-8", "replace") + err).strip()


def selftest():
    arms = []
    d = Path(tempfile.mkdtemp(prefix="sshsig_"))
    try:
        k = d / "eph"
        rc, _o, err = run([SSH, "-q", "-t", "ed25519", "-N", "", "-C", "mechanism-selftest",
                           "-f", str(k)])
        if rc != 0:
            return {"verdict": "ENV_UNSUPPORTED", "stderr": err.strip()[:300]}, 1
        allowed = write_allowed(d / "eph.pub", d / "allowed")
        payload = d / "p.bin"
        payload.write_bytes(b'{"a":1,"b":"\\u4e2d\\u6587"}')
        s = sign(payload, key=k)
        arms.append({"id": "A00_POS", "pass": s.get("ok") and verify(payload, Path(s["sig_path"]),
                                                                     allowed)[0]})
        ok, _ = verify(payload, d / "p.bin.sig", allowed, ns="sst-wrong")
        arms.append({"id": "A01_WRONG_NAMESPACE", "pass": not ok})
        ok, _ = verify(payload, d / "p.bin.sig", allowed, principal="someone-else")
        arms.append({"id": "A02_WRONG_PRINCIPAL", "pass": not ok})
        tampered = d / "t.bin"
        tampered.write_bytes(payload.read_bytes() + b" ")
        ok, _ = verify(tampered, d / "p.bin.sig", allowed)
        arms.append({"id": "A03_TAMPERED_BYTES", "pass": not ok})
        k2 = d / "foreign"
        run([SSH, "-q", "-t", "ed25519", "-N", "", "-f", str(k2)])
        foreign_allowed = write_allowed(d / "foreign.pub", d / "allowed_foreign")
        ok, _ = verify(payload, d / "p.bin.sig", foreign_allowed)
        arms.append({"id": "A04_FOREIGN_TRUST_ROOT", "pass": not ok})
        ok, _ = verify(payload, d / "missing.sig", allowed)
        arms.append({"id": "A05_ABSENT_SIGNATURE", "pass": not ok})
    finally:
        subprocess.run(["rm", "-rf", str(d)])
    passed = sum(1 for a in arms if a["pass"])
    return {"schema": "SST.PH01.W0.NATIVE_SIGN.SELFTEST/1",
            "claim": "mechanism selftest on a throwaway key; proves the verifier discriminates",
            "principal": PRINCIPAL, "namespace": NAMESPACE,
            "passed": passed, "total": len(arms), "arms": arms,
            "verdict": "PASS" if passed == len(arms) else "FAIL"}, (0 if passed == len(arms) else 1)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    mode = argv[0]
    if mode == "selftest":
        res, rc = selftest()
        OUT.mkdir(parents=True, exist_ok=True)
        t = json.dumps(res, ensure_ascii=False, indent=1)
        tgt = OUT / "NATIVE_SIGN_SELFTEST.json"
        with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
            fh.write(t)
        for a in res.get("arms", []):
            print(("PASS " if a["pass"] else "FAIL ") + a["id"])
        print(res["verdict"], "%s/%s" % (res.get("passed"), res.get("total")), "->", tgt)
        return rc
    if mode == "trust-root":
        print(json.dumps({"allowed_signers": str(write_allowed(KEY.with_suffix(".ed25519.pub")
                                                             if False else Path(str(KEY) + ".pub"))),
                          "principal": PRINCIPAL, "namespace": NAMESPACE, "contains_secret": False},
                         ensure_ascii=False))
        return 0
    if mode == "sign" and len(argv) >= 2:
        payload = Path(argv[1])
        s = sign(payload)
        if not s.get("ok"):
            print(json.dumps(s, ensure_ascii=False))
            return 4
        ok, msg = verify(payload, Path(s["sig_path"]))
        rec = {"payload": str(payload), "payload_sha256": sha(payload.read_bytes()),
               "sig_path": s["sig_path"], "sig_sha256": sha(Path(s["sig_path"]).read_bytes()),
               "principal": PRINCIPAL, "namespace": NAMESPACE,
               "allowed_signers": str(ALLOWED), "verified": ok, "verify_msg": msg}
        print(json.dumps(rec, ensure_ascii=False, indent=1))
        return 0 if ok else 5
    if mode == "verify" and len(argv) >= 3:
        ok, msg = verify(Path(argv[1]), Path(argv[2]))
        print(json.dumps({"verified": ok, "msg": msg}, ensure_ascii=False))
        return 0 if ok else 5
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
