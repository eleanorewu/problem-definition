# Problem Definition｜產品問題定義與設計方向

從一句產品想法開始，每次回答一個問題。確認需求後，用同一個使用者任務比較 2–3 組原創 UI 方案，決定下一步要驗證什麼。

適合正在規劃新產品、接手改版需求，或想用品牌色探索介面風格的設計師與產品團隊。預設使用繁體中文。

[安裝](#安裝) · [第一次使用](#第一次使用) · [使用範例](#使用範例) · [常見問題](#常見問題)

## 安裝

先查看 [SKILL.md](SKILL.md) 和 [對比計算程式](scripts/contrast.py)。依使用環境選一種方式，保留整個資料夾結構。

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

若帳號有開放 Skills 上傳功能，在側欄開啟 **Plugins → Skills → Add → Upload from your computer**。依上傳視窗支援的格式選取下載的完整 Skill，保留說明、參考文件、圖示與程式。完成掃描後確認清單中出現 **Problem Definition｜產品問題定義與設計方向**。如果已經安裝同名版本，可直接使用原版本。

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

**可以自動完成工時估算嗎？**

這份 Skill 聚焦問題定義與設計方向。說明中提及的 product-discovery-brief 是另一套獨立工具，本儲存庫未包含該工具。一般訪談與配色提案可單獨使用。

**如何更新？**

用 Git 安裝時，進入安裝目錄後執行 `git pull --ff-only`。若有自行修改，先備份。手動安裝者可重新下載並比對版本。

## 延伸閱讀

- [Codex Skills 官方文件](https://developers.openai.com/codex/skills/)
- [ChatGPT Skills 官方說明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [配色提案規則](references/color.md)
- [設計研究與比較規則](references/directions.md)
