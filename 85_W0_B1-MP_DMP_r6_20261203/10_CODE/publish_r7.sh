#!/usr/bin/env bash
set -euo pipefail
W="/c/Projects/Agent_Workspace/SQS-THC_MVP_Workspace"
R83="$W/SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
DMP="$W/SST_PLP_PH01_W0_B1-MP_DMP_r6"
WT="C:/Projects/Agent_Workspace/SQS-THC_MVP_Workspace/_e8_publish_wt"
DEST_REL="85_W0_B1-MP_DMP_r6_20261203"
DEST="$WT/$DEST_REL"
PATFILE="/c/Projects/Agent_Workspace/API KEY/GITHUB-REPO_SHW097-4.txt"
# The PAT path contains a space, so it must not be expanded inside the helper string:
# export it once and let the helper read the environment.
export GH_PAT="$(cat "$PATFILE")"
CH='!f(){ test "$1" = get && { echo username=shw097-team; echo "password=$GH_PAT"; }; }; f'

echo "== fetch/reset =="
git -c credential.helper="$CH" -C "$WT" fetch --quiet origin main
git -C "$WT" reset --hard --quiet origin/main
FROM=$(git -C "$WT" rev-parse HEAD)
echo "from_commit=$FROM"

echo "== products =="
rm -rf "$DEST/products"; mkdir -p "$DEST/products"
cp "$R83"/products/*.md "$DEST/products/"
mkdir -p "$DEST/90_SUPERSEDED/products"
cp "$R83"/90_SUPERSEDED/products/*.md "$DEST/90_SUPERSEDED/products/"

echo "== index + closeout =="
cp "$R83/60_CLOSEOUT/PRODUCTS.json" "$DEST/60_CLOSEOUT/"
cp "$DMP/60_CLOSEOUT/STATUS_R7_FUNC_B8_CONTROLS.md" "$DEST/60_CLOSEOUT/"
cp "$DMP/60_CLOSEOUT/HANDOFF_DMP_r6.md" "$DEST/60_CLOSEOUT/"

echo "== verify layer: retire the stale pinned set, add the current one =="
mkdir -p "$DEST/30_VERIFY/90_SUPERSEDED"
for f in B7_EXACT_SET_V3.rev2.json B7_EXACT_SET_V3_POST.json; do
  [ -f "$DEST/30_VERIFY/$f" ] && mv "$DEST/30_VERIFY/$f" "$DEST/30_VERIFY/90_SUPERSEDED/${f%.json}_bound_B6v2_B7v4.json"
done
cp "$DMP/30_VERIFY/B7_EXACT_SET_V3.POST_CURRENT.json" \
   "$DMP/30_VERIFY/B7_EXACT_SET_V3.POST_V6.json" \
   "$DMP/30_VERIFY/SELFTEST_B7_V3.POST_CURRENT.json" \
   "$DMP/30_VERIFY/SELFTEST_B7_V3.POST_V6.json" \
   "$DMP/30_VERIFY/B4_FUNC_PROBE.json" \
   "$DMP/30_VERIFY/B8_CONTROL_CHECK.json" \
   "$DMP/30_VERIFY/B7_V6_BUILD.json" "$DEST/30_VERIFY/"

echo "== signed receipt =="
mkdir -p "$DEST/40_OPS"
cp "$DMP/40_OPS/A6-B7COMMIT-V6-20261203-01.signed.json" "$DEST/40_OPS/"

echo "== manifest =="
python - "$DEST" "$DEST_REL" <<'PY'
import hashlib, json, os, sys
root, wave = sys.argv[1], sys.argv[2]
rows = []
for dp, _, fs in os.walk(root):
    for f in sorted(fs):
        if f == "PUBLISH_MANIFEST.json":
            continue
        p = os.path.join(dp, f)
        b = open(p, "rb").read()
        rows.append({"path": os.path.relpath(p, root).replace("\\", "/"),
                     "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})
rows.sort(key=lambda r: r["path"])
json.dump({"wave": wave, "round": 8, "files": len(rows), "members": rows},
          open(os.path.join(root, "PUBLISH_MANIFEST.json"), "w", encoding="utf-8", newline="\n"),
          ensure_ascii=False, indent=1)
prods = [r for r in rows if r["path"].startswith("products/")]
idx = json.load(open(os.path.join(root, "60_CLOSEOUT", "PRODUCTS.json"), encoding="utf-8"))
cur = {c["name"]: c["sha256"] for c in idx["current"]}
by_name = {os.path.basename(r["path"]): r["sha256"] for r in prods}
assert len(prods) == len(cur) == 5, (len(prods), len(cur))
for n, h in cur.items():
    assert by_name.get(n) == h, n
print(json.dumps({"manifest_files": len(rows), "products": len(prods),
                  "current_vs_dir": "5/5 sha match"}, ensure_ascii=False))
PY

echo "== commit/push =="
git -C "$WT" add -A "$DEST_REL"
git -C "$WT" -c user.name=shw097-team -c user.email=shw097-team@users.noreply.github.com \
  commit --quiet -m "W0 DMP r6 round 8: B7 v6 (hold_reason_rule committed under A6-B7COMMIT-V6-20261203-01); index current 5/5; stale exact-set set retired to 30_VERIFY/90_SUPERSEDED; B4 func probe + B8 control check + STATUS_R7"
git -c credential.helper="$CH" -C "$WT" push --quiet origin HEAD:main
TO=$(git -C "$WT" rev-parse HEAD)
echo "{\"from_commit\":\"$FROM\",\"to_commit\":\"$TO\",\"fs_path\":\"$DEST\"}"
