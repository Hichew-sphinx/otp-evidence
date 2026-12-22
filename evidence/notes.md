# 人工觀察紀錄與出處

樣本為 Nueva Santander 8.1.1，套件名 es.bancosantander.apps.beta。以下是使用者在 Windows 以 JADX 1.5.7 操作後提供的截圖與選段摘要。截圖只裁切相關畫面，移除不必要的路徑。N01 至 N09 為文字紀錄，沒有另附完整反編譯檔。JADX 顯示的短名稱可能因設定而改變。沒有使用銀行帳號、實際驗證碼或伺服器回應。

| 圖檔 | 可核對內容 |
|---|---|
| [E01](E01.png) | Manifest 版本與套件 |
| [E02](E02.png) | PowerShell 顯示的 APK SHA-256，非簡訊 App hash，未重新取得原檔計算 |
| [E03](E03.png) | SmsRetrieverClient 中的 API 常數 |
| [E04](E04.png) | LisboaScaOtpPresenter.h6 第 244、252 行。取得 client 並要求啟動監聽 |
| [E05](E05.png) | broadcast_receivers.a.onReceive 第 19、21、30 行。檢查動作、狀態與讀取本文 |
| [E06](E06.png) | HintRequest.Builder 宣告，未見呼叫時傳入 true |
| [E07](E07.png) | tokenId 搜尋畫面，兩列為 GoogleSignInAccount |
| [E08](E08.png) | hash 搜尋畫面，Salesforce 與 EMMA 的三列 |
| [E09](E09.png) | e.i.a.c(String) 的摘要編碼回傳行 |
| [E10](E10.png) | 單次畫面顯示 64 個錯誤與 1,091 個警告，並未逐項排查 |
| [E11](E11.png) | Summary 列出三個 DEX |

## N01　物件型別

在 getParcelableExtra 結果中，UserAddress.fromIntent 取 EXTRA_ADDRESS 並轉為 UserAddress。本次檢閱未見 Credential.EXTRA_KEY 的相符呼叫。E06 也只顯示方法宣告。

## N02　畫面資料

WithdrawMoneyHistoricalDetailPresenter 第 184–185 行讀取 getTelefonoOTP()，與 issuerPhone 標籤組成提款歷史明細畫面的項目。這段沒有顯示網路傳送。

## N03　申請樣板

觀察到 solicitarOTPSCALa 與 UserDataDTO.getDataUserWithContractCMC()。該 XML 片段列出公司、通路、銀行與分行、產品及合約編號。可見欄位沒有明示電話。無法據此判定其他欄位、請求或後端如何決定收件人。

## N04　確認樣板

在 confirmarSCALa 的 SOAP 樣板中可辨認 claveOTP 欄位。這可支持程式有組裝確認訊息的邏輯。沒有驗證該值是否來自 SMS Retriever，沒有擷取網路傳輸或後端結果。此紀錄沒有列作原論文 JSON 形式的直接重現。

## N05　套件名稱

getPackageName 的搜尋結果包括 AndroidX 及其他函式庫的通用用法。僅憑方法名無法辨識它與 SMS 的關係。

## N06　未命中的查詢

操作者回報搜尋 toCharsString 沒有結果。補充查詢 substring(0, 11) 同樣未命中。兩者均為負面搜尋紀錄，沒有獨立的全量索引佐證。

## N07　圖 9 的上下文

提供的 e.i.a 類別實作 SharedPreferences。c(String) 將輸入轉成 UTF-8 位元組，取 SHA-256 摘要後用 Base64 編碼。例外訊息 Problem generating hash、欄位 f5293d、f5294e 與論文圖 9 相符。從使用者貼上的文字（含空行）第 184、510、674 行，可見寫入、查詢是否存在、讀取字串都以 c 的結果作為偏好設定的鍵名。這證明有此用途，未排除其他用途。作者原圖並未標出完整套件名。

## N08　範圍複製

copyOfRange 匯出中可見 Google common 的 0 到 25（不含終點）與其他依參數決定範圍的呼叫。沒有確認取出簡訊識別字串所需的 11 個字元。位元組與字元的單位須分開。

## N09　本機快取

另一個 SHA-256 候選位於 e.b.a.a.a.b.c.b 的位元組處理方法。提供的使用情況截圖與類別顯示它參與 SharedPreferences 本機快取初始化。沒有證據將這個呼叫連到 SMS 識別碼。

## 記錄範圍

E08 的 Salesforce 程式逐一讀入現有 JSON 欄位。EMMA AttributionCampaign 中 hashSource 與日期、歸因視窗一起轉為 JSON。兩者都沒有顯示 SMS 識別碼的發送。搜尋結果中的第三方函式庫屬於原權利人。本資料夾用於教學查核，沒有收錄 APK、全文原始碼或實際交易記錄。
