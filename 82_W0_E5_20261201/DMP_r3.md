# SST_PLP_PH01_W0_B1-DMP_r3｜B3 語義修正暨 typed join

> 性質：DMP 第三包（r3）。**不採納 DMP_r2**；本包修正 r2 的欄位錯置，並補 11 Child predicate／Oracle 與 B2→B3 join。
> 基線：B3 SPEC `c1c9c532…`；r2 保留為歷史（365 Unit mapping 成果不刪）。
> 生成：`10_CODE/e5/dmp_r3.py`；A5 機械核：`A5_MECHANICAL_r3.json`。

## 1｜r2 → r3 修正的語義錯置

| 項 | r2 錯 | r3 正 | 依據 |
|---|---|---|---|
| H1_ROUTE Reader | 取 parts[5]（delta class） | **parts[6]（reader）**；admission=parts[7] | payload 實測：`['528','','PLP-00','148',title,'PH01_PRIMARY…','E00 trace… OriginalReader…','NO_ORIGINAL_ACCEPTANCE','']` |
| CAP 類 BEHAVIOR_ROUTE | 只認 3 欄陣列 | 由複合 cell 取 `SourceRequiredness=`、`Consumer/原Owner=` | `CAP:CAP-FIN` payload 實文 |
| Requiredness vs Applicability | 混用同一欄 | 分欄；Applicability 取 `原PH/W`、delta class、locator 的 `E0x` | 同上 |
| Route vs Admission | 未分 | Route 取 `payload[5]`／seam 的 producer→consumer；Admission 取 `NO_ORIGINAL_ACCEPTANCE`／`UNRATIFIED` 等 token | 同上 |
| 104 NOT_IN_PAYLOAD | 未追 | 改由 **resolved W0M span** 第二軌抽取；仍缺者才 NOT_IN_PAYLOAD | span 原文 |

## 2｜逐 kind 覆蓋（r3）

| kind | units | 仍 NOT_IN_PAYLOAD（owner） |
|---|---:|---:|
| AUTHORITY_SEAM | 5 | 0 |
| BEHAVIOR_ROUTE | 73 | 21 |
| CHILD | 11 | 0 |
| CHILD_ROUTE | 90 | 0 |
| DOC_BRIDGE | 92 | 0 |
| H1_ROUTE | 81 | 0 |
| PROTECTED | 11 | 0 |
| RECOVERY | 2 | 0 |

合計 365 unit；仍缺 Owner 21。

## 3｜B2→B3 typed join

- Child keys：11；B2 tool keys：1447；**exact join 11**。
- 規則：只接受完全相同的 REQ id；模糊／basename 比對一律拒絕；miss 具名列出。
- 缺：[]

## 4｜11 個 Child 的獨立 predicate／Oracle

| Child | Predicate（原義） | Oracle span | cases |
|---|---|---|---|
| `REQ-01::AUTHOR-SPLIT-01` | 原 Namespace-qualified OriginalID 精確相等，不能只比尾碼。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L294–310 | 4 |
| `REQ-01::AUTHOR-SPLIT-02` | 重讀來源 bytes 的完整 SHA256 與 pin 相等。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L311–327 | 4 |
| `REQ-01::AUTHOR-SPLIT-03` | 1-based inclusive ClauseSpan 定位到同一原句，章 SHA 不能替代 ClauseSHA。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L328–344 | 4 |
| `REQ-01::AUTHOR-SPLIT-04` | Parent 引用同原需求族，不能以文件父標題抵補。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L345–361 | 4 |
| `REQ-01::AUTHOR-SPLIT-05` | 每 RequiredChild 一對一可回查；未知原ID以 author_child_id 分欄。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L362–378 | 4 |
| `REQ-01::AUTHOR-SPLIT-06` | POS/NEG polarity 不互換，否定句保留拒錯方向。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L379–395 | 4 |
| `REQ-01::AUTHOR-SPLIT-07` | 原 Requiredness 完整保留；本輪偏好不撤 HARD。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L396–412 | 4 |
| `REQ-01::AUTHOR-SPLIT-08` | 保留原語義 Owner，角色提示不生新具權人。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L413–429 | 4 |
| `REQ-01::AUTHOR-SPLIT-09` | 每 Child 的 oracle_ref 指向本 Child 的可反證判準。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L430–446 | 4 |
| `REQ-01::AUTHOR-SPLIT-10` | CaseID 能反向回到同一 Child/SourceSHA/Scope。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L447–463 | 4 |
| `REQ-12::AUTHOR-SPLIT-02` | DRAFT 僅新作者 MD，不能覆寫 canonical。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L583–599 | 4 |

## 5｜逐 Unit 表（365 列）

