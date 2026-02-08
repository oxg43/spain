"""
Trim existing per-season CSVs to only user-requested columns and create a wrapped CSV.
Run: python trim_and_wrap_existing_csvs.py
"""
import csv
import glob
import os

INPUT_PATTERN = "segunda-division-b-group-2_*.csv"
TRIM_SUFFIX = "_trimmed.csv"
WRAPPED_OUTPUT = "segunda_division_b_group2_2008-2020_wrapped_trimmed.csv"

FIELDS = [
    'League','Season','URL','Home','Away','Date','Final_Result','HT_Result',
    '1X2_Close_1','1X2_Close_X','1X2_Close_2','1X2_Open_1','1X2_Open_X','1X2_Open_2'
]

files = sorted([f for f in glob.glob(INPUT_PATTERN) if not f.endswith(TRIM_SUFFIX)])
if not files:
    print("No per-season CSV files found to trim.")
    exit(0)

total_rows = 0
for f in files:
    out = f.replace('.csv', TRIM_SUFFIX)
    print(f"Trimming {f} -> {out}")
    with open(f, 'r', encoding='utf-8') as fin, open(out, 'w', newline='', encoding='utf-8') as fout:
        reader = csv.DictReader(fin)
        writer = csv.DictWriter(fout, fieldnames=FIELDS, extrasaction='ignore')
        writer.writeheader()
        for row in reader:
            # normalize missing fields
            out_row = {k: row.get(k, '') for k in FIELDS}
            writer.writerow(out_row)
            total_rows += 1

print(f"Trimmed {len(files)} files, total rows: {total_rows}")

# Wrap all trimmed files into single CSV
print(f"Creating wrapped file: {WRAPPED_OUTPUT}")
with open(WRAPPED_OUTPUT, 'w', newline='', encoding='utf-8') as fout:
    writer = csv.DictWriter(fout, fieldnames=FIELDS, extrasaction='ignore')
    writer.writeheader()
    wrapped_rows = 0
    for f in files:
        tfile = f.replace('.csv', TRIM_SUFFIX)
        if not os.path.exists(tfile):
            print(f"Warning: trimmed file {tfile} not found, skipping")
            continue
        with open(tfile, 'r', encoding='utf-8') as tin:
            reader = csv.DictReader(tin)
            for row in reader:
                writer.writerow({k: row.get(k, '') for k in FIELDS})
                wrapped_rows += 1

print(f"Wrapped {wrapped_rows} rows to {WRAPPED_OUTPUT}")