# 研究設計與查核說明

## 樣本識別

- 檔名為 Nueva Santander_8.1.1_apkcombo.com.apk，套件 es.bancosantander.apps.beta，版本 8.1.1，versionCode 90010026。
- 反編譯環境為 Windows、JADX GUI 1.5.7。摘要列出三個 DEX。狀態列曾出現 64 個錯誤與 1,091 個警告，未逐一歸因。
- 下列指紋依 [E02](../evidence/E02.png) 轉錄。它描述安裝檔，與簡訊 App hash 和本專案 SHA256SUMS 三者各有不同用途。重算實驗不需要下載樣本。

```text
04E524DB5BC4DE91177CF8D82A096D786B6712599A78C8B85B64A865C327213F
```

## 可查核的人工步驟

先比對 [證據索引](../evidence/notes.md) 與 [觀察表](../data/observations.csv)，查核每筆的用途、對象與方向。對 E04 需同時看見取得 client 及啟動監聽。E05 則核對廣播動作、成功狀態及讀取訊息。對 N07 要區分函式本體與外部使用結果的位置。文字筆記是人工摘要，證據強度受所提供選段限制。

| 欄位 | 意義 |
|---|---|
| id | 單一觀察識別碼，R01 至 R20 |
| p | P1 至 P12 的原論文編號 |
| signal | 人工編碼的可見動作或未命中紀錄 |
| context | 由操作者提供的片段所判讀的用途，須符合程式列舉的類型 |
| source | E 表示裁切截圖，N 表示文字紀錄。對 P3、P5，來源相同作為同一片段的近似 |
| note | 可讀說明，程式不依文字猜測安全性 |

## 判定規格與範例

本工具重算固定樣本，不負責自動分類新應用程式。原論文表中以直線分隔的字串為替代選項。本次在字詞比對後額外判讀上下文，四級不屬於原論文定義。每項特徵按下列順序取第一個符合的等級。

1. A。P3 須同一來源的 get_client、start_listener。P1 須 api_constant 及上述 P3 條件。P5 須同一來源的 sms_action、sms_status、sms_text。
2. B。P6 出現確認訊息的 otp_field，限於支持樣板具備該欄位。
3. C。含 [review.py](../review.py) 的 CANDIDATES 集合中任一訊號，只能確認相關字詞、通用操作或片段。
4. D。其他合規紀錄，包括僅見宣告、地址資料、畫面電話、無明示電話的請求樣板及未命中。缺少整個特徵將拋出錯誤，不會自動補 D。

範例一，R04、R05 來源都是 E04，因此 P3 為 A。若單獨拿掉 R05，P3 和依賴它的 P1 同時變成 C。範例二，P6 同時包含 R11 與 R12。只有 R12 能支持 B，若只保留 R11 則降為 C。

## 敏感度與測試

每輪從完整觀察集各移除一筆，若原特徵只有單筆觀察便跳過。以「至少一個分級改變」為一次變動，兩個分級同時改變仍只計一次。五個單筆特徵排除後剩 15 輪。R04、R05、R08、R09、R10 和 R12 分別移除時有變動，合計 6 輪。此實驗測量分類對輸入的敏感度，並無估算原始 APK 的安全風險。

另以公開字串 abc 做功能測試。SHA-256 的 32 位元組摘要經標準 Base64 編碼後，長度為 4 × ⌈32 / 3⌉ = 44。預期值在單元測試中固定。這項測試不涉及取得銀行憑證，也不證明簡訊識別碼的用途。

SHA256SUMS 用於檢查封裝後是否有檔案異動，不提供作者身分驗證。若文字檔被作業系統改為 CRLF，verify.py 僅在原始位元組不符時，會對指定的文字副檔名還原 LF 後再次檢查。

## References

1. Aparicio, A., Martínez-González, M. M., & Cardeñoso-Payo, V. (2024). [App-based detection of vulnerable implementations of OTP SMS APIs in the banking sector](https://doi.org/10.1007/s11276-023-03455-w). Wireless Networks 30, 6451–6464. 表 5–7、10–12、圖 9 及第 6 節。
2. Google. [SMS Retriever API overview](https://developers.google.com/identity/sms-retriever/overview).
3. Google. [Perform SMS Verification on a Server](https://developers.google.com/identity/sms-retriever/verify).
4. Lei, Z., Nan, Y., Fratantonio, Y., & Bianchi, A. (2021). [On the Insecurity of SMS One-Time Password Messages against Local Attackers in Modern Mobile Devices](https://doi.org/10.14722/ndss.2021.24212). NDSS.
5. 原論文註 7 所列 [Zenodo 樣本資料集](https://doi.org/10.5281/zenodo.7655968)。
6. Skylot 等。[JADX](https://github.com/skylot/jadx)。
