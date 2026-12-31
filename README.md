# Problem Definition｜產品需求定義與設計方向

從一句產品想法或一份規劃書開始，每次回答一個問題，最後得到一份幫助設計師收斂方向的產品需求定義文件。需要時，再用同一個使用者任務比較 2–3 組原創 UI 方案。

適合正在規劃新產品、接手改版需求，或想用品牌色探索介面風格的設計師與產品團隊。預設使用繁體中文。

[會得到什麼](#會得到什麼) · [安裝](#安裝) · [第一次使用](#第一次使用) · [使用範例](#使用範例) · [常見問題](#常見問題)

## 會得到什麼

預設產出一份可單獨分享的 HTML 文件，包含七個章節。

| 章節 | 幫助設計師決定什麼 |
| --- | --- |
| 1. 問題與設計目標 | 為誰解決什麼問題，用什麼指標判斷 |
| 2. 產品設計方向 | 三項設計原則，該做與避免的做法 |
| 3. 網站架構優化 | 主選單的保留、合併與移除，優化後架構圖 |
| 4. 優化項目 | 先改什麼，如何驗收 |
| 5. 關鍵頁面設計重點 | 每頁的任務、區塊重點、進度與例外狀態 |
| 6. 設計規範 | 色彩用途與限制、插畫風格 |
| 7. 時程與待確認事項 | 設計工時預估、待決事項與風險 |

沒有數據或尚未定案的內容會標示「假設」「建議」或「待確認」。也可以只做一頁問題摘要，或接著做風格提案。

## 安裝

先查看 [SKILL.md](SKILL.md)、[對比計算程式](scripts/contrast.py) 和 [文件檢查程式](scripts/check_document.py)。依使用環境選一種方式，保留整個資料夾結構。

### Claude 網頁版與桌面版

1. 在 GitHub 選 **Code → Download ZIP**，解壓縮後把 `problem-definition-main` 改名為 `problem-definition`。先確認打開這個資料夾就看得到 [SKILL.md](SKILL.md)。
2. 重新壓縮整個 `problem-definition` 資料夾。壓縮檔內應該只有一層同名外框，主檔路徑為 `problem-definition/SKILL.md`。單純修改 ZIP 檔名不會改變內部結構。
3. 到 **Settings → Capabilities** 開啟 **Code execution and file creation**（新版稱 **Create and edit files**）。團隊帳號也需要工作區允許使用 Skills。
4. 開啟 [Plugins](https://claude.ai/plugins)，點 **Add → Upload plugin** 並上傳重新打包的 ZIP。若側欄仍顯示 **Customize**，選 **Customize → Skills → ＋ → Create skill → Upload a skill**。
5. 確認已啟用後，在新對話貼上「請使用 problem-definition，幫我規劃一款室友分工 App。一次只問一題並附建議答案。」回覆「好」測試是否進入下一題。

### Claude Code

在 macOS 或 Linux 終端機執行以下指令，安裝到本機個人目錄。

```sh
mkdir -p "$HOME/.claude/skills"
git clone https://github.com/eleanorewu/problem-definition.git "$HOME/.claude/skills/problem-definition"
```

只想在單一專案使用時，改放到專案的 `.claude/skills/problem-definition/`。在 Claude Code 輸入 `/problem-definition 我想改善手機上的文章閱讀體驗`。下方範例中的 `$problem-definition` 是 Codex 寫法，請改用斜線指令。

Claude 使用 [SKILL.md](SKILL.md) 與配套資料。介面圖示和預設提示依平台而異。要搜尋公開作品，需有可用的網路搜尋工具。若來源需登入，可能只能提供部分參考。

[Claude 安裝說明](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [ZIP 結構](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Claude Code 文件](https://code.claude.com/docs/en/skills)

### Codex 個人安裝

在 macOS 或 Linux 終端機執行以下指令。需要 Git。

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/eleanorewu/problem-definition.git "$HOME/.agents/skills/problem-definition"
```

Windows PowerShell 使用以下指令。

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/.agents/skills"
git clone https://github.com/eleanorewu/problem-definition.git "$HOME/.agents/skills/problem-definition"
```

不使用 Git 時，在 GitHub 點 **Code → Download ZIP**。解壓縮後將含有 SKILL.md 的資料夾改名為 `problem-definition`，移到使用者家目錄下的 `.agents/skills/`。

若只想在特定專案使用，將整份資料夾放在該專案根目錄下的 `.agents/skills/problem-definition/` 即可。個人與專案安裝擇一，以免清單出現兩個同名項目。

### ChatGPT

若帳號有開放 Skills 上傳功能，在側欄開啟 **Plugins → Skills → Add → Upload from your computer**。依上傳視窗支援的格式選取下載的完整 Skill，保留說明、參考文件、圖示與程式。完成掃描後確認清單中出現 **Problem Definition｜產品需求定義與設計方向**。如果已經安裝同名版本，可直接使用原版本。

若看不到上傳選項，請確認工作區權限，或使用上方的 Codex 安裝方式。

## 第一次使用

開啟新對話，在 Codex 輸入 `$problem-definition` 選取 Skill，或在 ChatGPT 選取已安裝的 Skill，再貼上這段需求。

> 我想做一款讓室友分配家事的手機 App。請一次問一題，每題給一個我可以直接採用的答案。

**第一輪可能會看到**

> 這個產品最想解決哪一個問題？
>
> 建議答案　讓每位室友能在出門前看清楚今天輪到自己做的家事，減少反覆傳訊息確認的時間。
>
> 回「好」採用，或直接改寫。

若收到一題與一個建議答案，回「好」確認它會接續下一個未決問題。已有的規格或原型可一起提供，省去重複回答。

| 你的回覆 | 接下來的動作 |
| --- | --- |
| 好 | 採用當前建議，進到下一題 |
| 改成每週輪班，不用每天排 | 更新已知條件，調整後續問題 |
| 跳過 | 將這項保留為待確認 |
| 上一題 | 重新打開前一個決策 |
| 整理目前進度 | 顯示已確認資訊及當前問題 |

## 使用範例

### 整理成產品需求定義文件

> $problem-definition 我要改版一個線上課程網站，附上現有網址、規劃書和 Figma 連結。請先讀完資料，只問缺少的部分，再產出產品需求定義文件。

Skill 會先讀取可用資料，確認設計方向後才產出完整文件。讀取 Figma 或網站需要使用環境提供相應工具，無法讀取時可改附截圖或 PDF。

### 修改已完成的文件

> $problem-definition 這是我調整後的產品需求定義文件。會員功能改到下一階段，請同步更新相關章節。

### 只需要問題定義

> $problem-definition 我想改版一個食譜網站，讀者常在備料時反覆滑動找份量。請先釐清問題，完成一頁摘要就停下來。

摘要會整理目標、使用者、情境、阻礙與影響、已知證據、假設、首版範圍與驗證任務。採納建議不等於完成使用者研究。

### 已有 CI，想延伸品牌色

> $problem-definition 我會附 Logo。主色是 #18735E，輔色是 #FFC467。請保留品牌原色，用同一個預約畫面比較兩套配色，列出按鈕、文字、背景及焦點色的用途。

圖片估色會標示為近似值。品牌原色不適合文字時，會提出對比更清楚的搭配。

### 沒有 CI，想探索設計方向

> $problem-definition 我要設計一個城市散步網站，沒有 CI。我喜歡日系雜誌的留白與低彩度色彩。請引導我確認需求，再做兩組行程詳情頁提案。

可貼參考圖或作品連結。確認問題定義後會嘗試查找 Mobbin、Pinterest 和 Dribbble，附可核實的作品來源，重新設計示意畫面。完整提案會比較資訊層級、操作路徑、色彩、字體、動效及驗證方式。只比較配色時則固定內容與版面。

## 常見問題

**一定需要 Python 嗎？**

訪談不需要。要單獨使用對比工具，請在本儲存庫根目錄以 Python 3 執行以下指令，無需第三方套件。

```sh
python3 scripts/contrast.py '#193C36' '#FBFAF5'
```

預期結果為 `11.5423:1 | >=4.5 True | >=3 True`。僅適用於兩個不透明的六位 HEX 色碼。這項檢查無法代替整體無障礙測試。

**為什麼沒有作品連結或 HTML 檔？**

外部搜尋與檔案輸出取決於使用環境。無法查看原作時，會標明限制。無法輸出附件時，可要求提供完整 HTML 原始碼。

**工時估算準確嗎？**

文件會列出設計工時的預估範圍、估算前提與合計。參考值是排程起點，不是統計數據。建議填入團隊的實際工時，逐步校正。

**如何檢查產出的文件？**

在本儲存庫根目錄執行以下指令，檢查章節、未填欄位、空白儲存格與工時加總。無需第三方套件。內容是否合理仍需人工閱讀。

```sh
python3 scripts/check_document.py 產品需求定義文件.html
```

**如何更新？**

用 Git 安裝時，進入安裝目錄後執行 `git pull --ff-only`。若有自行修改，先備份。手動安裝者可重新下載並比對版本。

## 延伸閱讀

- [Codex Skills 官方文件](https://developers.openai.com/codex/skills/)
- [ChatGPT Skills 官方說明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [產品需求定義文件規則](references/document.md)
- [配色提案規則](references/color.md)
- [設計研究與比較規則](references/directions.md)
