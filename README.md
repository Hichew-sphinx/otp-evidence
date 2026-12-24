銀行 App OTP 簡訊 API 靜態分析

1.研究目的

本專案參考論文
《App-based detection of vulnerable implementations of OTP SMS APIs
in the banking sector》，以 JADX 分析 Nueva Santander 8.1.1 APK，
對照作者提出的 P1～P12 特徵，記錄搜尋結果與程式碼證據。

本次工作為部分重現，分析範圍以靜態程式碼為主。

2.分析工具與樣本

- 工具：JADX GUI 1.5.7
- 樣本：Nueva Santander 8.1.1
- 套件名稱：es.bancosantander.apps.beta

3.重現步驟

1. 使用 JADX 開啟指定 APK。
2. 依論文 Table 5～7 的特徵搜尋程式碼。
3. 開啟搜尋結果，檢查方法內容與呼叫關係。
4. 保留類別名稱、行號及關鍵程式碼截圖。
5. 記錄是否命中原始特徵，以及是否確認相關行為。

搜尋命中僅代表找到候選位置，仍需檢查實際用途。

4.目前結果摘要

| 特徵 | 檢查項目 | 本次結果 | 證據與限制 |
|---|---|---|---|
| P1 | SMS Retriever API 識別特徵 | 特徵命中 | 在 SDK 中找到 `SmsRetriever.API`，支持 APK 包含相關 API 元件。 |
| P2 | 取得使用者電話號碼 | 未確認原始特徵 | 找到 `setPhoneNumberIdentifierSupported(boolean)` 定義，但未找到傳入 `true` 的呼叫，也未確認 `getParcelableExtra(Credential.EXTRA_KEY)`。 |
| P3 | 啟動 SMS Retriever | 找到直接靜態證據 | 在 `LisboaScaOtpPresenter` 找到 `SmsRetriever.getClient(...)` 與 `startSmsRetriever()` 呼叫。 |
| P4 | 將電話號碼傳送至伺服器 | 找到間接行為證據 | 追蹤到電話號碼參數被填入 SOAP 的 `<telefono>` 欄位，請求交由執行器處理。與作者列出的 JSON 特徵不同，尚未確認實際傳送及與 P3 流程的關聯。 |
| P5 | 接收並讀取簡訊 | 找到直接靜態證據 | 廣播接收器使用 `SMS_RETRIEVED_ACTION`、`EXTRA_STATUS` 與 `EXTRA_SMS_MESSAGE`，成功時讀取簡訊並交由後續方法處理。 |
| P6 | 將 OTP 傳送至伺服器 | 未確認原始特徵 | 已檢視的 `tokenId`、`postData` 結果尚未建立 OTP 傳送關聯。另有 SOAP 驗證請求線索，但尚未完整連結至簡訊取得的 OTP。 |
| P7 | 取得套件名稱 | 特徵命中；App hash 用途未確認 | 找到 `getPackageName()` 與回傳套件名稱的方法。已追蹤的用途涉及版本資訊、設定頁面及商店連結，尚未連結至 App hash 生成。 |
| P8 | 取得 App 簽章憑證 | 找到補充線索 | SDK 中找到讀取 `PackageInfo.signatures` 的方法，但未確認作者的 `toCharsString()` 特徵或 SMS App hash 用途。 |
| P9 | 對套件名稱與簽章憑證的串接結果計算 SHA-256 | 運算特徵命中；完整行為未確認 | `e.i.a.c(String)` 使用 SHA-256，但尚未證明輸入為套件名稱與簽章憑證的串接結果；已觀察到偏好設定鍵值處理用途。 |
| P10 | 將摘要結果進行 Base64 編碼 | 運算特徵命中；App hash 用途未確認 | `e.i.a.c(String)` 將 SHA-256 摘要交給 `Base64.encodeToString(...)`，但尚未連結至 SMS App hash 生成。 |
| P11 | 截取 App hash 所需長度 | 關鍵字命中；目標行為未確認 | 找到多筆 `copyOfRange`。已檢視者涉及陣列處理、金鑰分段、文字解析或堆疊處理，尚未確認 App hash 的截取行為，亦未完成所有候選位置的追蹤。 |
| P12 | 將 App hash 傳送至伺服器 | 未確認 | 已檢視的 `"hash"` 結果涉及行銷或歸因資料，尚未建立 SMS App hash 生成與傳送的資料流關聯。 |

完整 P1～P12 結果與截圖請參閱研究報告。

5.研究限制

- 僅分析單一歷史版本 APK。
- 程式碼混淆與反編譯錯誤可能影響搜尋。
- 未確認不代表該行為不存在。
- 靜態程式碼無法證明實際執行成功或伺服器接收結果。
- 命中特徵不等於已確認漏洞。

6.參考資料與 AI 使用說明

- 參考論文：
  App-based detection of vulnerable implementations of OTP SMS APIs
  in the banking sector.
- DOI：https://doi.org/10.1007/s11276-023-03455-w
- AI 協助範圍：程式碼解讀、文字整理與圖片標註。
- 證據判斷以原始程式碼與原始截圖為依據。