# 銀行 App 如何接收簡訊驗證碼？

高等密碼學期末專題 · Nueva Santander 8.1.1 單一歷史樣本的靜態分析與重現

[10 頁技術報告](docs/report.pdf) · [5 分鐘字幕展示影片](docs/demo.mp4) · [原始觀察](data/observations.csv) · [證據索引](evidence/notes.md) · [測試結果](results/tests.txt)

影片為 1080p、5 分鐘、繁體中文字幕，沒有旁白。若瀏覽器未內嵌播放，請從影片頁面下載原檔。報告另附 [可編輯 HTML 來源](docs/report.html)，需保留相鄰的 evidence 資料夾。

## 問題與結果

本專題依據 [Aparicio 等人（2024）](https://doi.org/10.1007/s11276-023-03455-w) 表 5–7、11–12 和圖 9，檢查哪些程式片段支持使用 SMS Retriever，以及一般摘要和編碼運算是否足以辨識用途。單一舊版 APK 的觀察無法代表現行銀行服務。

| 本次判讀 | 特徵 | 筆數（以特徵為單位） |
|---|---|---:|
| A　直接支持 | P1、P3、P5 | 3 |
| B　補充支持 | P6 | 1 |
| C　候選 | P7、P9、P10、P11、P12 | 5 |
| D　證據不足 | P2、P4、P8 | 3 |

本機偏好設定也使用與原論文圖 9 高度相符的方法。這項觀察說明了為什麼要檢閱呼叫端。確認訊息中可見 SOAP 欄位，無法僅據此證實 SMS 驗證碼已送出。現有結果不足以判定伺服器是否採用 App 提供的識別碼，亦未確認安全漏洞。

## 重算實驗

已在 Linux 的 CPython 3.12.16 測試。使用標準函式庫，無須安裝第三方套件、JADX 或 APK。若沒有 Python，可從 [Python 官方網站](https://www.python.org/downloads/) 安裝 Python 3.12。解壓縮後在含 README.md 的目錄開啟終端機。Windows 若使用 Python 啟動器，可將下列 python 換成 py -3.12。

```sh
python --version
python review.py
python compare.py
python -m unittest discover -s tests -v
python verify.py
```

| 指令或輸入 | 預期結果 | 實際紀錄 |
|---|---|---|
| review.py 讀取 [20 筆資料](data/observations.csv) | 12 個特徵，A=3 B=1 C=5 D=3，與 [預期表](data/expected.csv) 相符 | [主控台](results/run.txt)、[分類 CSV](results/classification.csv) |
| 公開字串 abc，程式內建 | SHA-256 為 32 bytes，標準 Base64 含補位共 44 字元 | [輸出末兩行](results/run.txt) |
| compare.py 逐筆移除再計算 | eligible=15 changed=6 unchanged=9 | [逐筆比較](results/sensitivity.txt) |
| unittest | 12 項測試通過，末行 OK，耗時會變 | [測試紀錄](results/tests.txt) |
| verify.py | 比對封裝檔案與重算輸出，末行 PASS | 程式會指出差異或缺檔 |

若需另存試算結果，可在根目錄執行以下指令。檔名若已存在，請改用新檔名。請勿覆寫基準紀錄。

```sh
python review.py --input data/observations.csv --out replay.csv
```

## 研究架構與分工

1. **人工檢閱**。實作者在 Windows 上操作 JADX 1.5.7、以 PowerShell 留存樣本指紋、檢視搜尋結果及程式上下文。專案保留 11 張裁切截圖和 9 則文字筆記。[樣本與紀錄規格](docs/method.md)
2. **證據分級**。將人工觀察編成 CSV，依來源與訊號組合重算。本專題自訂 A–D 四級，和原作者的特徵編號分開呈現。Python 只處理這份固定的人工觀察表，沒有掃描任意 APK 的功能。
3. **驗證與比較**。比對預期分類、測試輸入異常與反例、移除單一觀察。缺少啟動呼叫時，P1 與 P3 都改變，可見兩者並非獨立證據。
4. **AI 協助**。OpenAI ChatGPT（Codex）協助查閱文獻、設計分級、撰寫及執行 Python 程式與測試、整理報告、裁切證據及製作字幕展示。JADX 操作及觀察素材由實作者提供。研究對象、原論文、SDK 及第三方程式的權利屬各自作者。

## 研究限制與資料管理

由同一份觀察整理出的預期表可用於回歸測試，不能作為分類正確性的獨立真值。功能測試通過也不代表銀行端安全。樣本內程式混淆、反編譯錯誤與跨檔案操作都限制判讀。未觀察實際網路資料、帳號或簡訊。專案不含 APK、完整反編譯程式、私鑰、真實驗證碼或登入憑證。

- [原論文與主要文件](docs/method.md#references)
- [使用的分類規則](review.py) 與 [敏感度實驗](compare.py)
- [單元測試](tests/test_review.py) 與 [檔案完整性清單](SHA256SUMS)

## 影片段落

| 時間 | 內容 |
|---|---|
| 00:00–00:45 | 問題、名詞及樣本 |
| 00:45–02:00 | 反編譯證據、圖 9 與判準 |
| 02:00–03:45 | 人工輸入、實際程式輸出與測試 |
| 03:45–04:30 | 原文比較及限制 |
| 04:30–05:00 | 專題貢獻與結論 |