| unit | kind | key | owner | reader | requiredness | applicability | admission | cases |
|---|---|---|---|---|---|---|---|---:|
| B3.U0001 | CHILD | `REQ-01::AUTHOR-SPLIT-01` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0002 | CHILD | `REQ-01::AUTHOR-SPLIT-02` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0003 | CHILD | `REQ-01::AUTHOR-SPLIT-03` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0004 | CHILD | `REQ-01::AUTHOR-SPLIT-04` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0005 | CHILD | `REQ-01::AUTHOR-SPLIT-05` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0006 | CHILD | `REQ-01::AUTHOR-SPLIT-06` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0007 | CHILD | `REQ-01::AUTHOR-SPLIT-07` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0008 | CHILD | `REQ-01::AUTHOR-SPLIT-08` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0009 | CHILD | `REQ-01::AUTHOR-SPLIT-09` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0010 | CHILD | `REQ-01::AUTHOR-SPLIT-10` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0011 | CHILD | `REQ-12::AUTHOR-SPLIT-02` | 原 Reader 及 B4,B5,B6,B7（僅設計） | Original Source | <LOCAL_PATH> | NOT_IN_PAYLOAD | UNRATIFIED | 4 |
| B3.U0012 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-00` | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PENDING Origin | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PEND | BY_ORIGINAL_CLAUSE | `PH00/01` / `P0-W00M/P1-W02M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0013 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-01` | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PENDING Origin | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PEND | BY_ORIGINAL_CLAUSE | `PH00/01` / `P0-W00M/P1-W02M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0014 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-02` | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PENDING Origin | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PEND | BY_ORIGINAL_CLAUSE | `PH00/01` / `P0-W00M/P1-W02M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0015 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-03` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0016 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-04` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo **PENDING O | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0017 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-05` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0018 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-06` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0019 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-07` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0020 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-08` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0021 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-09` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0022 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-10` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0023 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-11` | FDA/XQ/R13 Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | FDA/XQ/R13 Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W03M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0024 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-12` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0025 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-13` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0026 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-14` | GENIE/Port Consumer; 子條/效應 FirstFail/Undo **PENDING Original | GENIE/Port Consumer; 子條/效應 FirstFail/Undo **PENDIN | BY_ORIGINAL_CLAUSE | `PH03/04` / `P3-W00M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0027 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-15` | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo **PENDING O | Domain/R09/Research Reader; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0028 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-16` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo **PENDING O | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0029 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-17` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo **PENDING O | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0030 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-18` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo **PENDING O | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0031 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-19` | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PENDING Origin | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PEND | BY_ORIGINAL_CLAUSE | `PH00/01` / `P0-W00M/P1-W02M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0032 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-20` | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PENDING Origin | Source/PI orig Reader; 子條/效應 FirstFail/Undo **PEND | BY_ORIGINAL_CLAUSE | `PH00/01` / `P0-W00M/P1-W02M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0033 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-21` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo **PENDING O | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0034 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-22` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo **PENDING O | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0035 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-23` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo **PENDING O | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0036 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-24` | Original Receiver/Publisher; 子條/效應 FirstFail/Undo **PENDING  | Original Receiver/Publisher; 子條/效應 FirstFail/Undo  | BY_ORIGINAL_CLAUSE | `PH04` / `P4-W00M/P4-W04M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0037 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-25` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo **PENDING O | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0038 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-26` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo **PENDING O | Original PIPD/Repo/Checker; 子條/效應 FirstFail/Undo * | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0039 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-27` | FDA/XQ/R13 Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | FDA/XQ/R13 Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W03M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0040 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-28` | GENIE/Port Consumer; 子條/效應 FirstFail/Undo **PENDING Original | GENIE/Port Consumer; 子條/效應 FirstFail/Undo **PENDIN | BY_ORIGINAL_CLAUSE | `PH03/04` / `P3-W00M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0041 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-29` | Original Receiver/Publisher; 子條/效應 FirstFail/Undo **PENDING  | Original Receiver/Publisher; 子條/效應 FirstFail/Undo  | BY_ORIGINAL_CLAUSE | `PH04` / `P4-W00M/P4-W04M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0042 | DOC_BRIDGE | `SQS-ENG:DOC-00` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0043 | DOC_BRIDGE | `SQS-ENG:DOC-01` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0044 | DOC_BRIDGE | `SQS-ENG:DOC-02` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0045 | DOC_BRIDGE | `SQS-ENG:DOC-03` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0046 | DOC_BRIDGE | `SQS-ENG:DOC-04` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0047 | DOC_BRIDGE | `SQS-ENG:DOC-05` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0048 | DOC_BRIDGE | `SQS-ENG:DOC-06` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0049 | DOC_BRIDGE | `SQS-ENG:DOC-07` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0050 | DOC_BRIDGE | `SQS-ENG:DOC-08` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0051 | DOC_BRIDGE | `SQS-ENG:DOC-09` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0052 | DOC_BRIDGE | `SQS-ENG:DOC-10` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0053 | DOC_BRIDGE | `SQS-ENG:DOC-11` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0054 | DOC_BRIDGE | `SQS-ENG:DOC-12` | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Undo **PENDI | SQS Repo/Domain/Original Owner; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W02M/P2-W00M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0055 | DOC_BRIDGE | `TWICT-FSDT:DOC-00` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0056 | DOC_BRIDGE | `TWICT-FSDT:DOC-01` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0057 | DOC_BRIDGE | `TWICT-FSDT:DOC-02` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0058 | DOC_BRIDGE | `TWICT-FSDT:DOC-03` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0059 | DOC_BRIDGE | `TWICT-FSDT:DOC-04` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0060 | DOC_BRIDGE | `TWICT-FSDT:DOC-05` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0061 | DOC_BRIDGE | `TWICT-FSDT:DOC-06` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0062 | DOC_BRIDGE | `TWICT-FSDT:DOC-07` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0063 | DOC_BRIDGE | `TWICT-FSDT:DOC-08` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0064 | DOC_BRIDGE | `TWICT-FSDT:DOC-09` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0065 | DOC_BRIDGE | `TWICT-FSDT:DOC-10` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0066 | DOC_BRIDGE | `TWICT-FSDT:DOC-11` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0067 | DOC_BRIDGE | `TWICT-FSDT:DOC-12` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0068 | DOC_BRIDGE | `TWICT-FSDT:DOC-13` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0069 | DOC_BRIDGE | `TWICT-FSDT:DOC-14` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING OriginalRe | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0070 | DOC_BRIDGE | `TWICT-FSDT:DOC-15` | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **PENDING Ori | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **P | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0071 | DOC_BRIDGE | `TWICT-FSDT:DOC-16` | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **PENDING Ori | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **P | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0072 | DOC_BRIDGE | `TWICT-FSDT:DOC-17` | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **PENDING Ori | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **P | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0073 | DOC_BRIDGE | `TWICT-FSDT:DOC-18` | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **PENDING Ori | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **P | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0074 | DOC_BRIDGE | `TWICT-FSDT:DOC-19` | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **PENDING Ori | Repo/R13/Original Reader; 子條/效應 FirstFail/Undo **P | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0075 | DOC_BRIDGE | `TWICT-FSDT:DOC-20` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0076 | DOC_BRIDGE | `TWICT-FSDT:DOC-21` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0077 | DOC_BRIDGE | `TWICT-FSDT:DOC-22` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0078 | DOC_BRIDGE | `TWICT-FSDT:DOC-23` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0079 | DOC_BRIDGE | `TWICT-FSDT:DOC-24` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0080 | DOC_BRIDGE | `TWICT-FSDT:DOC-25` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0081 | DOC_BRIDGE | `TWICT-FSDT:DOC-26` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0082 | DOC_BRIDGE | `TWICT-FSDT:DOC-27` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0083 | DOC_BRIDGE | `TWICT-FSDT:DOC-28` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0084 | DOC_BRIDGE | `TWICT-FSDT:DOC-29` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING OriginalRea | Research/R16/SRE; 子條/效應 FirstFail/Undo **PENDING O | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0085 | DOC_BRIDGE | `TWICT-ECP:DOC-00` | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDING Origina | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDI | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0086 | DOC_BRIDGE | `TWICT-ECP:DOC-01` | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDING Origina | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDI | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0087 | DOC_BRIDGE | `TWICT-ECP:DOC-02` | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDING Origina | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDI | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0088 | DOC_BRIDGE | `TWICT-ECP:DOC-03` | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDING Origina | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDI | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0089 | DOC_BRIDGE | `TWICT-ECP:DOC-04` | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDING Origina | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDI | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0090 | DOC_BRIDGE | `TWICT-ECP:DOC-05` | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDING Origina | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDI | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0091 | DOC_BRIDGE | `TWICT-ECP:DOC-06` | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDING Origina | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDI | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0092 | DOC_BRIDGE | `TWICT-ECP:DOC-07` | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDING Origina | Financial Domain/R09; 子條/效應 FirstFail/Undo **PENDI | BY_ORIGINAL_CLAUSE | `PH01/02` / `P1-W01M/P2-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0093 | DOC_BRIDGE | `TWICT-ECP:DOC-08` | XQ/FDA/R13 World Reader; 子條/效應 FirstFail/Undo **PENDING Orig | XQ/FDA/R13 World Reader; 子條/效應 FirstFail/Undo **PE | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W03M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0094 | DOC_BRIDGE | `TWICT-ECP:DOC-09` | XQ/FDA/R13 World Reader; 子條/效應 FirstFail/Undo **PENDING Orig | XQ/FDA/R13 World Reader; 子條/效應 FirstFail/Undo **PE | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W03M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0095 | DOC_BRIDGE | `TWICT-ECP:DOC-10` | XQ/FDA/R13 World Reader; 子條/效應 FirstFail/Undo **PENDING Orig | XQ/FDA/R13 World Reader; 子條/效應 FirstFail/Undo **PE | BY_ORIGINAL_CLAUSE | `PH02/04` / `P2-W03M/P4-W01M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0096 | DOC_BRIDGE | `TWICT-ECP:DOC-11` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING OriginalRe | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0097 | DOC_BRIDGE | `TWICT-ECP:DOC-12` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING OriginalRe | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0098 | DOC_BRIDGE | `TWICT-ECP:DOC-13` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING OriginalRe | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0099 | DOC_BRIDGE | `TWICT-ECP:DOC-14` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING OriginalRe | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0100 | DOC_BRIDGE | `TWICT-ECP:DOC-15` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING OriginalRe | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH01/04` / `P1-W02M/P4-W03M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0101 | DOC_BRIDGE | `TWICT-ECP:DOC-16` | R16/R18/Publisher; 子條/效應 FirstFail/Undo **PENDING OriginalRe | R16/R18/Publisher; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH04` / `P4-W03M/P4-W04M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0102 | DOC_BRIDGE | `TWICT-ECP:DOC-17` | R16/R18/Publisher; 子條/效應 FirstFail/Undo **PENDING OriginalRe | R16/R18/Publisher; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH04` / `P4-W03M/P4-W04M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0103 | DOC_BRIDGE | `TWICT-ECP:DOC-18` | R16/R18/Publisher; 子條/效應 FirstFail/Undo **PENDING OriginalRe | R16/R18/Publisher; 子條/效應 FirstFail/Undo **PENDING  | BY_ORIGINAL_CLAUSE | `PH04` / `P4-W03M/P4-W04M` | PENDING_ORIGINAL_READER | 2 |
| B3.U0104 | H1_ROUTE | `PLP-00` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0105 | H1_ROUTE | `PLP-01` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0106 | H1_ROUTE | `PLP-02` | E08 | E08 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0107 | H1_ROUTE | `PLP-03` | E08 | E08 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0108 | H1_ROUTE | `PLP-04` | E00 | E00 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0109 | H1_ROUTE | `PLP-05` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0110 | H1_ROUTE | `PLP-06` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0111 | H1_ROUTE | `PLP-07` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0112 | H1_ROUTE | `PLP-08` | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | BY_ORIGINAL_CLAUSE | Host Fit | E04/E06 | 2 |
| B3.U0113 | H1_ROUTE | `PLP-09` | E05 | E05 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0114 | H1_ROUTE | `PLP-10` | WorkOrder 效果及恢復 | WorkOrder 效果及恢復 | BY_ORIGINAL_CLAUSE | Codex | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANC | 2 |
| B3.U0115 | H1_ROUTE | `PLP-11` | XS 七效果槽 | XS 七效果槽 | BY_ORIGINAL_CLAUSE | XQ | PARENT_READTHROUGH_OR_FUTURE_APPLI | 2 |
| B3.U0116 | H1_ROUTE | `PLP-12` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0117 | H1_ROUTE | `PLP-13` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0118 | H1_ROUTE | `PLP-14` | 101 | 101 | BY_ORIGINAL_CLAUSE | 231 | 42 | 2 |
| B3.U0119 | H1_ROUTE | `PLP-15` | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | BY_ORIGINAL_CLAUSE | ReadySet | E08 | 2 |
| B3.U0120 | H1_ROUTE | `PLP-16` | VER | VER | BY_ORIGINAL_CLAUSE | ACC | TEST | 2 |
| B3.U0121 | H1_ROUTE | `PLP-17` | 安全 | 安全 | BY_ORIGINAL_CLAUSE | 權限 | 資料撤權 | 2 |
| B3.U0122 | H1_ROUTE | `PLP-18` | 50 Decision 與正式替代 Gate | 50 Decision 與正式替代 Gate | BY_ORIGINAL_CLAUSE | 34 PI/PD | PARENT_READTHROUGH_OR_FUTURE_APPLI | 2 |
| B3.U0123 | H1_ROUTE | `CH-00` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0124 | H1_ROUTE | `CH-01` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0125 | H1_ROUTE | `CH-02` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0126 | H1_ROUTE | `CH-03` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0127 | H1_ROUTE | `CH-04` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0128 | H1_ROUTE | `CH-05` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0129 | H1_ROUTE | `CH-06` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0130 | H1_ROUTE | `CH-07` | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | BY_ORIGINAL_CLAUSE | 不適用決策 | E00 trace / later PH; OriginalRead | 2 |
| B3.U0131 | H1_ROUTE | `CH-08` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0132 | H1_ROUTE | `CH-09` | E00/E03 | E00/E03 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0133 | H1_ROUTE | `CH-10` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0134 | H1_ROUTE | `CH-11` | E00/E06 | E00/E06 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0135 | H1_ROUTE | `CH-12` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0136 | H1_ROUTE | `CH-13` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0137 | H1_ROUTE | `CH-14` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0138 | H1_ROUTE | `CH-15` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0139 | H1_ROUTE | `CH-16` | E01 | E01 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0140 | H1_ROUTE | `CH-17` | E01 | E01 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0141 | H1_ROUTE | `CH-18` | EvidenceStack 的研究真相 | EvidenceStack 的研究真相 | BY_ORIGINAL_CLAUSE | Universe | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANC | 2 |
| B3.U0142 | H1_ROUTE | `CH-19` | TradeHypothesis | TradeHypothesis | BY_ORIGINAL_CLAUSE | Scenario | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANC | 2 |
| B3.U0143 | H1_ROUTE | `CH-20` | E03 | E03 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0144 | H1_ROUTE | `CH-21` | E03 | E03 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0145 | H1_ROUTE | `CH-22` | DEV ECP 與交易 ECP 分層 | DEV ECP 與交易 ECP 分層 | BY_ORIGINAL_CLAUSE | ExecutionPlan | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANC | 2 |
| B3.U0146 | H1_ROUTE | `CH-23` | Adapter 實作語義 | Adapter 實作語義 | BY_ORIGINAL_CLAUSE | XS Script | PARENT_READTHROUGH_OR_FUTURE_APPLI | 2 |
| B3.U0147 | H1_ROUTE | `CH-24` | Fill | Fill | BY_ORIGINAL_CLAUSE | ACK | Position | 2 |
| B3.U0148 | H1_ROUTE | `CH-25` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0149 | H1_ROUTE | `CH-26` | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | BY_ORIGINAL_CLAUSE | Walk-Forward、回測偏差與市場衝擊 | E00 trace / later PH; OriginalRead | 2 |
| B3.U0150 | H1_ROUTE | `CH-27` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0151 | H1_ROUTE | `CH-28` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0152 | H1_ROUTE | `CH-29` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0153 | H1_ROUTE | `CH-30` | Memory | Memory | BY_ORIGINAL_CLAUSE | Data Brain | Knowledge Retrieval | 2 |
| B3.U0154 | H1_ROUTE | `CH-31` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0155 | H1_ROUTE | `CH-32` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0156 | H1_ROUTE | `CH-33` | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | BY_ORIGINAL_CLAUSE | AMSE、四飛輪與六自受控演化 | E00 trace / later PH; OriginalRead | 2 |
| B3.U0157 | H1_ROUTE | `CH-34` | Fabric | Fabric | BY_ORIGINAL_CLAUSE | Harness | Roles 與 Tokenized Permission | 2 |
| B3.U0158 | H1_ROUTE | `CH-35` | SKILLS | SKILLS | BY_ORIGINAL_CLAUSE | Prompt | JIT 與 WI | 2 |
| B3.U0159 | H1_ROUTE | `CH-36` | E04/E05 | E04/E05 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0160 | H1_ROUTE | `CH-37` | gstack | gstack | BY_ORIGINAL_CLAUSE | Spec Kit | Superpowers | 2 |
| B3.U0161 | H1_ROUTE | `CH-38` | A2A | A2A | BY_ORIGINAL_CLAUSE | MCP | SDK | 2 |
| B3.U0162 | H1_ROUTE | `CH-39` | Security | Security | BY_ORIGINAL_CLAUSE | Artifact | Rights | 2 |
| B3.U0163 | H1_ROUTE | `CH-40` | 62 | 62 | BY_ORIGINAL_CLAUSE | 24 | 257 技術全量台帳及 293→73 Workflows | 2 |
| B3.U0164 | H1_ROUTE | `CH-41` | E00 | E00 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0165 | H1_ROUTE | `CH-42` | SourceFreeze | SourceFreeze | BY_ORIGINAL_CLAUSE | IntentCard | ProfileBinding | 2 |
| B3.U0166 | H1_ROUTE | `CH-43` | Acceptance | Acceptance | BY_ORIGINAL_CLAUSE | WHY | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANC | 2 |
| B3.U0167 | H1_ROUTE | `CH-44` | E05 | E05 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0168 | H1_ROUTE | `CH-45` | OPS ECP | OPS ECP | BY_ORIGINAL_CLAUSE | DEV ECP | 最小作用域 | 2 |
| B3.U0169 | H1_ROUTE | `CH-46` | E08 | E08 | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0170 | H1_ROUTE | `CH-47` | TraceClosure | TraceClosure | BY_ORIGINAL_CLAUSE | NRTV | 來源哈希新鮮度 | 2 |
| B3.U0171 | H1_ROUTE | `CH-48` | SoD 與負例檢測 | SoD 與負例檢測 | BY_ORIGINAL_CLAUSE | TQAEP | PARENT_READTHROUGH_OR_FUTURE_APPLI | 2 |
| B3.U0172 | H1_ROUTE | `CH-49` | Runbook | Runbook | BY_ORIGINAL_CLAUSE | Receiver ACK-NACK | 可施工交接 | 2 |
| B3.U0173 | H1_ROUTE | `CH-50` | Supersession | Supersession | BY_ORIGINAL_CLAUSE | ClaimCeiling | Affected-only | 2 |
| B3.U0174 | H1_ROUTE | `CH-51` | Migration | Migration | BY_ORIGINAL_CLAUSE | Release | Rollback | 2 |
| B3.U0175 | H1_ROUTE | `CH-52` | Observability | Observability | BY_ORIGINAL_CLAUSE | FinOps | Incident | 2 |
| B3.U0176 | H1_ROUTE | `CH-53` | Minimal Sufficient Architecture | Minimal Sufficient Architecture | BY_ORIGINAL_CLAUSE | Self-bootstrap | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANC | 2 |
| B3.U0177 | H1_ROUTE | `CH-54` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0178 | H1_ROUTE | `CH-55` | 負面情境 | 負面情境 | BY_ORIGINAL_CLAUSE | FVG 回測 | PARENT_READTHROUGH_OR_FUTURE_APPLI | 2 |
| B3.U0179 | H1_ROUTE | `CH-56` | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | BY_ORIGINAL_CLAUSE | 基礎設施選型與版本漂移 | E00 trace / later PH; OriginalRead | 2 |
| B3.U0180 | H1_ROUTE | `CH-57` | 未決事項 TT | 未決事項 TT | BY_ORIGINAL_CLAUSE | 例外 | Owner 裁決 | 2 |
| B3.U0181 | H1_ROUTE | `CH-58` | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD | BY_ORIGINAL_CLAUSE | 防壓平自我稽核 | E00 trace / later PH; OriginalRead | 2 |
| B3.U0182 | H1_ROUTE | `CH-59` | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE | BY_ORIGINAL_CLAUSE | TW-ICT_FSDT-Stack 既有工程基座、金融 Kernel 與 Bro | E00/E05 | 2 |
| B3.U0183 | H1_ROUTE | `CH-60` | E00 trace / later PH; OriginalReader determines scope | E00 trace / later PH; OriginalReader determines sc | BY_ORIGINAL_CLAUSE | PARENT_READTHROUGH_OR_FUTURE_APPLICABILI | NO_ORIGINAL_ACCEPTANCE | 2 |
| B3.U0184 | H1_ROUTE | `CH-61` | DELIVER 防回歸與 Requalification（r2 新增不可降級） | DELIVER 防回歸與 Requalification（r2 新增不可降級） | BY_ORIGINAL_CLAUSE | LEDGER | PARENT_READTHROUGH_OR_FUTURE_APPLI | 2 |
| B3.U0185 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0186 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0187 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0188 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0189 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0190 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0191 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-07::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0192 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-08::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0193 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-09::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0194 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-10::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0195 | CHILD_ROUTE | `REQ-02::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E01 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0196 | CHILD_ROUTE | `REQ-02::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E01 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0197 | CHILD_ROUTE | `REQ-02::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E01 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0198 | CHILD_ROUTE | `REQ-02::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E01 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0199 | CHILD_ROUTE | `REQ-03::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E03 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0200 | CHILD_ROUTE | `REQ-03::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E03 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0201 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0202 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0203 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0204 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0205 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0206 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0207 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-07::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0208 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-08::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0209 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-09::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0210 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-10::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0211 | CHILD_ROUTE | `REQ-05::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E04 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0212 | CHILD_ROUTE | `REQ-05::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E04 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0213 | CHILD_ROUTE | `REQ-05::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E04 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0214 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B4 主責 | B4 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0215 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B4 主責 | B4 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0216 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B4 主責 | B4 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0217 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B4 主責 | B4 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0218 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B4 主責 | B4 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0219 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B4 主責 | B4 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0220 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0221 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0222 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0223 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0224 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0225 | CHILD_ROUTE | `REQ-08::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0226 | CHILD_ROUTE | `REQ-08::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0227 | CHILD_ROUTE | `REQ-08::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0228 | CHILD_ROUTE | `REQ-09::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_PREDICATE_ONLY_REST_DEFERRED | E02/E03 predicate | PH01_PREDICATE_ONLY_REST_DEFERRED | 2 |
| B3.U0229 | CHILD_ROUTE | `REQ-09::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_PREDICATE_ONLY_REST_DEFERRED | E02/E03 predicate | PH01_PREDICATE_ONLY_REST_DEFERRED | 2 |
| B3.U0230 | CHILD_ROUTE | `REQ-09::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_PREDICATE_ONLY_REST_DEFERRED | E02/E03 predicate | PH01_PREDICATE_ONLY_REST_DEFERRED | 2 |
| B3.U0231 | CHILD_ROUTE | `REQ-09::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_PREDICATE_ONLY_REST_DEFERRED | E02/E03 predicate | PH01_PREDICATE_ONLY_REST_DEFERRED | 2 |
| B3.U0232 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B7 只讀 W8 母約 | B7 只讀 W8 母約 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0233 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B7 只讀 W8 母約 | B7 只讀 W8 母約 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0234 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B7 只讀 W8 母約 | B7 只讀 W8 母約 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0235 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B7 只讀 W8 母約 | B7 只讀 W8 母約 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0236 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B7 只讀 W8 母約 | B7 只讀 W8 母約 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0237 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B7 只讀 W8 母約 | B7 只讀 W8 母約 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0238 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0239 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0240 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0241 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0242 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0243 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B0 主責 | B0 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0244 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 主責 | B3 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0245 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0246 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0247 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0248 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0249 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-07::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E05 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0250 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0251 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0252 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0253 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0254 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0255 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0256 | CHILD_ROUTE | `REQ-14::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0257 | CHILD_ROUTE | `REQ-14::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0258 | CHILD_ROUTE | `REQ-14::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0259 | CHILD_ROUTE | `REQ-14::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0260 | CHILD_ROUTE | `REQ-15::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B5 主責 | B5 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0261 | CHILD_ROUTE | `REQ-15::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B5 主責 | B5 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0262 | CHILD_ROUTE | `REQ-15::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B5 主責 | B5 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0263 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0264 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0265 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0266 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0267 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH01_AUTHOR_CHILD | E08 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0268 | CHILD_ROUTE | `REQ-17::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0269 | CHILD_ROUTE | `REQ-17::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0270 | CHILD_ROUTE | `REQ-17::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0271 | CHILD_ROUTE | `REQ-17::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | DEFER_WITH_REASON | NOT_IN_PAYLOAD | DEFER_WITH_REASON | 2 |
| B3.U0272 | CHILD_ROUTE | `REQ-18::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B4 主責 | B4 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0273 | CHILD_ROUTE | `REQ-18::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B4 主責 | B4 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0274 | CHILD_ROUTE | `REQ-18::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B4 主責 | B4 主責 | PH01_AUTHOR_CHILD | E00 | UNRATIFIED；原Reader缺件不冒PASS | 2 |
| B3.U0275 | BEHAVIOR_ROUTE | `F:F01` | 原 Hermes Host；SQS 首用 UX | 原 Hermes Host；SQS 首用 UX | BY_ORIGINAL_CLAUSE | P0-W02M / P1-W03M | PENDING | 2 |
| B3.U0276 | BEHAVIOR_ROUTE | `F:F02` | 原 Rights/Source Reader；金融 Reader | 原 Rights/Source Reader；金融 Reader | BY_ORIGINAL_CLAUSE | P1-W00M | NOT_IN_PAYLOAD | 2 |
| B3.U0277 | BEHAVIOR_ROUTE | `F:F03` | 原 temporal；FUO-F | 原 temporal；FUO-F | BY_ORIGINAL_CLAUSE | P1-W00M | NOT_IN_PAYLOAD | 2 |
| B3.U0278 | BEHAVIOR_ROUTE | `F:F04` | 原市場規則擁有者；研究 Consumer | 原市場規則擁有者；研究 Consumer | BY_ORIGINAL_CLAUSE | P1-W00M | HOLD | 2 |
| B3.U0279 | BEHAVIOR_ROUTE | `F:F05` | 原 fsdt/knowledge；金融 UX | 原 fsdt/knowledge；金融 UX | BY_ORIGINAL_CLAUSE | P1-W01M | NOT_IN_PAYLOAD | 2 |
| B3.U0280 | BEHAVIOR_ROUTE | `F:F06` | 原方法 Owner；Research | 原方法 Owner；Research | BY_ORIGINAL_CLAUSE | P1-W01M | NOT_IN_PAYLOAD | 2 |
| B3.U0281 | BEHAVIOR_ROUTE | `F:F07` | 原 Scenario Writer；Report | 原 Scenario Writer；Report | BY_ORIGINAL_CLAUSE | P1-W01M | NOT_IN_PAYLOAD | 2 |
| B3.U0282 | BEHAVIOR_ROUTE | `F:F08` | 原 Risk Principal；研究只讀 | 原 Risk Principal；研究只讀 | BY_ORIGINAL_CLAUSE | P1-W01M | NOT_IN_PAYLOAD | 2 |
| B3.U0283 | BEHAVIOR_ROUTE | `F:F09` | 原 Paper/Replay；金融 Reader | 原 Paper/Replay；金融 Reader | BY_ORIGINAL_CLAUSE | P1-W01M | NOT_IN_PAYLOAD | 2 |
| B3.U0284 | BEHAVIOR_ROUTE | `F:F10` | 原報告 Consumer；Owner | 原報告 Consumer；Owner | BY_ORIGINAL_CLAUSE | P1-W01M | HOLD | 2 |
| B3.U0285 | BEHAVIOR_ROUTE | `F:F11` | 原 SBL/HGK+Repo；FUO-E | 原 SBL/HGK+Repo；FUO-E | BY_ORIGINAL_CLAUSE | P1-W02M | HOLD | 2 |
| B3.U0286 | BEHAVIOR_ROUTE | `F:F12` | 原 SWOF Producer；SQS Consumer | 原 SWOF Producer；SQS Consumer | BY_ORIGINAL_CLAUSE | P3-W00M | NOT_IN_PAYLOAD | 2 |
| B3.U0287 | BEHAVIOR_ROUTE | `F:F13` | 原 FAR/AMSE/Trial；Research | 原 FAR/AMSE/Trial；Research | BY_ORIGINAL_CLAUSE | P2-W02M | HOLD | 2 |
| B3.U0288 | BEHAVIOR_ROUTE | `F:F14` | Hermes 原 Kanban+原 SQS Journal；OPS | Hermes 原 Kanban+原 SQS Journal；OPS | BY_ORIGINAL_CLAUSE | P2-W04M | HOLD | 2 |
| B3.U0289 | BEHAVIOR_ROUTE | `F:F15` | Fabric FDA/R13；XQ Consumer | Fabric FDA/R13；XQ Consumer | BY_ORIGINAL_CLAUSE | P2-W03M | NOT_IN_PAYLOAD | 2 |
| B3.U0290 | BEHAVIOR_ROUTE | `F:F16` | 原 Checker/Publisher | 原 Checker/Publisher | BY_ORIGINAL_CLAUSE | P4-W03M / P4-W04M | NOT_IN_PAYLOAD | 2 |
| B3.U0291 | BEHAVIOR_ROUTE | `REQ:REQ-01` | PR-03 | PR-03 | BY_ORIGINAL_CLAUSE | SST-CONSERVATION | NOT_IN_PAYLOAD | 2 |
| B3.U0292 | BEHAVIOR_ROUTE | `REQ:REQ-02` | 原 R02 | 原 R02 | BY_ORIGINAL_CLAUSE | SST-DATA-PIT | NOT_IN_PAYLOAD | 2 |
| B3.U0293 | BEHAVIOR_ROUTE | `REQ:REQ-03` | 原 R09 | 原 R09 | BY_ORIGINAL_CLAUSE | SST-RISK | NOT_IN_PAYLOAD | 2 |
| B3.U0294 | BEHAVIOR_ROUTE | `REQ:REQ-04` | 原 SBL/HGK | 原 SBL/HGK | BY_ORIGINAL_CLAUSE | SST-DEV-EFFECT | HOLD | 2 |
| B3.U0295 | BEHAVIOR_ROUTE | `REQ:REQ-05` | PR-08＋原 Host | PR-08＋原 Host | BY_ORIGINAL_CLAUSE | SST-HERMES-NATIVE | PENDING | 2 |
| B3.U0296 | BEHAVIOR_ROUTE | `REQ:REQ-06` | PR-04＋原 Owner | PR-04＋原 Owner | BY_ORIGINAL_CLAUSE | SST-REUSE-NO-SECOND | NOT_IN_PAYLOAD | 2 |
| B3.U0297 | BEHAVIOR_ROUTE | `REQ:REQ-07` | 原 FDA/R13 | 原 FDA/R13 | BY_ORIGINAL_CLAUSE | SST-FDA | HOLD | 2 |
| B3.U0298 | BEHAVIOR_ROUTE | `REQ:REQ-08` | PR-24＋原 Producer | PR-24＋原 Producer | BY_ORIGINAL_CLAUSE | SST-SHARED | HOLD | 2 |
| B3.U0299 | BEHAVIOR_ROUTE | `REQ:REQ-09` | R06/R15/R16 | R06/R15/R16 | BY_ORIGINAL_CLAUSE | SST-DOMAIN-IDENTITY | HOLD | 2 |
| B3.U0300 | BEHAVIOR_ROUTE | `REQ:REQ-10` | PR-02＋原 Reader | PR-02＋原 Reader | BY_ORIGINAL_CLAUSE | SST-DELIVER | HOLD | 2 |
| B3.U0301 | BEHAVIOR_ROUTE | `REQ:REQ-11` | 原 R16/R18 | 原 R16/R18 | BY_ORIGINAL_CLAUSE | SST-SOD | NOT_IN_PAYLOAD | 2 |
| B3.U0302 | BEHAVIOR_ROUTE | `REQ:REQ-12` | PR-07＋原 Issuer | PR-07＋原 Issuer | BY_ORIGINAL_CLAUSE | SST-EFFECT-GRADE | NOT_IN_PAYLOAD | 2 |
| B3.U0303 | BEHAVIOR_ROUTE | `REQ:REQ-13` | PR-05＋原 Owner | PR-05＋原 Owner | BY_ORIGINAL_CLAUSE | SST-LEGACY | HOLD | 2 |
| B3.U0304 | BEHAVIOR_ROUTE | `REQ:REQ-14` | PR-01＋原 Owner | PR-01＋原 Owner | BY_ORIGINAL_CLAUSE | SST-PARENT-DELTA | HOLD | 2 |
| B3.U0305 | BEHAVIOR_ROUTE | `REQ:REQ-15` | PR-09＋R17 | PR-09＋R17 | EVAL_ONLY | SST-TOOLS | HOLD | 2 |
| B3.U0306 | BEHAVIOR_ROUTE | `REQ:REQ-16` | PR-03＋PR-07 | PR-03＋PR-07 | BY_ORIGINAL_CLAUSE | SST-AFFECTED-ONLY | HOLD | 2 |
| B3.U0307 | BEHAVIOR_ROUTE | `REQ:REQ-17` | PR-22/23＋原 Owner | PR-22/23＋原 Owner | BY_ORIGINAL_CLAUSE | SST-INTEROP | HOLD | 2 |
| B3.U0308 | BEHAVIOR_ROUTE | `REQ:REQ-18` | PR-26（知識覆層）＋原 Principals | PR-26（知識覆層）＋原 Principals | BY_ORIGINAL_CLAUSE | SST-SINGLE-HUMAN（作者路由，原 code 待核） | NOT_IN_PAYLOAD | 2 |
| B3.U0309 | BEHAVIOR_ROUTE | `CAP:CAP-FIN` | R02/R09 | R02/R09 | ORIGINAL_READER_PENDING | PH01` / `P1-W01M | PENDING | 2 |
| B3.U0310 | BEHAVIOR_ROUTE | `CAP:CAP-TIME` | R02/temporal | R02/temporal | ORIGINAL_READER_PENDING | PH01` / `P1-W00M | PENDING | 2 |
| B3.U0311 | BEHAVIOR_ROUTE | `CAP:CAP-RIGHTS` | 原 Data Owner | 原 Data Owner | ORIGINAL_READER_PENDING | PH00/PH01` / `P0-W00M/P1-W00M | PENDING | 2 |
| B3.U0312 | BEHAVIOR_ROUTE | `CAP:CAP-SEARCH` | 原 knowledge Consumer | 原 knowledge Consumer | ORIGINAL_READER_PENDING | PH01` / `P1-W01M | PENDING | 2 |
| B3.U0313 | BEHAVIOR_ROUTE | `CAP:CAP-REPLAY` | Finance/Data Reader | Finance/Data Reader | ORIGINAL_READER_PENDING | PH01/PH02` / `P1-W01M/P2-W02M | PENDING | 2 |
| B3.U0314 | BEHAVIOR_ROUTE | `CAP:CAP-RUNTIME` | Host Reader | Host Reader | ORIGINAL_READER_PENDING | PH00/PH01` / `P0-W02M/P1-W02M | PENDING | 2 |
| B3.U0315 | BEHAVIOR_ROUTE | `CAP:CAP-DEV` | Repo/Policy Owner | Repo/Policy Owner | ORIGINAL_READER_PENDING | PH01` / `P1-W02M | PENDING | 2 |
| B3.U0316 | BEHAVIOR_ROUTE | `CAP:CAP-CONTRACT` | PIPD Reader | PIPD Reader | ORIGINAL_READER_PENDING | PH00/PH01` / `P0-W00M/P1-W02 | PENDING | 2 |
| B3.U0317 | BEHAVIOR_ROUTE | `CAP:CAP-TEST` | 原 R16 | 原 R16 | ORIGINAL_READER_PENDING | PH01/PH04` / `P1-W02M/P4-W03M | PENDING | 2 |
| B3.U0318 | BEHAVIOR_ROUTE | `CAP:CAP-UX` | Windows UX Consumer | Windows UX Consumer | ORIGINAL_READER_PENDING | PH01` / `P1-W03M | PENDING | 2 |
| B3.U0319 | BEHAVIOR_ROUTE | `CAP:CAP-OPS` | OPS/WorldReader | OPS/WorldReader | ORIGINAL_READER_PENDING | PH01/PH02` / `P1-W03M/P2-W04M | PENDING | 2 |
| B3.U0320 | BEHAVIOR_ROUTE | `CAP:CAP-METHOD` | R06/R09 | R06/R09 | ORIGINAL_READER_PENDING | PH02` / `P2-W01M | PENDING | 2 |
| B3.U0321 | BEHAVIOR_ROUTE | `CAP:CAP-GUI` | FDA/XQ Reader | FDA/XQ Reader | ORIGINAL_READER_PENDING | PH02` / `P2-W03M | PENDING | 2 |
| B3.U0322 | BEHAVIOR_ROUTE | `CAP:CAP-XSCOMP` | XQ Reader | XQ Reader | ORIGINAL_READER_PENDING | PH02` / `P2-W03M | PENDING | 2 |
| B3.U0323 | BEHAVIOR_ROUTE | `CAP:CAP-RISK` | R09 OriginalReader | R09 OriginalReader | ORIGINAL_READER_PENDING | PH01/PH04` / `P1- | PENDING | 2 |
| B3.U0324 | BEHAVIOR_ROUTE | `CAP:CAP-FACT` | R13 | R13 | ORIGINAL_READER_PENDING | PH04` / `P4-W01M | PENDING | 2 |
| B3.U0325 | BEHAVIOR_ROUTE | `CAP:CAP-SHARED` | SQS/GENIE Consumers | SQS/GENIE Consumers | ORIGINAL_READER_PENDING | PH03` / `P3-W00M/P3-W02M | PENDING | 2 |
| B3.U0326 | BEHAVIOR_ROUTE | `CAP:CAP-DELIVERY` | R16/R18/Receivers | R16/R18/Receivers | ORIGINAL_READER_PENDING | PH04` / `P4-W03M/P4-W04M | PENDING | 2 |
| B3.U0327 | BEHAVIOR_ROUTE | `SKILL:SK-T01` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0328 | BEHAVIOR_ROUTE | `SKILL:SK-T02` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0329 | BEHAVIOR_ROUTE | `SKILL:SK-T03` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0330 | BEHAVIOR_ROUTE | `SKILL:SK-T04` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0331 | BEHAVIOR_ROUTE | `SKILL:SK-T05` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0332 | BEHAVIOR_ROUTE | `SKILL:SK-T06` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0333 | BEHAVIOR_ROUTE | `SKILL:SK-T07` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0334 | BEHAVIOR_ROUTE | `SKILL:SK-T08` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0335 | BEHAVIOR_ROUTE | `SKILL:SK-T09` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0336 | BEHAVIOR_ROUTE | `SKILL:SK-T10` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0337 | BEHAVIOR_ROUTE | `SKILL:SK-T11` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0338 | BEHAVIOR_ROUTE | `SKILL:SK-T12` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0339 | BEHAVIOR_ROUTE | `SKILL:SK-T13` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0340 | BEHAVIOR_ROUTE | `SKILL:SK-T14` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0341 | BEHAVIOR_ROUTE | `SKILL:SK-T15` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0342 | BEHAVIOR_ROUTE | `SKILL:EC-T01` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0343 | BEHAVIOR_ROUTE | `SKILL:EC-T02` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0344 | BEHAVIOR_ROUTE | `SKILL:EC-T03` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0345 | BEHAVIOR_ROUTE | `SKILL:EC-T04` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0346 | BEHAVIOR_ROUTE | `SKILL:EC-T05` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0347 | BEHAVIOR_ROUTE | `SKILL:EC-T06` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0348 | PROTECTED | `PROTECTED:PLP-04` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | PENDING | 2 |
| B3.U0349 | PROTECTED | `PROTECTED:CH-00` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0350 | PROTECTED | `PROTECTED:CH-01` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0351 | PROTECTED | `PROTECTED:CH-03` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | UNRATIFIED | 2 |
| B3.U0352 | PROTECTED | `PROTECTED:CH-41` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0353 | PROTECTED | `PROTECTED:CH-42` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0354 | PROTECTED | `PROTECTED:CH-59` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0355 | PROTECTED | `PROTECTED:PLP-00` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | PENDING | 2 |
| B3.U0356 | PROTECTED | `PROTECTED:PLP-01` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | PENDING | 2 |
| B3.U0357 | PROTECTED | `PROTECTED:CH-02` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | PENDING | 2 |
| B3.U0358 | PROTECTED | `PROTECTED:CH-04` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0359 | RECOVERY | `F14.MIN_STOP` | 原 Host/Repo Reader | 原 Host/Repo Reader | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0360 | RECOVERY | `F14.FULL_DURABLE` | 原 OPS/WorldReader | 原 OPS/WorldReader | BY_ORIGINAL_CLAUSE | NOT_IN_PAYLOAD | HOLD | 2 |
| B3.U0361 | AUTHORITY_SEAM | `SEAM:S1 Source/Intent/Profile` | 原 FHS/SBL OriginalReader → SQS SourceCapsule；OriginalID+Scop | 原 FHS/SBL OriginalReader → SQS SourceCapsule；Origi | READ；Missing U4→OriginalReaderHold | NOT_IN_PAYLOAD | READ；Missing U4→OriginalReaderHold | 2 |
| B3.U0362 | AUTHORITY_SEAM | `SEAM:S2 PI→PD/ECP/TQAEP` | 原 Canonical Writer → SQS Plan Consumer；Intent/Manifest/Profi | 原 Canonical Writer → SQS Plan Consumer；Intent/Mani | DRAFT→原 PIPD；作者不能簽 PI | NOT_IN_PAYLOAD | DRAFT→原 PIPD；作者不能簽 PI | 2 |
| B3.U0363 | AUTHORITY_SEAM | `SEAM:S3 Plan/Policy→HGK` | 原 HGK Issuer WorkID/Grant/PolicyEpoch/WriteSet | 原 HGK Issuer WorkID/Grant/PolicyEpoch/WriteSet | DEV/OPS；欠 Grant 拒寫 | NOT_IN_PAYLOAD | DEV/OPS；欠 Grant 拒寫 | 2 |
| B3.U0364 | AUTHORITY_SEAM | `SEAM:S4 Work→Hermes/Codex→World` | 真 Host/TaskID/OperationID/WorldRaw | 真 Host/TaskID/OperationID/WorldRaw | Effect；Done≠World | NOT_IN_PAYLOAD | Effect；Done≠World | 2 |
| B3.U0365 | AUTHORITY_SEAM | `SEAM:S5 Raw/Oracle→Checker/Publisher` | 原 R16/R18／ConsumerEvidence | 原 R16/R18／ConsumerEvidence | 獨立驗收/Release；SelfChecked 拒收 | NOT_IN_PAYLOAD | 獨立驗收/Release；SelfChecked 拒收 | 2 |

## 6｜仍未定（送 OWNER 的最小集合）

見 `A5_MECHANICAL_r3.json` 的 `still_undetermined`：只列「payload 與 span 兩軌都無法確定」的欄位，
以及需原 Source Owner／Reader 指派的權位。其餘已由原義補齊，不再要求人工填表。
