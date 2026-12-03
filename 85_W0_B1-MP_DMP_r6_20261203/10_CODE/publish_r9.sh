#!/usr/bin/env bash
set -euo pipefail
W="/c/Projects/Agent_Workspace/SQS-THC_MVP_Workspace"
R83="$W/SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
DMP="$W/SST_PLP_PH01_W0_B1-MP_DMP_r6"
WT="C:/Projects/Agent_Workspace/SQS-THC_MVP_Workspace/_e8_publish_wt"
DEST_REL="85_W0_B1-MP_DMP_r6_20261203"
DEST="$WT/$DEST_REL"
export GH_PAT="$(cat "/c/Projects/Agent_Workspace/API KEY/GITHUB-REPO_SHW097-4.txt")"
CH='!f(){ test "$1" = get && { echo username=shw097-team; echo "password=$GH_PAT"; }; }; f'

git -c credential.helper="$CH" -C "$WT" fetch --quiet origin main
git -C "$WT" reset --hard --quiet origin/main
FROM=$(git -C "$WT" rev-parse HEAD)
echo "from=$FROM"

# full mirror: the published live layer must contain exactly what the local live layer contains,
# so a superseded receipt cannot survive remotely after being retired locally.
rm -rf "$DEST/10_CODE" "$DEST/30_VERIFY" "$DEST/40_OPS" "$DEST/60_CLOSEOUT" "$DEST/products" "$DEST/90_SUPERSEDED"
mkdir -p "$DEST/10_CODE" "$DEST/30_VERIFY/90_SUPERSEDED" "$DEST/40_OPS" "$DEST/60_CLOSEOUT" "$DEST/products" "$DEST/90_SUPERSEDED/products"

cp "$DMP"/10_CODE/*.py "$DMP"/10_CODE/*.sh "$DEST/10_CODE/"
rm -rf "$DEST/10_CODE/__pycache__"
cp "$DMP"/30_VERIFY/*.json "$DEST/30_VERIFY/"
cp "$DMP"/30_VERIFY/90_SUPERSEDED/*.json "$DMP"/30_VERIFY/90_SUPERSEDED/*.md "$DEST/30_VERIFY/90_SUPERSEDED/"
cp "$DMP"/40_OPS/*.signed.json "$DEST/40_OPS/"
cp -r "$DMP"/60_CLOSEOUT/. "$DEST/60_CLOSEOUT/"
cp "$R83"/products/*.md "$DEST/products/"
cp "$R83"/90_SUPERSEDED/products/*.md "$DEST/90_SUPERSEDED/products/"
cp "$R83"/60_CLOSEOUT/PRODUCTS.json "$DEST/60_CLOSEOUT/PRODUCTS.json"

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
json.dump({"wave": "85_W0_B1-MP_DMP_r6_20261203", "round": 12, "files": len(rows), "members": rows},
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
  commit --quiet -m "W0 B1-MP r5 round 12: hygiene + B7 v7 (A6-B7COMMIT-V7). Live verify layer reduced to one generation; 19 superseded receipts retired, 2 byte-duplicates removed; hold_reason_rule measured corrected 382->331 with a declared comparison rule; selftest receipts now pin their fixtures; index a6 backfilled"
git -c credential.helper="$CH" -C "$WT" push --quiet origin HEAD:main
echo "to=$(git -C "$WT" rev-parse HEAD)"
