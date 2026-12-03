#!/usr/bin/env bash
set -euo pipefail
W="/c/Projects/Agent_Workspace/SQS-THC_MVP_Workspace"
R83="$W/SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
DMP="$W/SST_PLP_PH01_W0_B1-MP_DMP_r6"
WT="C:/Projects/Agent_Workspace/SQS-THC_MVP_Workspace/_e8_publish_wt"
DEST_REL="85_W0_B1-MP_DMP_r6_20261203"
DEST="$WT/$DEST_REL"
PATFILE="/c/Projects/Agent_Workspace/API KEY/GITHUB-REPO_SHW097-4.txt"
export GH_PAT="$(cat "$PATFILE")"
CH='!f(){ test "$1" = get && { echo username=shw097-team; echo "password=$GH_PAT"; }; }; f'

git -c credential.helper="$CH" -C "$WT" fetch --quiet origin main
git -C "$WT" reset --hard --quiet origin/main
FROM=$(git -C "$WT" rev-parse HEAD)
echo "from=$FROM"

mkdir -p "$DEST/products" "$DEST/10_CODE" "$DEST/30_VERIFY" "$DEST/40_OPS" "$DEST/60_CLOSEOUT" "$DEST/90_SUPERSEDED/products"

# products (current + superseded)
cp "$R83"/products/*.md "$DEST/products/"
cp "$R83"/90_SUPERSEDED/products/*.md "$DEST/90_SUPERSEDED/products/"

# code: full local set (this is the T1 drift repair)
cp "$DMP"/10_CODE/*.py "$DMP"/10_CODE/*.sh "$DEST/10_CODE/"
rm -rf "$DEST/10_CODE/__pycache__"

# verification layer: live files + superseded subdir
cp "$DMP"/30_VERIFY/*.json "$DEST/30_VERIFY/" 2>/dev/null || true
mkdir -p "$DEST/30_VERIFY/90_SUPERSEDED"
cp "$DMP"/30_VERIFY/90_SUPERSEDED/*.json "$DEST/30_VERIFY/90_SUPERSEDED/" 2>/dev/null || true
cp "$DMP"/30_VERIFY/90_SUPERSEDED/STATUS_SUPERSEDED.md "$DEST/30_VERIFY/90_SUPERSEDED/" 2>/dev/null || true

# ops receipts + closeout docs
cp "$DMP"/40_OPS/*.signed.json "$DEST/40_OPS/"
cp "$DMP"/60_CLOSEOUT/*.md "$DEST/60_CLOSEOUT/"
cp "$R83"/60_CLOSEOUT/PRODUCTS.json "$DEST/60_CLOSEOUT/"
cp "$R83"/60_CLOSEOUT/CLOSEOUT.md "$R83"/60_CLOSEOUT/HANDOFF.md "$DEST/60_CLOSEOUT/"

python - "$DEST" <<'PY'
import hashlib, json, os, sys
root = sys.argv[1]
rows = []
for dp, _, fs in os.walk(root):
    if "__pycache__" in dp:
        continue
    for f in sorted(fs):
        if f == "PUBLISH_MANIFEST.json":
            continue
        p = os.path.join(dp, f)
        b = open(p, "rb").read()
        rows.append({"path": os.path.relpath(p, root).replace("\\", "/"),
                     "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})
rows.sort(key=lambda r: r["path"])
json.dump({"wave": "85_W0_B1-MP_DMP_r6_20261203", "round": 10, "files": len(rows), "members": rows},
          open(os.path.join(root, "PUBLISH_MANIFEST.json"), "w", encoding="utf-8", newline="\n"),
          ensure_ascii=False, indent=1)
idx = json.load(open(os.path.join(root, "60_CLOSEOUT", "PRODUCTS.json"), encoding="utf-8"))
cur = {c["name"]: c["sha256"] for c in idx["current"]}
by = {os.path.basename(r["path"]): r["sha256"] for r in rows if r["path"].startswith("products/")}
assert len(by) == len(cur) == 5 and all(by.get(n) == h for n, h in cur.items()), "products/index drift"
print(json.dumps({"manifest_files": len(rows), "products": len(by), "current_vs_dir": "5/5"}, ensure_ascii=False))
PY

git -C "$WT" add -A "$DEST_REL"
git -C "$WT" -c user.name=shw097-team -c user.email=shw097-team@users.noreply.github.com \
  commit --quiet -m "W0 B1-MP r5 closeout: publish code+evidence generation (dmp_commit hardening, index-resolved B7 checker, B4 probe, B8 controls + A01-A16 matrix, F03 PD_PATCH proposal), closeout/handoff rewritten to current state"
git -c credential.helper="$CH" -C "$WT" push --quiet origin HEAD:main
echo "to=$(git -C "$WT" rev-parse HEAD)"
