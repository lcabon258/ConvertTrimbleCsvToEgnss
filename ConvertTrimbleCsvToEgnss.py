# !/usr/bin/env python3
# -*- coding: utf-8 -*-
# 將Trimble輸出檔案轉換為國土測繪中心線上三維座標轉換網頁批次處理所需的程式。
# CWSun 20250804
# Usage: python ConvertTrimbleCsvToEgnss.py input.csv
# Dependencies: pandas

import argparse
from pathlib import Path
import pandas as pd
import re

def convert_sitename(original):
    parts = str(original).split('-')
    if len(parts) < 3:
        raise ValueError(f"Invalid SiteName format: {original}")
    type_part = parts[1]
    if type_part == 'C':  # Control point
        num = int(parts[2])
        return f"C{num:03d}"
    elif type_part == 'B':  # Base station
        eq_code = parts[2]
        num = int(parts[3])
        return f"B{eq_code}{num:02d}"
    else:
        raise ValueError(f"Unknown type in SiteName: {original}")

def is_valid_sitename(s):
    return bool(re.match(r'^\d{8}-[CB]-', str(s)))

def process_row(row):
    new_name = convert_sitename(row['SiteName'])
    return {
        'SiteName': new_name,
        'Format': 'NEh',
        'Northing': row['Northing'],
        'Easting': row['Easting'],
        'Height': row['Height']
    }

def main():
    parser = argparse.ArgumentParser(description="Convert site CSV with special format.")
    parser.add_argument('input_csv', type=str, help='Path to input CSV file')
    args = parser.parse_args()

    input_path = Path(args.input_csv)
    output_path = input_path.with_name(f"{input_path.stem}_converted{input_path.suffix}")

    # Read the input CSV without headers
    df = pd.read_csv(input_path, header=None)
    df = df.iloc[:, :4]
    df.columns = ['SiteName', 'Northing', 'Easting', 'Height']

    # Filter valid rows
    valid_df = df[df['SiteName'].apply(is_valid_sitename)]
    output_rows = [process_row(row) for idx, row in valid_df.iterrows()]
    output_df = pd.DataFrame(output_rows, columns=['SiteName', 'Format', 'Northing', 'Easting', 'Height'])

    # Write output with commented header
    with open(output_path, 'w', encoding='utf-8', newline='') as f:
        f.write('#SiteName,Format,Northing,Easting,Height\n')
        output_df.to_csv(f, index=False, header=False)

    print(f"Converted file saved as: {output_path}")

if __name__ == "__main__":
    main()
