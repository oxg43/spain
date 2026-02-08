import csv

# Read the original CSV
input_file = 'segunda_division_b_group2_2020-2021.csv'
output_file = 'segunda_division_b_group2_2020-2021_CLEAN.csv'

print(f"Reading from: {input_file}")

with open(input_file, 'r', encoding='utf-8') as f_in:
    reader = csv.DictReader(f_in)
    fieldnames = reader.fieldnames
    
    rows = []
    for row in reader:
        rows.append(row)

print(f"Total rows read: {len(rows)}")

# Write clean version
print(f"Writing clean version to: {output_file}")

with open(output_file, 'w', newline='', encoding='utf-8') as f_out:
    writer = csv.DictWriter(f_out, fieldnames=fieldnames)
    writer.writeheader()
    
    for i, row in enumerate(rows, 1):
        writer.writerow(row)
        if i % 50 == 0:
            print(f"  Written {i} rows...")

print(f"\n✓ Successfully created clean CSV with {len(rows)} matches!")
print(f"  Output file: {output_file}")
