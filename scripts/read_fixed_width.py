
import json
import csv
from pathlib import Path

# Step 1: Define project paths
project_path = Path(__file__).resolve().parent.parent

schema_file = project_path / "metadata" / "schema.json"
config_file = project_path / "metadata" / "config.json"

source_file = (
    project_path / "source_data" / "fixed_width" / "customer_records.txt"
)

output_file = (
    project_path / "source_data" / "fixed_width" / "customers_parsed.csv"
)

# Step 2: Read schema.json
with open(schema_file, "r", encoding="utf-8") as file:
    schema = json.load(file)
print("SCHEMA CONTENTS:")

for column in schema:
    print(column)

# Step 3: Read config.json
with open(config_file, "r", encoding="utf-8") as file:
    config = json.load(file)

print("Schema loaded successfully!")
print("Config loaded successfully!")

# Step 4: Read fixed-width source file
with open(source_file, "r", encoding="utf-8") as file:
    records = file.readlines()

print("Total source records:", len(records))

# Step 5: Get column definitions
columns = schema

headers = [
    column["column_name"].strip()
    for column in columns
]

# Step 6: Extract all customer records
parsed_records = []

for record in records:

    row = []

    for column in columns:

        start = int(column["start_position"]) - 1
        length = int(column["length"])

        value = record[start:start + length].strip()

        row.append(value)

    parsed_records.append(row)

print("Total parsed records:", len(parsed_records))
print("First customer:", parsed_records[0])

# Step 7: Save extracted records as CSV
with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(headers)
    writer.writerows(parsed_records)

print("Fixed-width file processing completed!")
print("CSV output:", output_file)
