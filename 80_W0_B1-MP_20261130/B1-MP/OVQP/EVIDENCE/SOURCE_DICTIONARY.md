# SOURCE_DICTIONARY｜本輪實際來源字典
> 版本：`2026-11-30_r2_CODEX_FINAL`；所有 bytes／行／SHA-256 由本輪實際重算。  
> 本檔只記非秘密 metadata；不抄 LOCAL_ONLY 原值、不記 credentials。

## 1｜上游與原產品來源

| 代號 | 檔名 | bytes | 行 | raw SHA-256 | 本包用法 |
|---|---|---:|---:|---|---|
| G4 | `SST_GEN4_重構方案_r3.md` | 438,999 | 3,824 | `660bce4e18a29f82f3b640121b4c97e9ee85b7863899afad149b01c98bf8c4cf` | 上位工程方案；不代 active SPEC |
| A4 | `SST_PLP_PH01_GEN4重構_ADR.md` | 177,268 | 1,544 | `bd680ae2c5b002537a2ad50e3e1439ad3424e02a0830488f96fd31ff36344d0b` | PH01 ADR 候選；NF01–12、R-12、原 Writer／Reader／ABI |
| W4 | `SST_PLP_PH01_W0M_實質正文_GEN4.md` | 147,708 | 1,480 | `7e132ec8d29d4f89c3e15dce05b32a95b9a5f0adc60f3f8a2030ec0f81f5e8ca` | W0M 母約候選；原 32 Op／15＋2／Case／W0 七件 |
| M0 | `SST_PLP_PH01_W0_B0-MP_單一MD_2026-11-30_r1.md` | 115,495 | 1,438 | `91119ce12f3805392410903f903093ab13d6042da7c9ed06ae4c0532a98a8316` | B0-MP 歷史交接；五組件另核 |
| BP | `SST_PLP_PH01_W0_B1-MP_藍圖.md` | 256,100 | 2,574 | `d5bf64e7e7939ed22b2d27ac3a0da4523abb974e81b55452e50d576c3cc4e7e6` | 本輪直接施工詳規 |
| GC | `SST_PLP_PH01_W0_B1-MP_GPT_WORK_最小執行控制包.md` | 26,186 | 126 | `310fb8589869d1aa8228ffa49f70ac7823d4747a12623c3f36feb3d2dfbf359e` | GPT WORK E3 控制；其不發布邊界由本輪 CODEX 包具名取代 |
| S1 | `SST_PLP_PH01_W0_B1_執行控制小包_實質正文_2026-11-27_r7_Native-first_CODEX_FINAL.md` | 266,543 | 2,877 | `28437e1b249291f9a89c54c35c23fa11f515d1803c770d4a65e6b28f394f63f7` | B1 原 30／60＋EDGE/SEC 9 |
| S2 | `SST_PLP_PH01_W0_B2_執行控制小包_實質正文_2026-11-27_r7_Native-first_CODEX_FINAL.md` | 12,552,061 | 131,547 | `acd3282319116142cf55b1bd7d109d1cf08a62907cd05dee8e65eef49554c340` | B2 原 1,465／2,930 |
| S3 | `SST_PLP_PH01_W0_B3_執行控制小包_實質正文_2026-11-27_r7_Native-first_CODEX_FINAL.md` | 1,577,104 | 11,984 | `c1c9c5326a36c1e0e0b00dc1231b39b4f7c21e10a4f9320f2a4dbaabe6125ec5` | B3 原 365／752 |
| S4 | `SST_PLP_PH01_W0_B4_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md` | 348,822 | 2,432 | `15a74095f1f0855c9d3efeb0efb7897564fa175d43e3b70e454358f7981bc5ae` | B4 原 59／136 |
| S5 | `SST_PLP_PH01_W0_B5_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md` | 423,169 | 3,174 | `4c8af9a9fc1c8941d97bf6f3273ba51b4e331446f25788b762ebf33972dea29e` | B5 原 85／176 |
| S6 | `SST_PLP_PH01_W0_B6_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md` | 615,677 | 4,777 | `bab32ae40e0caca101f1fe87c28b5aaf77ce3249dbaecc927cf05f68b59c2f00` | B6 原 119／309 |
| S7 | `SST_PLP_PH01_W0_B7_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md` | 125,574 | 1,111 | `a78f3dc38f410bd9e72b247cc8de0853820b4d397ae4401ee51bd3c3ef2d0a55` | B7 原 21／42 |
| S8 | `SST_PLP_PH01_W0_B8_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md` | 121,378 | 1,064 | `fdd364a767dcfad1f12d56884c779a9b9a592e4b667cadc54ac7ec30fbb3efe8` | B8 原 21／42 |

