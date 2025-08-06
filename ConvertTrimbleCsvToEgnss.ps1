# 將Trimble輸出檔案轉換為國土測繪中心線上三維座標轉換網頁批次處理所需的程式。
# CWSun 20250804
# Usage:
# powershell -ExecutionPolicy Bypass -File convert_site_csv.ps1 input.csv

param (
    [string]$InputCsv = $(if ($args.Count -gt 0) { $args[0] } else { 
        Write-Host "請輸入CSV檔案路徑"
        exit 1
    })
)

# 自動組合輸出檔案名稱
$output = [System.IO.Path]::Combine(
    (Split-Path $InputCsv -Parent),
    ([System.IO.Path]::GetFileNameWithoutExtension($InputCsv) + "_converted" + [System.IO.Path]::GetExtension($InputCsv))
)

# 輸出帶#的標頭
"#SiteName,Format,Northing,Easting,Height" | Out-File -Encoding utf8 $output

# 處理每一行
Get-Content $InputCsv | ForEach-Object {
    $cols = $_ -split ","
    if ($cols.Count -lt 4) { return }
    $sitename, $northing, $easting, $height = $cols[0..3]

    if ($sitename -match "^\d{8}-C-(\d+)$") {
        $num = "{0:D3}" -f [int]$matches[1]
        $newname = "C$num"
        "$newname,NEh,$northing,$easting,$height" | Add-Content $output
    }
    elseif ($sitename -match "^\d{8}-B-([A-Z])-([0-9]+)$") {
        $eq = $matches[1]
        $num = "{0:D2}" -f [int]$matches[2]
        $newname = "B$eq$num"
        "$newname,NEh,$northing,$easting,$height" | Add-Content $output
    }
}

Write-Host "轉換完成，已輸出到 $output"
