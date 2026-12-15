
import json
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

source_file = (
    project_path / "source_data" / "fixed_width" / "customer_records.txt"
)

output_file = project_path / "metadata" / "config.json"

# File-level configuration
config = {
    "file_name_pattern": "customer_records*.txt",
    "file_format": "fixed_width",
    "record_length": 65,
    "record_count_method": "line_count",
    "date_extraction_method": "not_applicable"
}

# Generate config.json
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(config, file, indent=4)

print("Config JSON generated successfully!")
print("Output:", output_file)