**路徑：** 以上均在 K 唯讀根；完整路徑如下。

- **G4**：`<K>\SST_Native-first_重構\GEN4\SST_GEN4_重構方案_r3.md`
- **A4**：`<K>\SST_Native-first_重構\GEN4\SST_PLP_PH01_GEN4重構_ADR.md`
- **W4**：`<K>\SST_PLP_PH01_WM\SST_PLP_PH01_W0M_實質正文_GEN4\SST_PLP_PH01_W0M_實質正文_GEN4.md`
- **M0**：`<K>\SST_PLP_PH01_W0_B0-B8\SST_PLP_PH01_W0_B0-MP\SST_PLP_PH01_W0_B0-MP_單一MD_2026-11-30_r1.md`
- **BP**：`<K>\SST_PLP_PH01_W0_B0-B8\SST_PLP_PH01_W0_B1-MP_藍圖.md`
- **GC**：`<K>\SST_PLP_PH01_W0_B0-B8\SST_PLP_PH01_W0_B1-MP｜本地 GPT WORK 最小執行控制包 & 啟動薄 PROMPT\SST_PLP_PH01_W0_B1-MP_GPT_WORK_最小執行控制包.md`
- **S1**：`<K>\SST_PLP_PH01_W0_B0-B8\W0_B0-B3_r7\SST_PLP_PH01_W0_B1_執行控制小包_實質正文_2026-11-27_r7_Native-first_CODEX_FINAL.md`
- **S2**：`<K>\SST_PLP_PH01_W0_B0-B8\W0_B0-B3_r7\SST_PLP_PH01_W0_B2_執行控制小包_實質正文_2026-11-27_r7_Native-first_CODEX_FINAL.md`
- **S3**：`<K>\SST_PLP_PH01_W0_B0-B8\W0_B0-B3_r7\SST_PLP_PH01_W0_B3_執行控制小包_實質正文_2026-11-27_r7_Native-first_CODEX_FINAL.md`
- **S4**：`<K>\SST_PLP_PH01_W0_B0-B8\W0_B0-B8_NATIVE_r4\SST_PLP_PH01_W0_B1-B8_執行控制小包\SST_PLP_PH01_W0_B4_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md`
- **S5**：`<K>\SST_PLP_PH01_W0_B0-B8\W0_B0-B8_NATIVE_r4\SST_PLP_PH01_W0_B1-B8_執行控制小包\SST_PLP_PH01_W0_B5_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md`
- **S6**：`<K>\SST_PLP_PH01_W0_B0-B8\W0_B0-B8_NATIVE_r4\SST_PLP_PH01_W0_B1-B8_執行控制小包\SST_PLP_PH01_W0_B6_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md`
- **S7**：`<K>\SST_PLP_PH01_W0_B0-B8\W0_B0-B8_NATIVE_r4\SST_PLP_PH01_W0_B1-B8_執行控制小包\SST_PLP_PH01_W0_B7_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md`
- **S8**：`<K>\SST_PLP_PH01_W0_B0-B8\W0_B0-B8_NATIVE_r4\SST_PLP_PH01_W0_B1-B8_執行控制小包\SST_PLP_PH01_W0_B8_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md`

## 2｜GPT WORK r1 真成品（本包基線）

