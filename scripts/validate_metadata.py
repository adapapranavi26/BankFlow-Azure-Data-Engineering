
import json
from pathlib import Path

# 1. Load metadata files
BASE_DIR = Path(__file__).resolve().parents[1]

SCHEMA_PATH = BASE_DIR / "metadata" / "schema.json"
CONFIG_PATH = BASE_DIR / "metadata" / "config.json"

with open(SCHEMA_PATH, "r") as file:
    schema = json.load(file)

with open(CONFIG_PATH, "r") as file:
    config = json.load(file)

print("Metadata files loaded successfully!")

errors = []

# 2. Check required fields
required_fields = [
    "column_name",
    "start_position",
    "length",
    "data_type"
]

for index, column in enumerate(schema):
    for field in required_fields:
        if field not in column:
            errors.append(
                f"Missing {field} in metadata column {index + 1}"
            )

# 3. Validate column names
column_names = []

for column in schema:
    name = column.get("column_name")

    if not isinstance(name, str) or not name.strip():
        errors.append("Column name cannot be empty")
        continue

    name = name.strip()

    if name.lower() in column_names:
        errors.append(f"Duplicate column name: {name}")
    else:
        column_names.append(name.lower())

# 4. Validate start positions and lengths
for column in schema:
    start = column.get("start_position")
    length = column.get("length")

    if type(start) is not int or start <= 0:
        errors.append(
            f"Invalid start position: {column.get('column_name')}"
        )

    if type(length) is not int or length <= 0:
        errors.append(
            f"Invalid length: {column.get('column_name')}"
        )

# 5. Validate data types
allowed_types = ["STRING", "INTEGER", "DECIMAL", "DATE"]

for column in schema:
    data_type = column.get("data_type")

    if not isinstance(data_type, str) or data_type.strip().upper() not in allowed_types:
        errors.append(
            f"Unsupported data type in {column.get('column_name')}: {data_type}"
        )

# 6. Check overlapping positions
valid_columns = [
    column for column in schema
    if type(column.get("start_position")) is int
    and column["start_position"] > 0
    and type(column.get("length")) is int
    and column["length"] > 0
]

for i in range(len(valid_columns)):
    for j in range(i + 1, len(valid_columns)):

        start1 = valid_columns[i]["start_position"]
        end1 = start1 + valid_columns[i]["length"] - 1

        start2 = valid_columns[j]["start_position"]
        end2 = start2 + valid_columns[j]["length"] - 1

        if start1 <= end2 and start2 <= end1:
            errors.append(
                f"{valid_columns[i]['column_name']} overlaps with "
                f"{valid_columns[j]['column_name']}"
            )

# 7. Display validation result
if errors:
    print("\nMetadata validation FAILED!")

    for error in errors:
        print("ERROR:", error)

else:
    print("\nMetadata validation PASSED!")
    print("All metadata rules are valid.")
# 8. Load fixed-width source file
SOURCE_FILE = BASE_DIR / "source_data" / "fixed_width" / "customer_records.txt"

expected_length = config["record_length"]

with open(SOURCE_FILE, "r") as file:
    records = file.readlines()

print("Total records:", len(records))
print("Expected record length:", expected_length)
# 9. Detect schema drift
invalid_records = []

for line_number, record in enumerate(records, start=1):

    actual_length = len(record.rstrip("\r\n"))

    if actual_length != expected_length:
        invalid_records.append({
            "line_number": line_number,
            "expected_length": expected_length,
            "actual_length": actual_length
        })

# Display results
if invalid_records:
    print("\nSCHEMA DRIFT DETECTED!")

    for record in invalid_records:
        print(record)

else:
    print("\nNo schema drift detected!")
    print("All records have the expected length.")
# 10. Separate valid and invalid records

valid_records = []
invalid_lines = set(
    item["line_number"] for item in invalid_records
)

for line_number, record in enumerate(records, start=1):

    if line_number in invalid_lines:
        continue

    valid_records.append(record)

# Save invalid records
QUARANTINE_FILE = BASE_DIR / "source_data" / "fixed_width" / "quarantine.txt"

with open(QUARANTINE_FILE, "w") as file:
    for line_number in sorted(invalid_lines):
        file.write(records[line_number - 1])

print("Valid records:", len(valid_records))
print("Quarantined records:", len(invalid_lines))
print("Quarantine file created:", QUARANTINE_FILE)
# 11. Create quarantine error log

ERROR_LOG = BASE_DIR / "source_data" / "fixed_width" / "quarantine_errors.csv"

with open(ERROR_LOG, "w", newline="") as file:
    import csv

    writer = csv.writer(file)

    writer.writerow([
        "Line_Number",
        "Expected_Length",
        "Actual_Length",
        "Error_Reason"
    ])

    for item in invalid_records:
        writer.writerow([
            item["line_number"],
            item["expected_length"],
            item["actual_length"],
            "INVALID_RECORD_LENGTH"
        ])

print("Quarantine error log created!")
# 12. Final validation summary

print("\n========== FINAL SUMMARY ==========")
print("Total incoming records:", len(records))
print("Valid records:", len(valid_records))
print("Rejected records:", len(invalid_records))

if len(records) == len(valid_records) + len(invalid_records):
    print("Record count reconciliation PASSED!")
else:
    print("Record count reconciliation FAILED!")
print(repr(records[404]))
print("Length:", len(records[404].rstrip("\r\n")))