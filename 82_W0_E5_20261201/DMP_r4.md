# SST_PLP_PH01_W0_B1-DMP_r4｜B3 語義修正（pattern-based）暨 Ready 分區

> 取代 r3 的固定索引抽取。r3 保留為歷史；365 Unit／752 Case／11 Child 全數保留。
> 本件是**候選規格**，未採納；R-12 未解。

## 1｜r3 的四個缺陷與本輪修法

| 缺陷（Owner 指） | r4 修法 | 可驗方式 |
|---|---|---|
| H1 固定索引被內嵌 `／` 打亂 | 不再取 parts[i]；改以 pattern 分類（delta class=`PH01_*`、reader=含 `Reader` 的段、acceptance=`NO_ORIGINAL_ACCEPTANCE`） | 81/81 每列恰得一個 delta class 與一個 acceptance |
| 215 個 `BY_ORIGINAL_CLAUSE` 被當成 Requiredness | 分成 `EXACT_TOKEN`／`POINTER`／`MISSING` 三類；POINTER **不計入**確定 | 下表逐 kind 分欄 |
| PROTECTED／CHILD_ROUTE／SEAM 混用 Owner／Reader／Requiredness | 各自規則：SEAM 以 `→` 左為 Owner、右為 Reader/Consumer；CHILD_ROUTE Owner=`payload[1]`、Reader 取 locator；PROTECTED 的「原 Requiredness 仍依原 Owner」記 POINTER | 逐列 `src` 欄可回溯 |
| 11 join 只證左端 | 每個 Child 找 B2 對端，帶 **full key／requiredness／dimension／consumer**；無者 `NO_B2_COUNTERPART` | join 表 |

## 2｜逐 kind（EXACT／POINTER／Owner 缺）

| kind | units | EXACT req | POINTER req | owner 缺 |
|---|---:|---:|---:|---:|
| CHILD | 11 | 11 | 0 | 0 |
| DOC_BRIDGE | 92 | 0 | 92 | 0 |
| H1_ROUTE | 81 | 42 | 39 | 31 |
| CHILD_ROUTE | 90 | 72 | 18 | 0 |
| BEHAVIOR_ROUTE | 73 | 19 | 54 | 21 |
| PROTECTED | 11 | 0 | 11 | 0 |
| RECOVERY | 2 | 1 | 1 | 0 |
| AUTHORITY_SEAM | 5 | 0 | 5 | 0 |

合計 365：EXACT 145、POINTER 220、MISSING 0；
**Ready（EXACT＋owner＋oracle＋cases）＝90**。POINTER 與缺欄不入 Ready，保留原分母。

## 3｜B2→B3 join（full key）

- Child 有對端 **0／11**；規則：Child 文本出現 B2 tool id 才配，帶 full key。
- 無對端者記 `NO_B2_COUNTERPART`，不阻斷其他 Child。

## 4｜11 Child 的 predicate／Oracle／join

| Child | Predicate | Oracle span | cases | B2 對端 |
|---|---|---|---|---|
| `REQ-01::AUTHOR-SPLIT-01` | 原 Namespace-qualified OriginalID 精確相等，不能只比尾碼。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L294–310 | 4 | NO_B2_COUNTERPART |
| `REQ-01::AUTHOR-SPLIT-02` | 重讀來源 bytes 的完整 SHA256 與 pin 相等。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L311–327 | 4 | NO_B2_COUNTERPART |
| `REQ-01::AUTHOR-SPLIT-03` | 1-based inclusive ClauseSpan 定位到同一原句，章 SHA 不能替代 ClauseSHA。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L328–344 | 4 | NO_B2_COUNTERPART |
| `REQ-01::AUTHOR-SPLIT-04` | Parent 引用同原需求族，不能以文件父標題抵補。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L345–361 | 4 | NO_B2_COUNTERPART |
| `REQ-01::AUTHOR-SPLIT-05` | 每 RequiredChild 一對一可回查；未知原ID以 author_child_id 分欄。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L362–378 | 4 | NO_B2_COUNTERPART |
| `REQ-01::AUTHOR-SPLIT-06` | POS/NEG polarity 不互換，否定句保留拒錯方向。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L379–395 | 4 | NO_B2_COUNTERPART |
| `REQ-01::AUTHOR-SPLIT-07` | 原 Requiredness 完整保留；本輪偏好不撤 HARD。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L396–412 | 4 | NO_B2_COUNTERPART |
| `REQ-01::AUTHOR-SPLIT-08` | 保留原語義 Owner，角色提示不生新具權人。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L413–429 | 4 | NO_B2_COUNTERPART |
| `REQ-01::AUTHOR-SPLIT-09` | 每 Child 的 oracle_ref 指向本 Child 的可反證判準。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L430–446 | 4 | NO_B2_COUNTERPART |
| `REQ-01::AUTHOR-SPLIT-10` | CaseID 能反向回到同一 Child/SourceSHA/Scope。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L447–463 | 4 | NO_B2_COUNTERPART |
| `REQ-12::AUTHOR-SPLIT-02` | DRAFT 僅新作者 MD，不能覆寫 canonical。 | dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1:L583–599 | 4 | NO_B2_COUNTERPART |

## 5｜逐 Unit（365 列）