| 檔案 | bytes | raw SHA-256 |
|---|---:|---|
| `ORSP_INDEX.md` | 28,510 | `5815b48cb449a8d085174f8e100c93da37d21f55ec6207032ae86964629d6fd2` |
| `OVQP/EVIDENCE/B6_PORT_FIELD_NEG.md` | 14,161 | `580ba443cb34371552571060c2cb0fd6a45bddfea618c94fd6d3736feb9c819e` |
| `OVQP/EVIDENCE/SOURCE_DICTIONARY.md` | 14,080 | `b86fc7137118fceef69d996d4ef81449bf0af47b4b8560dc7936dc294b4d529e` |
| `OVQP/EVIDENCE/UNIT_CASE_MAP_B1-B3.md` | 1,081,710 | `a145bda1b622815fbdbb352b5bb366f5410117a625075acded3c5d744f6df619` |
| `OVQP/EVIDENCE/UNIT_CASE_MAP_B4-B8.md` | 164,651 | `79d097d0bb9b3bfd97b17f266454b1f254c3eca863c346a6e8597d327a7e0bd4` |
| `OVQP/EVIDENCE/V-D_RESULTS.md` | 9,784 | `0c6ff84f841b8e5056212e18f170e0afc7026ffc68ce015920bb5fabcc560ede` |
| `OVQP/EVIDENCE/VERIFY_RESULTS.json` | 10,031 | `e4b3d0c7504a443b2ccf9b1ca6b1365ec8b6cbf5555fe83b1152890176b1ea25` |
| `OVQP/EVIDENCE_INDEX.md` | 13,714 | `80c6d8f16961d64746f367bc2b90bc946546c2ee845bd0e7ada1f9d2b335e8b9` |
| `OVQP/README.md` | 11,554 | `63b35eca3de0e30b91cce0e708e924a5ffc5b3dee49794f4590c11aa6308b4fa` |
| `README.md` | 19,640 | `0a64a39952626671e32ca198db9b3666194e1d4d89ecef002d83be6d0c5c99b0` |
| `RECP/README.md` | 20,221 | `ef083670d7c8add81babf98c23e53440a8d16a2bf561bbbb28770718167afca7` |
| `START_PROMPT.md` | 4,885 | `4d05b1b798c69eff130f88a27add8b7de1adadb1fa7ff6b68b0359f1395927c2` |

**r1 manifest：** 12/12 檔案與 `MANIFEST.sha256` 相符；本包以其為基線，不覆寫歷史 raw。

## 3｜B0 五組件與歷史證據（摘要）

| 項 | 路徑 | 狀態 |
|---|---|---|
| B0 單一 MD | `SST_PLP_PH01_W0_B0-MP_單一MD_2026-11-30_r1.md` | 本輪 hash 核對；五組件另核 5/5 |
| R72 B0 | `<LOCAL_ROOT>\FHS-5_Workspace\SST_PH01_W0_B0_R3_20261127` | 原 r34 `B0_COMPLETE`；只承接 |
| R73 B1 | `<LOCAL_ROOT>\FHS-5_Workspace\SST_PH01_W0_B1_20261128` | `B1_NOT_ACCEPTED_PARTIAL`；29/60 可取用 |
| R71 | `<W_ROOT>\71_W0_B0-B3_R7_20261127` | rev6 歷史；非獨立接受 |
| H0 | `<W_ROOT>` | 歷史實作；本輪唯讀 |

## 4｜版本與法位

| 項 | 值 |
|---|---|
| 本包 | `SST_PLP_PH01_W0_B1-MP`／`2026-11-30_r2_CODEX_FINAL` |
| 前版 | GPT WORK r1 `DOCUMENT_CANDIDATE_SELF_CHECKED`；本包 supersedes 文件候選地位 |
| B1–B3 原 active | r7 `ACTIVE_BOUNDED_SPEC`；A5 機械 PASS／semantic NOT_RUN；A6 `AUTHORIZED_FOR_IMPLEMENTATION`；B3 HOLD |
| B4–B8 原 active | r4 `ACTIVE_BOUNDED_SPEC`；A5 round6 ACCEPT；A6 `ACTIVE_AUTHORIZED_FOR_IMPLEMENTATION_BOUNDED_SPEC`；產品 NOT_EXECUTED |
| B0 | r34 `B0_COMPLETE` 原 scope；`WIN-056f06fe7b02` CLOSED；source_manifest UNVERIFIED |
| 本包產品 | `PRODUCT_ACTUAL=NOT_EXECUTED`；`FIN_ORDER=DENY` |

## 5｜不可散布與去敏

- `LOCAL_ONLY` 原值、credentials、私鑰、個資、第三方限制內容不進本包、不進 Repo。
- Repo 只放合法去敏投影；local raw 留合法本地區。
- 本檔不含 token、密碼、私鑰或可還原秘密的片段。
