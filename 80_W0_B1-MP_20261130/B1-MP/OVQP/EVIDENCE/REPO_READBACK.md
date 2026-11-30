# REPO_READBACK｜公開投影讀回

> 版本：`2026-11-30_r2_CODEX_FINAL`；角色：`80_W0_B1-MP_20261130` 去敏投影的發布與遠端讀回。  
> 不是產品發布、不是 Release、不是產品接受、不是世界效果。

## 1｜Repo 與提交

| 項 | 實際 |
|---|---|
| Repo | `https://github.com/shw097-team/SQS-THC_MVP` |
| 波次 | `80_W0_B1-MP_20261130/` |
| 提交 | `a5188d696e4b1dba728557baf1781834e044d6bc` |
| 父提交 | `236c68fdee005d3e76a6ee6c8c469e1088ffa7fb` |
| Push | `236c68f..a5188d6  main -> main`；exit 0 |
| Force push | 無 |
| Branch protection | 未繞過 |

## 2｜讀回

| 項 | 實際 |
|---|---|
| 遠端 main | `a5188d696e4b1dba728557baf1781834e044d6bc` |
| 讀回方式 | `git ls-remote`；`git cat-file blob <HEAD>:<path>` 原始 bytes；SHA-256 比對 `PUBLISH_MANIFEST.tsv` |
| 讀回檔數 | 21 |
| 失敗 | 0 |
| 結果 | 21/21 bytes／SHA-256 相符 |

## 3｜去敏

- 投影 0 個絕對本地路徑殘留。
- 0 個 token／secret-like pattern。
- 完整 `UNIT_CASE_MAP_*`／`B6_PORT_FIELD_NEG` 不發布；只 stub＋hash。
- 產品 raw／receipt／LOCAL_ONLY 原值不上推。
- 公開 sha 不代本地 raw；本地主用包另有 `MANIFEST.sha256`。

## 4｜邊界

本波只代表文件投影狀態；`CURRENT.json` 不代原 B1–B8 產品 `CURRENT.json`，不宣產品 READY／ACCEPTED／W0 COMPLETE。
