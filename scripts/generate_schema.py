
import json
from pathlib import Path
from openpyxl import load_workbook

project_path = Path(__file__).resolve().parent.parent

idc_file = project_path / "metadata" / "IDC.xlsx"
output_file = project_path / "metadata" / "schema.json"

# Read IDC Excel file
workbook = load_workbook(idc_file)
sheet = workbook.active

schema = []

# Read column definitions
for row in sheet.iter_rows(min_row=2, values_only=True):

    if not row[0]:
        continue

    field = {
        "column_name": row[0],
        "start_position": row[2],
        "length": row[4],
        "data_type": row[5]
    }

    schema.append(field)

# Generate JSON schema
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(schema, file, indent=4)

print("Schema JSON generated successfully!")
print("Total columns:", len(schema))
print("Output:", output_file)