| unit | kind | key | owner | reader | requiredness | applicability | admission | predicate | cases |
|---|---|---|---|---|---|---|---|---|---:|
| B3.U0001 | CHILD | `REQ-01::AUTHOR-SPLIT-01` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | 原 Namespace-qualified OriginalID 精確相等，不能 | 4 |
| B3.U0002 | CHILD | `REQ-01::AUTHOR-SPLIT-02` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | 重讀來源 bytes 的完整 SHA256 與 pin 相等。 | 4 |
| B3.U0003 | CHILD | `REQ-01::AUTHOR-SPLIT-03` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | 1-based inclusive ClauseSpan 定位到同一原句，章 S | 4 |
| B3.U0004 | CHILD | `REQ-01::AUTHOR-SPLIT-04` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | Parent 引用同原需求族，不能以文件父標題抵補。 | 4 |
| B3.U0005 | CHILD | `REQ-01::AUTHOR-SPLIT-05` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | 每 RequiredChild 一對一可回查；未知原ID以 author_chi | 4 |
| B3.U0006 | CHILD | `REQ-01::AUTHOR-SPLIT-06` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | POS/NEG polarity 不互換，否定句保留拒錯方向。 | 4 |
| B3.U0007 | CHILD | `REQ-01::AUTHOR-SPLIT-07` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | 原 Requiredness 完整保留；本輪偏好不撤 HARD。 | 4 |
| B3.U0008 | CHILD | `REQ-01::AUTHOR-SPLIT-08` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | 保留原語義 Owner，角色提示不生新具權人。 | 4 |
| B3.U0009 | CHILD | `REQ-01::AUTHOR-SPLIT-09` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | 每 Child 的 oracle_ref 指向本 Child 的可反證判準。 | 4 |
| B3.U0010 | CHILD | `REQ-01::AUTHOR-SPLIT-10` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | CaseID 能反向回到同一 Child/SourceSHA/Scope。 | 4 |
| B3.U0011 | CHILD | `REQ-12::AUTHOR-SPLIT-02` | 原 Reader 及 B4,B5,B6,B7（僅設計） | 原 Reader 及 B4,B5,B6,B7（僅設計） | PH01_W (EXACT_TOKEN) | PH00 | UNRATIFIED | DRAFT 僅新作者 MD，不能覆寫 canonical。 | 4 |
| B3.U0012 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-00` | Source/PI orig Reader; 子條/效應 FirstFail/Undo  | Source/PI orig Reader; 子條/效應 FirstFa | BY_ORIGINAL_CLAUSE (POINTER) | `PH00/01` / `P0-W00M/P1- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0013 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-01` | Source/PI orig Reader; 子條/效應 FirstFail/Undo  | Source/PI orig Reader; 子條/效應 FirstFa | BY_ORIGINAL_CLAUSE (POINTER) | `PH00/01` / `P0-W00M/P1- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0014 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-02` | Source/PI orig Reader; 子條/效應 FirstFail/Undo  | Source/PI orig Reader; 子條/效應 FirstFa | BY_ORIGINAL_CLAUSE (POINTER) | `PH00/01` / `P0-W00M/P1- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0015 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-03` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0016 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-04` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/ | Original PIPD/Repo/Checker; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0017 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-05` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0018 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-06` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0019 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-07` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0020 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-08` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0021 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-09` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0022 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-10` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0023 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-11` | FDA/XQ/R13 Reader; 子條/效應 FirstFail/Undo **PE | FDA/XQ/R13 Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W03M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0024 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-12` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0025 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-13` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0026 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-14` | GENIE/Port Consumer; 子條/效應 FirstFail/Undo ** | GENIE/Port Consumer; 子條/效應 FirstFail | BY_ORIGINAL_CLAUSE (POINTER) | `PH03/04` / `P3-W00M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0027 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-15` | Domain/R09/Research Reader; 子條/效應 FirstFail/ | Domain/R09/Research Reader; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0028 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-16` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/ | Original PIPD/Repo/Checker; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0029 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-17` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/ | Original PIPD/Repo/Checker; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0030 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-18` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/ | Original PIPD/Repo/Checker; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0031 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-19` | Source/PI orig Reader; 子條/效應 FirstFail/Undo  | Source/PI orig Reader; 子條/效應 FirstFa | BY_ORIGINAL_CLAUSE (POINTER) | `PH00/01` / `P0-W00M/P1- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0032 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-20` | Source/PI orig Reader; 子條/效應 FirstFail/Undo  | Source/PI orig Reader; 子條/效應 FirstFa | BY_ORIGINAL_CLAUSE (POINTER) | `PH00/01` / `P0-W00M/P1- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0033 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-21` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/ | Original PIPD/Repo/Checker; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0034 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-22` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/ | Original PIPD/Repo/Checker; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0035 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-23` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/ | Original PIPD/Repo/Checker; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0036 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-24` | Original Receiver/Publisher; 子條/效應 FirstFail | Original Receiver/Publisher; 子條/效應 F | BY_ORIGINAL_CLAUSE (POINTER) | `PH04` / `P4-W00M/P4-W04 | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0037 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-25` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/ | Original PIPD/Repo/Checker; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0038 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-26` | Original PIPD/Repo/Checker; 子條/效應 FirstFail/ | Original PIPD/Repo/Checker; 子條/效應 Fi | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0039 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-27` | FDA/XQ/R13 Reader; 子條/效應 FirstFail/Undo **PE | FDA/XQ/R13 Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W03M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0040 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-28` | GENIE/Port Consumer; 子條/效應 FirstFail/Undo ** | GENIE/Port Consumer; 子條/效應 FirstFail | BY_ORIGINAL_CLAUSE (POINTER) | `PH03/04` / `P3-W00M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0041 | DOC_BRIDGE | `PIPD-LS-PKG:DOC-29` | Original Receiver/Publisher; 子條/效應 FirstFail | Original Receiver/Publisher; 子條/效應 F | BY_ORIGINAL_CLAUSE (POINTER) | `PH04` / `P4-W00M/P4-W04 | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0042 | DOC_BRIDGE | `SQS-ENG:DOC-00` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0043 | DOC_BRIDGE | `SQS-ENG:DOC-01` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0044 | DOC_BRIDGE | `SQS-ENG:DOC-02` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0045 | DOC_BRIDGE | `SQS-ENG:DOC-03` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0046 | DOC_BRIDGE | `SQS-ENG:DOC-04` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0047 | DOC_BRIDGE | `SQS-ENG:DOC-05` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0048 | DOC_BRIDGE | `SQS-ENG:DOC-06` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0049 | DOC_BRIDGE | `SQS-ENG:DOC-07` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0050 | DOC_BRIDGE | `SQS-ENG:DOC-08` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0051 | DOC_BRIDGE | `SQS-ENG:DOC-09` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0052 | DOC_BRIDGE | `SQS-ENG:DOC-10` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0053 | DOC_BRIDGE | `SQS-ENG:DOC-11` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0054 | DOC_BRIDGE | `SQS-ENG:DOC-12` | SQS Repo/Domain/Original Owner; 子條/效應 FirstF | SQS Repo/Domain/Original Owner; 子條/效 | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W02M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0055 | DOC_BRIDGE | `TWICT-FSDT:DOC-00` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0056 | DOC_BRIDGE | `TWICT-FSDT:DOC-01` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0057 | DOC_BRIDGE | `TWICT-FSDT:DOC-02` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0058 | DOC_BRIDGE | `TWICT-FSDT:DOC-03` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0059 | DOC_BRIDGE | `TWICT-FSDT:DOC-04` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0060 | DOC_BRIDGE | `TWICT-FSDT:DOC-05` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0061 | DOC_BRIDGE | `TWICT-FSDT:DOC-06` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0062 | DOC_BRIDGE | `TWICT-FSDT:DOC-07` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0063 | DOC_BRIDGE | `TWICT-FSDT:DOC-08` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0064 | DOC_BRIDGE | `TWICT-FSDT:DOC-09` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0065 | DOC_BRIDGE | `TWICT-FSDT:DOC-10` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0066 | DOC_BRIDGE | `TWICT-FSDT:DOC-11` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0067 | DOC_BRIDGE | `TWICT-FSDT:DOC-12` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0068 | DOC_BRIDGE | `TWICT-FSDT:DOC-13` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0069 | DOC_BRIDGE | `TWICT-FSDT:DOC-14` | Domain/R09/Reader; 子條/效應 FirstFail/Undo **PE | Domain/R09/Reader; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0070 | DOC_BRIDGE | `TWICT-FSDT:DOC-15` | Repo/R13/Original Reader; 子條/效應 FirstFail/Un | Repo/R13/Original Reader; 子條/效應 Firs | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0071 | DOC_BRIDGE | `TWICT-FSDT:DOC-16` | Repo/R13/Original Reader; 子條/效應 FirstFail/Un | Repo/R13/Original Reader; 子條/效應 Firs | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0072 | DOC_BRIDGE | `TWICT-FSDT:DOC-17` | Repo/R13/Original Reader; 子條/效應 FirstFail/Un | Repo/R13/Original Reader; 子條/效應 Firs | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0073 | DOC_BRIDGE | `TWICT-FSDT:DOC-18` | Repo/R13/Original Reader; 子條/效應 FirstFail/Un | Repo/R13/Original Reader; 子條/效應 Firs | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0074 | DOC_BRIDGE | `TWICT-FSDT:DOC-19` | Repo/R13/Original Reader; 子條/效應 FirstFail/Un | Repo/R13/Original Reader; 子條/效應 Firs | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0075 | DOC_BRIDGE | `TWICT-FSDT:DOC-20` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0076 | DOC_BRIDGE | `TWICT-FSDT:DOC-21` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0077 | DOC_BRIDGE | `TWICT-FSDT:DOC-22` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0078 | DOC_BRIDGE | `TWICT-FSDT:DOC-23` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0079 | DOC_BRIDGE | `TWICT-FSDT:DOC-24` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0080 | DOC_BRIDGE | `TWICT-FSDT:DOC-25` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0081 | DOC_BRIDGE | `TWICT-FSDT:DOC-26` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0082 | DOC_BRIDGE | `TWICT-FSDT:DOC-27` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0083 | DOC_BRIDGE | `TWICT-FSDT:DOC-28` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0084 | DOC_BRIDGE | `TWICT-FSDT:DOC-29` | Research/R16/SRE; 子條/效應 FirstFail/Undo **PEN | Research/R16/SRE; 子條/效應 FirstFail/Un | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0085 | DOC_BRIDGE | `TWICT-ECP:DOC-00` | Financial Domain/R09; 子條/效應 FirstFail/Undo * | Financial Domain/R09; 子條/效應 FirstFai | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0086 | DOC_BRIDGE | `TWICT-ECP:DOC-01` | Financial Domain/R09; 子條/效應 FirstFail/Undo * | Financial Domain/R09; 子條/效應 FirstFai | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0087 | DOC_BRIDGE | `TWICT-ECP:DOC-02` | Financial Domain/R09; 子條/效應 FirstFail/Undo * | Financial Domain/R09; 子條/效應 FirstFai | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0088 | DOC_BRIDGE | `TWICT-ECP:DOC-03` | Financial Domain/R09; 子條/效應 FirstFail/Undo * | Financial Domain/R09; 子條/效應 FirstFai | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0089 | DOC_BRIDGE | `TWICT-ECP:DOC-04` | Financial Domain/R09; 子條/效應 FirstFail/Undo * | Financial Domain/R09; 子條/效應 FirstFai | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0090 | DOC_BRIDGE | `TWICT-ECP:DOC-05` | Financial Domain/R09; 子條/效應 FirstFail/Undo * | Financial Domain/R09; 子條/效應 FirstFai | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0091 | DOC_BRIDGE | `TWICT-ECP:DOC-06` | Financial Domain/R09; 子條/效應 FirstFail/Undo * | Financial Domain/R09; 子條/效應 FirstFai | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0092 | DOC_BRIDGE | `TWICT-ECP:DOC-07` | Financial Domain/R09; 子條/效應 FirstFail/Undo * | Financial Domain/R09; 子條/效應 FirstFai | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/02` / `P1-W01M/P2- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0093 | DOC_BRIDGE | `TWICT-ECP:DOC-08` | XQ/FDA/R13 World Reader; 子條/效應 FirstFail/Und | XQ/FDA/R13 World Reader; 子條/效應 First | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W03M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0094 | DOC_BRIDGE | `TWICT-ECP:DOC-09` | XQ/FDA/R13 World Reader; 子條/效應 FirstFail/Und | XQ/FDA/R13 World Reader; 子條/效應 First | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W03M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0095 | DOC_BRIDGE | `TWICT-ECP:DOC-10` | XQ/FDA/R13 World Reader; 子條/效應 FirstFail/Und | XQ/FDA/R13 World Reader; 子條/效應 First | BY_ORIGINAL_CLAUSE (POINTER) | `PH02/04` / `P2-W03M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0096 | DOC_BRIDGE | `TWICT-ECP:DOC-11` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PE | PIPD/Research/R16; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0097 | DOC_BRIDGE | `TWICT-ECP:DOC-12` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PE | PIPD/Research/R16; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0098 | DOC_BRIDGE | `TWICT-ECP:DOC-13` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PE | PIPD/Research/R16; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0099 | DOC_BRIDGE | `TWICT-ECP:DOC-14` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PE | PIPD/Research/R16; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0100 | DOC_BRIDGE | `TWICT-ECP:DOC-15` | PIPD/Research/R16; 子條/效應 FirstFail/Undo **PE | PIPD/Research/R16; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH01/04` / `P1-W02M/P4- | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0101 | DOC_BRIDGE | `TWICT-ECP:DOC-16` | R16/R18/Publisher; 子條/效應 FirstFail/Undo **PE | R16/R18/Publisher; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH04` / `P4-W03M/P4-W04 | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0102 | DOC_BRIDGE | `TWICT-ECP:DOC-17` | R16/R18/Publisher; 子條/效應 FirstFail/Undo **PE | R16/R18/Publisher; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH04` / `P4-W03M/P4-W04 | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0103 | DOC_BRIDGE | `TWICT-ECP:DOC-18` | R16/R18/Publisher; 子條/效應 FirstFail/Undo **PE | R16/R18/Publisher; 子條/效應 FirstFail/U | BY_ORIGINAL_CLAUSE (POINTER) | `PH04` / `P4-W03M/P4-W04 | PENDING_ORIGINAL_READER | NOT_IN_PAYLOAD | 2 |
| B3.U0104 | H1_ROUTE | `PLP-00` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0105 | H1_ROUTE | `PLP-01` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0106 | H1_ROUTE | `PLP-02` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E08 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0107 | H1_ROUTE | `PLP-03` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E08 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0108 | H1_ROUTE | `PLP-04` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0109 | H1_ROUTE | `PLP-05` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0110 | H1_ROUTE | `PLP-06` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0111 | H1_ROUTE | `PLP-07` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0112 | H1_ROUTE | `PLP-08` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E04 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0113 | H1_ROUTE | `PLP-09` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E05 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0114 | H1_ROUTE | `PLP-10` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E05 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0115 | H1_ROUTE | `PLP-11` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0116 | H1_ROUTE | `PLP-12` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0117 | H1_ROUTE | `PLP-13` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0118 | H1_ROUTE | `PLP-14` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0119 | H1_ROUTE | `PLP-15` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | PH00 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0120 | H1_ROUTE | `PLP-16` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0121 | H1_ROUTE | `PLP-17` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E08 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0122 | H1_ROUTE | `PLP-18` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0123 | H1_ROUTE | `CH-00` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0124 | H1_ROUTE | `CH-01` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0125 | H1_ROUTE | `CH-02` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0126 | H1_ROUTE | `CH-03` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0127 | H1_ROUTE | `CH-04` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0128 | H1_ROUTE | `CH-05` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0129 | H1_ROUTE | `CH-06` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0130 | H1_ROUTE | `CH-07` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0131 | H1_ROUTE | `CH-08` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0132 | H1_ROUTE | `CH-09` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0133 | H1_ROUTE | `CH-10` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0134 | H1_ROUTE | `CH-11` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0135 | H1_ROUTE | `CH-12` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0136 | H1_ROUTE | `CH-13` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0137 | H1_ROUTE | `CH-14` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0138 | H1_ROUTE | `CH-15` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0139 | H1_ROUTE | `CH-16` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E01 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0140 | H1_ROUTE | `CH-17` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E01 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0141 | H1_ROUTE | `CH-18` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E02 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0142 | H1_ROUTE | `CH-19` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E02 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0143 | H1_ROUTE | `CH-20` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E03 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0144 | H1_ROUTE | `CH-21` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E03 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0145 | H1_ROUTE | `CH-22` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E03 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0146 | H1_ROUTE | `CH-23` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0147 | H1_ROUTE | `CH-24` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E03 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0148 | H1_ROUTE | `CH-25` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0149 | H1_ROUTE | `CH-26` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0150 | H1_ROUTE | `CH-27` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0151 | H1_ROUTE | `CH-28` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0152 | H1_ROUTE | `CH-29` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0153 | H1_ROUTE | `CH-30` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0154 | H1_ROUTE | `CH-31` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0155 | H1_ROUTE | `CH-32` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0156 | H1_ROUTE | `CH-33` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0157 | H1_ROUTE | `CH-34` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E04 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0158 | H1_ROUTE | `CH-35` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E04 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0159 | H1_ROUTE | `CH-36` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E04 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0160 | H1_ROUTE | `CH-37` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0161 | H1_ROUTE | `CH-38` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0162 | H1_ROUTE | `CH-39` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E01 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0163 | H1_ROUTE | `CH-40` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0164 | H1_ROUTE | `CH-41` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0165 | H1_ROUTE | `CH-42` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0166 | H1_ROUTE | `CH-43` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E05 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0167 | H1_ROUTE | `CH-44` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E05 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0168 | H1_ROUTE | `CH-45` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E05 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0169 | H1_ROUTE | `CH-46` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E08 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0170 | H1_ROUTE | `CH-47` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E08 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0171 | H1_ROUTE | `CH-48` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0172 | H1_ROUTE | `CH-49` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0173 | H1_ROUTE | `CH-50` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0174 | H1_ROUTE | `CH-51` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0175 | H1_ROUTE | `CH-52` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0176 | H1_ROUTE | `CH-53` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0177 | H1_ROUTE | `CH-54` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0178 | H1_ROUTE | `CH-55` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0179 | H1_ROUTE | `CH-56` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0180 | H1_ROUTE | `CH-57` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0181 | H1_ROUTE | `CH-58` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0182 | H1_ROUTE | `CH-59` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE (EXACT_TOKEN) | E00 | NO_ORIGINAL_ACCEPTANCE | NOT_IN_PAYLOAD | 2 |
| B3.U0183 | H1_ROUTE | `CH-60` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0184 | H1_ROUTE | `CH-61` | E00 trace / later PH; OriginalReader determi | E00 trace / later PH; OriginalReader | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NO_ORIGINAL_ACCEPTANCE | E00 trace / later PH; OriginalReader det | 2 |
| B3.U0185 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0186 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0187 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0188 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0189 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0190 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0191 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-07::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0192 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-08::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0193 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-09::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0194 | CHILD_ROUTE | `REQ-01::AUTHOR-SPLIT-10::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0195 | CHILD_ROUTE | `REQ-02::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E01 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0196 | CHILD_ROUTE | `REQ-02::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E01 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0197 | CHILD_ROUTE | `REQ-02::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E01 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0198 | CHILD_ROUTE | `REQ-02::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E01 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0199 | CHILD_ROUTE | `REQ-03::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E03 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0200 | CHILD_ROUTE | `REQ-03::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E03 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0201 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0202 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0203 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0204 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0205 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0206 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0207 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-07::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0208 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-08::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0209 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-09::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0210 | CHILD_ROUTE | `REQ-04::AUTHOR-SPLIT-10::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0211 | CHILD_ROUTE | `REQ-05::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E04 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0212 | CHILD_ROUTE | `REQ-05::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E04 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0213 | CHILD_ROUTE | `REQ-05::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E04 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0214 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B4 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0215 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B4 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0216 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B4 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0217 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B4 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0218 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B4 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0219 | CHILD_ROUTE | `REQ-06::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B4 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0220 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH02 XQ七槽逐Build/SKU/Session/Lease/Re | BY_ORIGINAL_CLAUSE (POINTER) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0221 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH02 XQ七槽逐Build/SKU/Session/Lease/Re | BY_ORIGINAL_CLAUSE (POINTER) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0222 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH02 XQ七槽逐Build/SKU/Session/Lease/Re | BY_ORIGINAL_CLAUSE (POINTER) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0223 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH02 XQ七槽逐Build/SKU/Session/Lease/Re | BY_ORIGINAL_CLAUSE (POINTER) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0224 | CHILD_ROUTE | `REQ-07::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH02 XQ七槽逐Build/SKU/Session/Lease/Re | BY_ORIGINAL_CLAUSE (POINTER) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0225 | CHILD_ROUTE | `REQ-08::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | BY_ORIGINAL_CLAUSE (POINTER) | PH03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0226 | CHILD_ROUTE | `REQ-08::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | BY_ORIGINAL_CLAUSE (POINTER) | PH03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0227 | CHILD_ROUTE | `REQ-08::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | BY_ORIGINAL_CLAUSE (POINTER) | PH03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0228 | CHILD_ROUTE | `REQ-09::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | PH01_PREDICATE_ONLY_REST_DEFERRED (EXACT_TOKEN) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0229 | CHILD_ROUTE | `REQ-09::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | PH01_PREDICATE_ONLY_REST_DEFERRED (EXACT_TOKEN) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0230 | CHILD_ROUTE | `REQ-09::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | PH01_PREDICATE_ONLY_REST_DEFERRED (EXACT_TOKEN) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0231 | CHILD_ROUTE | `REQ-09::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | PH01_PREDICATE_ONLY_REST_DEFERRED (EXACT_TOKEN) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0232 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B7 只讀 W8 母約 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0233 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B7 只讀 W8 母約 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0234 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B7 只讀 W8 母約 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0235 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B7 只讀 W8 母約 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0236 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B7 只讀 W8 母約 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0237 | CHILD_ROUTE | `REQ-10::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B7 只讀 W8 母約 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0238 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0239 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0240 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0241 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0242 | CHILD_ROUTE | `REQ-11::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0243 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B0 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0244 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0245 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0246 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0247 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0248 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0249 | CHILD_ROUTE | `REQ-12::AUTHOR-SPLIT-07::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E05 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0250 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | BY_ORIGINAL_CLAUSE (POINTER) | PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0251 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | BY_ORIGINAL_CLAUSE (POINTER) | PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0252 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | BY_ORIGINAL_CLAUSE (POINTER) | PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0253 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | BY_ORIGINAL_CLAUSE (POINTER) | PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0254 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | BY_ORIGINAL_CLAUSE (POINTER) | PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0255 | CHILD_ROUTE | `REQ-13::AUTHOR-SPLIT-06::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | 原Owner確認當期Scope＋Source/Registry/Read | BY_ORIGINAL_CLAUSE (POINTER) | PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0256 | CHILD_ROUTE | `REQ-14::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0257 | CHILD_ROUTE | `REQ-14::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0258 | CHILD_ROUTE | `REQ-14::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0259 | CHILD_ROUTE | `REQ-14::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0260 | CHILD_ROUTE | `REQ-15::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B5 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0261 | CHILD_ROUTE | `REQ-15::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B5 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0262 | CHILD_ROUTE | `REQ-15::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B5 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0263 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0264 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0265 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0266 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0267 | CHILD_ROUTE | `REQ-16::AUTHOR-SPLIT-05::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E08 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0268 | CHILD_ROUTE | `REQ-17::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH03/04 FHS seams/GENIE原ABI與Owner/Re | BY_ORIGINAL_CLAUSE (POINTER) | PH03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0269 | CHILD_ROUTE | `REQ-17::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH03/04 FHS seams/GENIE原ABI與Owner/Re | BY_ORIGINAL_CLAUSE (POINTER) | PH03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0270 | CHILD_ROUTE | `REQ-17::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH03/04 FHS seams/GENIE原ABI與Owner/Re | BY_ORIGINAL_CLAUSE (POINTER) | PH03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0271 | CHILD_ROUTE | `REQ-17::AUTHOR-SPLIT-04::GLOBAL_ROUTE` | B3 保留身份／B7 路由原 E/PH，非 W0 主寫 | PH03/04 FHS seams/GENIE原ABI與Owner/Re | BY_ORIGINAL_CLAUSE (POINTER) | PH03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0272 | CHILD_ROUTE | `REQ-18::AUTHOR-SPLIT-01::GLOBAL_ROUTE` | B4 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0273 | CHILD_ROUTE | `REQ-18::AUTHOR-SPLIT-02::GLOBAL_ROUTE` | B4 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0274 | CHILD_ROUTE | `REQ-18::AUTHOR-SPLIT-03::GLOBAL_ROUTE` | B4 主責 | UNRATIFIED；原Reader缺件不冒PASS | PH01_AUTHOR_CHILD (EXACT_TOKEN) | E00 | UNRATIFIED | NOT_IN_PAYLOAD | 2 |
| B3.U0275 | BEHAVIOR_ROUTE | `F:F01` | 原 Hermes Host；SQS 首用 UX | 原 Hermes Host；SQS 首用 UX | BY_ORIGINAL_CLAUSE (POINTER) | P0-W02M / P1-W03M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0276 | BEHAVIOR_ROUTE | `F:F02` | 原 Rights/Source Reader；金融 Reader | 原 Rights/Source Reader；金融 Reader | BY_ORIGINAL_CLAUSE (POINTER) | P1-W00M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0277 | BEHAVIOR_ROUTE | `F:F03` | 原 temporal；FUO-F | 原 temporal；FUO-F | BY_ORIGINAL_CLAUSE (POINTER) | P1-W00M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0278 | BEHAVIOR_ROUTE | `F:F04` | 原市場規則擁有者；研究 Consumer | 原市場規則擁有者；研究 Consumer | BY_ORIGINAL_CLAUSE (POINTER) | P1-W00M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0279 | BEHAVIOR_ROUTE | `F:F05` | 原 fsdt/knowledge；金融 UX | 原 fsdt/knowledge；金融 UX | BY_ORIGINAL_CLAUSE (POINTER) | P1-W01M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0280 | BEHAVIOR_ROUTE | `F:F06` | 原方法 Owner；Research | 原方法 Owner；Research | BY_ORIGINAL_CLAUSE (POINTER) | P1-W01M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0281 | BEHAVIOR_ROUTE | `F:F07` | 原 Scenario Writer；Report | 原 Scenario Writer；Report | BY_ORIGINAL_CLAUSE (POINTER) | P1-W01M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0282 | BEHAVIOR_ROUTE | `F:F08` | 原 Risk Principal；研究只讀 | 原 Risk Principal；研究只讀 | BY_ORIGINAL_CLAUSE (POINTER) | P1-W01M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0283 | BEHAVIOR_ROUTE | `F:F09` | 原 Paper/Replay；金融 Reader | 原 Paper/Replay；金融 Reader | BY_ORIGINAL_CLAUSE (POINTER) | P1-W01M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0284 | BEHAVIOR_ROUTE | `F:F10` | 原報告 Consumer；Owner | 原報告 Consumer；Owner | BY_ORIGINAL_CLAUSE (POINTER) | P1-W01M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0285 | BEHAVIOR_ROUTE | `F:F11` | 原 SBL/HGK+Repo；FUO-E | 原 SBL/HGK+Repo；FUO-E | BY_ORIGINAL_CLAUSE (POINTER) | P1-W02M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0286 | BEHAVIOR_ROUTE | `F:F12` | 原 SWOF Producer；SQS Consumer | 原 SWOF Producer；SQS Consumer | BY_ORIGINAL_CLAUSE (POINTER) | P3-W00M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0287 | BEHAVIOR_ROUTE | `F:F13` | 原 FAR/AMSE/Trial；Research | 原 FAR/AMSE/Trial；Research | BY_ORIGINAL_CLAUSE (POINTER) | P2-W02M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0288 | BEHAVIOR_ROUTE | `F:F14` | Hermes 原 Kanban+原 SQS Journal；OPS | Hermes 原 Kanban+原 SQS Journal；OPS | BY_ORIGINAL_CLAUSE (POINTER) | P2-W04M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0289 | BEHAVIOR_ROUTE | `F:F15` | Fabric FDA/R13；XQ Consumer | Fabric FDA/R13；XQ Consumer | BY_ORIGINAL_CLAUSE (POINTER) | P2-W03M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0290 | BEHAVIOR_ROUTE | `F:F16` | 原 Checker/Publisher | 原 Checker/Publisher | BY_ORIGINAL_CLAUSE (POINTER) | P4-W03M / P4-W04M | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0291 | BEHAVIOR_ROUTE | `REQ:REQ-01` | PR-03 | PR-03 | BY_ORIGINAL_CLAUSE (POINTER) | PH00 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0292 | BEHAVIOR_ROUTE | `REQ:REQ-02` | 原 R02 | 原 R02 | BY_ORIGINAL_CLAUSE (POINTER) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0293 | BEHAVIOR_ROUTE | `REQ:REQ-03` | 原 R09 | 原 R09 | BY_ORIGINAL_CLAUSE (POINTER) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0294 | BEHAVIOR_ROUTE | `REQ:REQ-04` | 原 SBL/HGK | 原 SBL/HGK | BY_ORIGINAL_CLAUSE (POINTER) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0295 | BEHAVIOR_ROUTE | `REQ:REQ-05` | PR-08＋原 Host | PR-08＋原 Host | BY_ORIGINAL_CLAUSE (POINTER) | PH00 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0296 | BEHAVIOR_ROUTE | `REQ:REQ-06` | PR-04＋原 Owner | PR-04＋原 Owner | BY_ORIGINAL_CLAUSE (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0297 | BEHAVIOR_ROUTE | `REQ:REQ-07` | 原 FDA/R13 | 原 FDA/R13 | BY_ORIGINAL_CLAUSE (POINTER) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0298 | BEHAVIOR_ROUTE | `REQ:REQ-08` | PR-24＋原 Producer | PR-24＋原 Producer | BY_ORIGINAL_CLAUSE (POINTER) | PH03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0299 | BEHAVIOR_ROUTE | `REQ:REQ-09` | R06/R15/R16 | R06/R15/R16 | BY_ORIGINAL_CLAUSE (POINTER) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0300 | BEHAVIOR_ROUTE | `REQ:REQ-10` | PR-02＋原 Reader | PR-02＋原 Reader | BY_ORIGINAL_CLAUSE (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0301 | BEHAVIOR_ROUTE | `REQ:REQ-11` | 原 R16/R18 | 原 R16/R18 | BY_ORIGINAL_CLAUSE (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0302 | BEHAVIOR_ROUTE | `REQ:REQ-12` | PR-07＋原 Issuer | PR-07＋原 Issuer | BY_ORIGINAL_CLAUSE (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0303 | BEHAVIOR_ROUTE | `REQ:REQ-13` | PR-05＋原 Owner | PR-05＋原 Owner | BY_ORIGINAL_CLAUSE (POINTER) | PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0304 | BEHAVIOR_ROUTE | `REQ:REQ-14` | PR-01＋原 Owner | PR-01＋原 Owner | BY_ORIGINAL_CLAUSE (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0305 | BEHAVIOR_ROUTE | `REQ:REQ-15` | PR-09＋R17 | PR-09＋R17 | EVAL_ONLY (EXACT_TOKEN) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0306 | BEHAVIOR_ROUTE | `REQ:REQ-16` | PR-03＋PR-07 | PR-03＋PR-07 | BY_ORIGINAL_CLAUSE (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0307 | BEHAVIOR_ROUTE | `REQ:REQ-17` | PR-22/23＋原 Owner | PR-22/23＋原 Owner | BY_ORIGINAL_CLAUSE (POINTER) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0308 | BEHAVIOR_ROUTE | `REQ:REQ-18` | PR-26（知識覆層）＋原 Principals | PR-26（知識覆層）＋原 Principals | BY_ORIGINAL_CLAUSE (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0309 | BEHAVIOR_ROUTE | `CAP:CAP-FIN` | R02/R09 | R02/R09 | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0310 | BEHAVIOR_ROUTE | `CAP:CAP-TIME` | R02/temporal | R02/temporal | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0311 | BEHAVIOR_ROUTE | `CAP:CAP-RIGHTS` | 原 Data Owner | 原 Data Owner | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH00/PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0312 | BEHAVIOR_ROUTE | `CAP:CAP-SEARCH` | 原 knowledge Consumer | 原 knowledge Consumer | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0313 | BEHAVIOR_ROUTE | `CAP:CAP-REPLAY` | Finance/Data Reader | Finance/Data Reader | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH01/PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0314 | BEHAVIOR_ROUTE | `CAP:CAP-RUNTIME` | Host Reader | Host Reader | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH00/PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0315 | BEHAVIOR_ROUTE | `CAP:CAP-DEV` | Repo/Policy Owner | Repo/Policy Owner | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0316 | BEHAVIOR_ROUTE | `CAP:CAP-CONTRACT` | PIPD Reader | PIPD Reader | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH00/PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0317 | BEHAVIOR_ROUTE | `CAP:CAP-TEST` | 原 R16 | 原 R16 | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH01/PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0318 | BEHAVIOR_ROUTE | `CAP:CAP-UX` | Windows UX Consumer | Windows UX Consumer | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0319 | BEHAVIOR_ROUTE | `CAP:CAP-OPS` | OPS/WorldReader | OPS/WorldReader | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH01/PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0320 | BEHAVIOR_ROUTE | `CAP:CAP-METHOD` | R06/R09 | R06/R09 | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0321 | BEHAVIOR_ROUTE | `CAP:CAP-GUI` | FDA/XQ Reader | FDA/XQ Reader | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0322 | BEHAVIOR_ROUTE | `CAP:CAP-XSCOMP` | XQ Reader | XQ Reader | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0323 | BEHAVIOR_ROUTE | `CAP:CAP-RISK` | R09 OriginalReader | R09 OriginalReader | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH01/PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0324 | BEHAVIOR_ROUTE | `CAP:CAP-FACT` | R13 | R13 | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0325 | BEHAVIOR_ROUTE | `CAP:CAP-SHARED` | SQS/GENIE Consumers | SQS/GENIE Consumers | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0326 | BEHAVIOR_ROUTE | `CAP:CAP-DELIVERY` | R16/R18/Receivers | R16/R18/Receivers | ORIGINAL_READER_PENDING (EXACT_TOKEN) | PH04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0327 | BEHAVIOR_ROUTE | `SKILL:SK-T01` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E00 | SOURCE_OWNER_MISSING | NOT_IN_PAYLOAD | 2 |
| B3.U0328 | BEHAVIOR_ROUTE | `SKILL:SK-T02` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E00 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0329 | BEHAVIOR_ROUTE | `SKILL:SK-T03` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0330 | BEHAVIOR_ROUTE | `SKILL:SK-T04` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0331 | BEHAVIOR_ROUTE | `SKILL:SK-T05` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0332 | BEHAVIOR_ROUTE | `SKILL:SK-T06` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0333 | BEHAVIOR_ROUTE | `SKILL:SK-T07` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0334 | BEHAVIOR_ROUTE | `SKILL:SK-T08` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0335 | BEHAVIOR_ROUTE | `SKILL:SK-T09` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0336 | BEHAVIOR_ROUTE | `SKILL:SK-T10` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0337 | BEHAVIOR_ROUTE | `SKILL:SK-T11` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0338 | BEHAVIOR_ROUTE | `SKILL:SK-T12` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0339 | BEHAVIOR_ROUTE | `SKILL:SK-T13` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E03 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0340 | BEHAVIOR_ROUTE | `SKILL:SK-T14` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0341 | BEHAVIOR_ROUTE | `SKILL:SK-T15` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0342 | BEHAVIOR_ROUTE | `SKILL:EC-T01` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E04 | SOURCE_OWNER_MISSING | NOT_IN_PAYLOAD | 2 |
| B3.U0343 | BEHAVIOR_ROUTE | `SKILL:EC-T02` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0344 | BEHAVIOR_ROUTE | `SKILL:EC-T03` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0345 | BEHAVIOR_ROUTE | `SKILL:EC-T04` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0346 | BEHAVIOR_ROUTE | `SKILL:EC-T05` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0347 | BEHAVIOR_ROUTE | `SKILL:EC-T06` | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | BY_ORIGINAL_CLAUSE (POINTER) | E04 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0348 | PROTECTED | `PROTECTED:PLP-04` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | 六主藍圖、舊 PIPD、92 原工程 DOC 與技術供體的來源權位/衝突/Cur | 2 |
| B3.U0349 | PROTECTED | `PROTECTED:CH-00` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | 讀者契約、候選交付唯一身份、版本/索引/受保護章責任。原 `CH-00` 必有專 | 2 |
| B3.U0350 | PROTECTED | `PROTECTED:CH-01` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | 來源權威/最高藍圖/SourceFreeze、較新作者候選與原法位分帳。原 `C | 2 |
| B3.U0351 | PROTECTED | `PROTECTED:CH-03` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | UNRATIFIED | 十步 SOP、Clause→Parent/Child/NEG、索引/正文交叉定位 | 2 |
| B3.U0352 | PROTECTED | `PROTECTED:CH-41` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | PIPD C-01～C-14 Constitution、身份、權限、Gate、R | 2 |
| B3.U0353 | PROTECTED | `PROTECTED:CH-42` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | PIPD Route/IntentCard/SourceFreeze/Profi | 2 |
| B3.U0354 | PROTECTED | `PROTECTED:CH-59` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | 前版 SQS-THC/FSDT 真 Brownfield Repo/18BASE | 2 |
| B3.U0355 | PROTECTED | `PROTECTED:PLP-00` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | 來源版本/產品身份/適用權限→讀者入口與不可替代主張；原 BL01/BL02/B | 2 |
| B3.U0356 | PROTECTED | `PROTECTED:PLP-01` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | 單人 Windows Persona 的痛點、首次啟用、UX 與真正 JOB 證 | 2 |
| B3.U0357 | PROTECTED | `PROTECTED:CH-02` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | 用戶原意、單人 Windows、非目標、MVP/Full 的工作價值。原 `CH | 2 |
| B3.U0358 | PROTECTED | `PROTECTED:CH-04` | 原 Requiredness 仍依原 Owner | 原 Requiredness 仍依原 Owner | BY_ORIGINAL_OWNER (POINTER) | PH01 | NOT_IN_PAYLOAD | 七 Primary Kind 適用性、效益/成本與具名產品成功門。原 `CH-0 | 2 |
| B3.U0359 | RECOVERY | `F14.MIN_STOP` | 原 Host/Repo Reader | 原 Host/Repo Reader | BY_ORIGINAL_CLAUSE (POINTER) | PH01 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0360 | RECOVERY | `F14.FULL_DURABLE` | 原 OPS/WorldReader | 原 OPS/WorldReader | HARD (EXACT_TOKEN) | PH02 | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0361 | AUTHORITY_SEAM | `SEAM:S1 Source/Intent/Profile` | 原 FHS/SBL OriginalReader | SQS SourceCapsule；OriginalID+Scope+S | BY_ORIGINAL_OWNER (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0362 | AUTHORITY_SEAM | `SEAM:S2 PI→PD/ECP/TQAEP` | 原 Canonical Writer | SQS Plan Consumer；Intent/Manifest/Pr | BY_ORIGINAL_OWNER (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0363 | AUTHORITY_SEAM | `SEAM:S3 Plan/Policy→HGK` | 原 HGK Issuer WorkID/Grant/PolicyEpoch/WriteS | NOT_IN_PAYLOAD | BY_ORIGINAL_OWNER (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0364 | AUTHORITY_SEAM | `SEAM:S4 Work→Hermes/Codex→World` | 真 Host/TaskID/OperationID/WorldRaw | reconcile，跨庫各別 ACK/compensation | | BY_ORIGINAL_OWNER (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |
| B3.U0365 | AUTHORITY_SEAM | `SEAM:S5 Raw/Oracle→Checker/Publisher` | 原 R16/R18／ConsumerEvidence | NOT_IN_PAYLOAD | BY_ORIGINAL_OWNER (POINTER) | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | NOT_IN_PAYLOAD | 2 |

## 6｜真 Ready 分區（不預設數量）

- **Ready**：90 案（逐 unit 見 §5 的 EXACT＋owner）。
- **Typed missing**：275 案，逐案欄位見 `A5_SEMANTIC_r4.json` 的 `typed_missing`；
  其中 POINTER 220 案需原 Owner 給 Requiredness 值（不是本 DMP 可自填）。
- **未決不阻斷**：Ready 先做 in-memory 首切片；其餘保 HOLD／Resume。

## 7｜A5

`A5_SEMANTIC_r4.json`：除機械完整性外，檢查 (a) EXACT token 必出現在來源文字、(b) POINTER 不得計入、
(c) H1/CHILD_ROUTE 每列恰一 oracle／一 acceptance、(d) Ready 的 owner 非 NOT_IN_PAYLOAD、(e) join 帶 full key。
