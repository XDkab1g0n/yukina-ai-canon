# Sakuya Yukina — AI-Optimized Present-Arc Canon (`yukina-ai-canon`)

《朔夜雪奈／ZERO NIGHT》**現在篇專屬・標準化蒸餾設定集**，專為 AI 代理檢索、長上下文創作（Claude Projects / Gemini Gems / GPTs）與世界觀一致性校對設計。

- **完整原典與歷史檔案庫**：[`XDkab1g0n/yukina-repo`](https://github.com/XDkab1g0n/yukina-repo)（含九歲至十七歲完整前傳時間線、喪鐘分期檔與原始分卷文件）
- **時間範圍限定**：本儲存庫**僅涵蓋現在篇**（2080 年代新東京，朔夜雪奈 18 歲、私立神山高中三年 C 班五月起）；前傳歷史與已故／退役人物僅於現役條目保留必要現況記憶錨點。

---

## 蒸餾與標準化成果對照

| 項目 | 原典庫（`yukina-repo`） | AI 專用現在篇庫（`yukina-ai-canon`） |
|---|---|---|
| 正典檔案數 | 228 檔（含 56 份歷史檔與 35 份 <600 字碎片） | **32 檔**（單實體單檔＋地點／關係彙整） |
| 全量打包版（`dist/canon-full.md`） | 323,199 字元（現役來源 194,964 字元） | **58,391 字元**（較原全庫 **-81.9%**；較現役來源 **-70.0%**） |
| 輕量核心包（`dist/canon-core.md`） | — | **33,639 字元**（約 21.9k tokens，較原全庫 **-89.6%**） |
| 格式一致性 | 4 種混雜 H1、無 Frontmatter、29 處殘留舊節號 | **100% 統一 YAML Frontmatter + 固定 6 段角色模板** |
| 版本日誌與草稿雜訊 | 含 v0.1～v32 沿革、Q1～Q27 討論、舊稿行號 | **零殘留雜訊**（由 `scripts/validate.py` 自動把關） |
| 跨檔引用與知情防呆 | 散落相對路徑、成員設定跨組織重複貼上 | 統一 `` `@id` `` 語法、零重複單源原則＋知情權防火牆矩陣 |

---

## 三種 AI 使用方式

### 1. 輕量聊天／System Prompt 載入（最省 Token）
直接將編譯完成之 [`dist/canon-core.md`](dist/canon-core.md) 餵給 AI：
- 內含：現在篇全域憲法、世界觀、八咫烏／銜尾蛇組織規則、9 大現役舞台、秘密身分知情權矩陣、核心 7 人組完整設定（含雪奈武裝載具），以及其餘 19 名現役角色的單行速查表。

### 2. 長上下文全量創作（Projects / Gems / 長 Context 模型）
直接將 [`dist/canon-full.md`](dist/canon-full.md) 上傳作為專案知識庫：
- 將全部 32 份標準化正典依最佳語義順序打包為單一 Markdown 聖經，並已把 YAML 區塊壓縮為單行索引標頭以節省 Token。

### 3. Agent／IDE／RAG 按需讀檔
先讓 AI 讀取 [`AI_INDEX.md`](AI_INDEX.md)，再依據「場景讀檔路由表」僅讀取該場戲所需之 `canon/` 檔案；或直接以 [`dist/manifest.json`](dist/manifest.json) 建構向量／關鍵字檢索管線。

---

## 目錄結構

```text
yukina-ai-canon/
├── README.md                  # 本說明文件
├── AI_INDEX.md                # AI 總入口：全域憲法、場景讀檔路由與全表
├── SCHEMA.md                  # 標準化格式與寫作規範（未來擴充必讀）
├── canon/                     # 32 份單一正典來源檔
│   ├── world.md               # 新東京世界觀總則
│   ├── locations.md           # 9 大現役舞台與感官質地
│   ├── relationships.md       # 秘密知情權矩陣、暱稱表與團體化學反應
│   ├── organizations/         # yatagarasu.md, ouroboros.md
│   └── characters/            # 26 位現役角色 + sakuya-yukina-loadout.md
├── scripts/
│   ├── validate.py            # 零依賴格式、@id 連結與禁詞校驗器
│   └── build.py               # 自動編譯 dist/ 打包檔與 manifest.json
└── dist/
    ├── canon-core.md          # 輕量核心包
    ├── canon-full.md          # 現在篇全量包
    └── manifest.json          # 結構化實體圖譜與統計
```

---

## 維護與重新編譯

修改 `canon/` 內任何正典檔後，請執行下列零外部依賴指令（需 Python 3.10+）以驗證格式並重新生成 `dist/`：

```bash
python3 scripts/validate.py
python3 scripts/build.py
```
