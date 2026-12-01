# SST_PLP_PH01_W0｜E7 HANDOFF

## 入口

- `30_VERIFY/E7_VERIFICATION.json`：3060/1385/2、B2 A6、DMP_r2、freeze drift。
- `30_VERIFY/CAUSE_COUNTS.json`：1387 非 PASS 的 cause 分佈。
- `30_VERIFY/W1_ADMISSION.json`：NOT_ADMITTED。

## 真值

```text
PASS 3060 / HOLD 1385 / FAIL 2
W0 = PARTIAL
W1 = NOT_ADMITTED
B2 A6 = delegated record, scope bounded
B3 DMP_r2 = A5 PASS, A6 absent -> HOLD
E5 freeze = 23/24 match; PUBLISH_RECORD drift
FIN_ORDER = DENY
```

## 不要

- 不要把 `hold_after=1387` 當 1387 個 HOLD（實際 1385＋2 FAIL）。
- 不要把 DMP_r2 的 A5 當 A6 或 B3 授權。
- 不要用 delegated A6 冒充人類簽章。
- 不要改 main／Current、不要自造 F03／R16。
