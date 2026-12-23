# Lattes2Orcid — 使用手冊

**版本 1.0.0** · 作者：**Melhym Quemel** — <mpquemel@gmail.com> · [專案頁面](https://github.com/mpquemel/lattes2orcid)

## 1. 說明

**Lattes2Orcid**（`lattes2orcid`）可將 **Lattes Curriculum**（巴西 CNPq）的 XML 檔案轉換為三個檔案，協助將研究人員的資料匯入 **ORCID**：

1. **包含出版品的 BibTeX（`.bib`）檔案** — 用於匯入至 ORCID **Works**（Works → Add → Add BibTeX）。此檔案僅包含書目出版品。
2. **ORCID 3.0 XML**，包含學歷與專業經歷 — 可搭配 ORCID API 使用，或作為結構化參考資料。
3. **無障礙 HTML 指南** — 整理好可直接手動填入 ORCID 的 Education 與 Employment 資料，並採用標題結構，方便使用 NVDA 的 **H**、**K** 與方向鍵閱讀。

主要目的是將**出版品**與**所屬機構經歷**分開，避免 Lattes 項目在 ORCID 中常被歸類為「其他著作」的問題。

## 2. 系統需求

- **NVDA 2026.1 或更新版本**（Python 3.13，64-bit）。
- **Windows 10 或更新版本**。
- **您的 Lattes Curriculum XML 匯出檔**（從 CNPq Lattes 平台下載）。
- XML 檔案所在資料夾的寫入權限（三個輸出檔案將建立於同一資料夾中）。
- **不需要網際網路連線。**

## 3. 安裝

1. 下載 `lattes2orcid-1.0.0.nvda-addon` 安裝套件。
2. 直接開啟該檔案，或前往 **NVDA 功能表 → 工具 → 附加元件商店 → 從外部來源安裝**，並選取剛下載的檔案。
3. 確認安裝提示，並在系統詢問時重新啟動 NVDA。
4. 按下 **NVDA+Shift+Alt+L** 即可開始使用。

若日後要移除：**NVDA 功能表 → 工具 → 附加元件商店 → 已安裝的附加元件 → Lattes2Orcid → 移除**。

## 4. 指令與鍵盤快速鍵

| 快速鍵 | 類別 | 動作 |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | 開啟檔案選擇視窗，以選取 Lattes XML 檔案。 |

> **備註：** 在舊版本中，快速鍵為 **NVDA+L**，但該按鍵在 NVDA *Laptop* 鍵盤配置中是朗讀目前行的內建指令。為避免衝突，快速鍵已變更為 **NVDA+Shift+Alt+L**。您可以在 **NVDA 功能表 → 偏好設定 → 輸入手勢 → Lattes2Orcid** 中自訂其他手勢。

## 5. 逐步使用說明

1. 從 CNPq Lattes 平台匯出您的 Lattes Curriculum XML 檔案並儲存到電腦中（例如 `4629884576807167.xml`）。
2. 按下 **NVDA+Shift+Alt+L**。此時會開啟檔案選擇對話方塊。
3. 選取該 XML 檔案並按下 **Enter**。
4. 附加元件會報讀 `正在將 Lattes 轉換為 ORCID...` 並在背景執行轉換。
5. 完成後，會在 **XML 檔案所在的相同資料夾**中建立三個檔案：

| 檔案 | 內容 |
|---|---|
| `<檔名>_publicacoes.bib` | 包含出版品的 BibTeX 檔案（匯入至 ORCID Works） |
| `<檔名>_orcid_afiliacoes.xml` | 包含 Education 與 Employment 的 ORCID 3.0 XML |
| `<檔名>_guia_orcid.html` | 供手動填寫使用的無障礙 HTML 指南 |

6. NVDA 會報讀 `完成：N 筆出版品，M 筆所屬機構經歷。`，並顯示包含項目數量與各檔案路徑的報告，同時詢問是否要開啟該資料夾。選擇**是**即可在 Windows 檔案總管中開啟。

### 5.1 實際履歷範例

以 XML 檔案 `4629884576807167.xml`（7 筆出版品、6 筆學歷項目與 8 筆經歷項目）為例，附加元件會建立：

- `4629884576807167_publicacoes.bib` — 7 筆 BibTeX 項目（`@article`、`@inproceedings`、`@incollection`、`@mastersthesis`……）；
- `4629884576807167_orcid_afiliacoes.xml` — 6 筆學歷項目與 8 筆經歷項目；
- `4629884576807167_guia_orcid.html` — 包含相同資料的指南。

> **提示：** HTML 指南中會註明對應的 `.bib` 檔案名稱（例如 `4629884576807167_publicacoes.bib`），讓您在 ORCID 中選取檔案時不會混淆。

### 5.2 轉換為 BibTeX 的內容

| Lattes 出版品類型 | BibTeX 類型 |
|---|---|
| 期刊論文 | `@article` |
| 研討會論文（論文集） | `@inproceedings` |
| 專書章節 | `@incollection` |
| 專書 | `@book` |
| 報紙／雜誌文章 | `@article` |
| 博士論文／碩士論文 | `@phdthesis` / `@mastersthesis` |

每筆項目均包含標題、年份、作者（轉換為 `Last, First` 格式）、期刊／書名（journal/booktitle）、卷（volume）、期（number，分冊或系列）、頁碼、ISSN、DOI、URL 以及備註（如有提供則包含 ISBN、日期或性質）。

> **備註：** 僅轉換書目出版品。技術產出（軟體、專利、產品）不包含在此版本中。

### 5.3 ORCID XML 與 HTML 指南包含的內容

- **Education：** 大學部、專科進修、碩士、博士、博士後研究、專業碩士 — 包含機構、科系／課程、起始與結束年份（若仍在學中則留空）。
- **Employment：** 機構與職務（會依序使用 Lattes 填寫欄位 `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`、`ENQUADRAMENTO-FUNCIONAL`、`OUTRO-VINCULO-INFORMADO`、`TIPO-DE-VINCULO`；並會忽略如 `LIVRE` 等 Lattes 佔位值）。

> **備註：** ORCID 的**網頁介面**不支援以 XML 匯入 Education 與 Employment 資料。請使用 **HTML 指南**手動填寫 — 該指南列出每筆項目的 Organization、Department、Degree/Role、Start 與 End，方便直接複製貼上。XML 檔案則供 ORCID API 使用及作為結構化參考資料。

## 6. 設定

本附加元件沒有設定面板，也沒有需要設定的選項。快速鍵可在 **NVDA 功能表 → 偏好設定 → 輸入手勢 → Lattes2Orcid** 中變更。

## 7. 隱私權

本附加元件完全離線運作：僅讀取您選取的 XML 檔案，並在同一個資料夾寫入三個輸出檔案。它不會連線至網際網路，也不會將資料傳送到任何地方。

## 8. 疑難排解

- **「選取 Lattes XML 檔案」** — 對話方塊開啟時未選取任何檔案；請確認 XML 檔案已儲存於磁碟中。
- **「在 XML 中找不到任何項目。」** — 該檔案並非 Lattes Curriculum XML，或未包含書目出版品／所屬機構經歷；請確認從 Lattes 平台匯出的檔案是否正確。
- **「轉換錯誤。請檢查日誌。」** — XML 檔案已損毀或資料夾沒有寫入權限；請至 NVDA 日誌檢視詳細資訊（**NVDA 功能表 → 工具 → 檢視日誌**）。
- **「在此模式下無法寫入磁碟。」** — NVDA 目前處於安全模式，或在目前設定下無法寫入檔案；請在一般工作階段中執行。
- **快速鍵沒有反應** — 請確認**輸入手勢**中的手勢設定，並確認附加元件已啟用。
- **在 ORCID 中項目顯示為「其他著作」** — 這正是本附加元件的設計目的：請僅將 `.bib` 檔案匯入至 **Works**，並使用 HTML 指南手動填寫 Education 與 Employment。

## 9. 版本歷程

### 1.0.0

- 初始版本。
- 將 Lattes XML 轉換為 BibTeX（出版品）、ORCID 3.0 XML（學歷／經歷）及無障礙 HTML 指南。
- 支援 ISSN 與 DOI 處理、Lattes 佔位值過濾、博士後研究及專業碩士。
- 介面與使用手冊已翻譯為 17 種語言。

## 10. 授權條款

GPL v2 — 與 NVDA 採用相同授權條款。

## 11. 致謝

- 作者：Melhym Quemel — <mpquemel@gmail.com>
