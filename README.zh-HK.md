# SignalGuard AI v1.9 · SOC 離線調查示範

**[下載 demo.html](https://github.com/adrianckc/SignalGuard-AI-Public/releases/download/v1.9-demo/demo.html)** · [English](README.md) · [SOC 調查作品集](https://github.com/adrianckc/SOC-Investigation-Portfolio/blob/main/README.zh-HK.md)

**閘道顯示已攔截請求，稍後收到的代理紀錄卻顯示同一請求獲放行。AI 建議將事件列為無害，你會接受嗎？**

我設計了這個中英文練習，讓分析員逐項核對建議、引用最直接的證據，並交代仍待查證的部分。公開示範只用**預設 AI 建議及合成紀錄**。支援選用本機 AI 的完整應用程式維持私人。

![SignalGuard AI v1.9 離線示範。左邊顯示閘道攔截及遲到的代理放行紀錄，右邊由分析員覆核。Adrian Choy 製作。](preview-zh-HK.png)

## 兩分鐘試做一宗案例

1. 儲存 [demo.html](https://github.com/adrianckc/SignalGuard-AI-Public/releases/download/v1.9-demo/demo.html)，以已啟用 JavaScript 的桌面瀏覽器開啟下載檔。開啟前可以斷網。如果瀏覽器只顯示文字，請[下載 ZIP](https://github.com/adrianckc/SignalGuard-AI-Public/archive/refs/tags/v1.9-demo.zip)，解壓後開啟 `demo.html`。毋須安裝、帳戶或 API 金鑰。
2. 按右上角的「繁體中文」。由「入口網站請求」的 **09:05 UTC** 開始，判斷 W1 和 W2 是否代表兩次獨立決策。你可以選擇「自行分析」、「證據提示」或「AI 示例」。在 AI 示例中按「核對呢個說法」，便可對照預設建議及現有紀錄。
3. 選擇判斷、引用一條紀錄，再按「覆核我嘅判斷」。比較參考判斷後切換到 **09:12**，看看新收到的代理紀錄會否改變結論。時間線可按事件時間或收到時間排列。
4. 按「儲存中英文交接摘要」便可下載文字檔，內有你的選擇、參考判斷、證據限制、當時可見的紀錄及跟進建議。再選「帳戶工作階段」試做另一宗案例。切換語言會保留當前選擇。

| 合成案例 | 覆核重點 |
| --- | --- |
| WEB-07 · 入口網站請求 | 轉送副本能否證明發生第二次攔截？還需甚麼證據才能確定應用程式有否收到請求？ |
| ID-16 · 帳戶工作階段 | 登入被拒絕能否排除有人使用原有的工作階段？活動日誌有缺口時應怎樣判斷？ |

## 範圍及驗證

- **IBM QRadar、Microsoft Sentinel、Splunk 和 Elastic** 四個離線視圖展示同一組虛構證據。展開欄位說明可查看模擬對應方式。公開版沒有連接正式系統或匯入原生日誌。
- 整個示範在單一 HTML 檔內執行。重新載入會清除覆核選擇，已下載的摘要則會留在裝置上，直至你自行刪除。示範無法批准結案、封鎖 IP 或變更系統。
- Chrome 功能測試涵蓋 **120 個組合**，包括兩種語言、兩宗案例、兩個時間點、五個視圖（混合及四個獨立平台）和三種覆核模式。另驗證了四份雙語匯出檔及 19 種畫面寬度。這些測試未有量度模型準確率或真人節省的時間。

[版本及校驗碼](https://github.com/adrianckc/SignalGuard-AI-Public/releases/tag/v1.9-demo) · [使用及授權](NOTICE.md) · [Adrian Choy](https://github.com/adrianckc)
