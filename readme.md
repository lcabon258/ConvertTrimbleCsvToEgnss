# Convert Trimble CSV to eGNSS CSV
# 目的  
將 Trimble Access 輸出的測量紀錄 CSV 檔轉為 eGNSS 線上座標轉換支援的格式。
# 輸入輸出  
## 輸入  
為 Trimble Access 輸出的 CSV，使用 TWD97/TM2 座標，欄位如下：
`站名,緯度,經度,橢高`  
注意：記得扣儀器高！   
其中站名為下面的格式：
**控制點/檢核點**  
格式：`年月日-C-流水號`。  
例如：20250101-C-1。  
**基站**  
格式：`年月日-B-儀器碼-流水號`。  
例如：20250101-B-T-1。  
## 輸出  
符合 eGNSS 線上批次處理需要的檔案格式，欄位如下：  
`站名,格式,緯度,經度,橢高`
  
# 使用  
至 [三維座標轉換系統服務](https://egnss.nlsc.gov.tw/trans/threeD.aspx)網頁（需登入eGNSS帳號），點選「多點雲算」後，選擇所需的轉換基準與正確的中央基線。上傳本程式轉檔完成之表格即可。最後按下「匯出轉換結果」，並選擇合適格式即完成轉換。  
  
Author: [CWSun](https://github.com/lcabon258) Aug. 2025  