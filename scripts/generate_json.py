
import csv
import json
import random
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent

csv_file = project_path / "source_data" / "customers" / "customers.csv"

json_file = project_path / "source_data" / "customers" / "customer_preferences.json"

preferences = []

with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        customer = {
            "Customer_ID": row["Customer_ID"],
            "Communication_Preferences": {
                "Email_Alerts": random.choice([True, False]),
                "SMS_Alerts": random.choice([True, False]),
                "Preferred_Language": random.choice(
                    ["English", "Hindi", "Telugu"]
                )
            },
            "Notification_Settings": {
                "Transaction_Alerts": random.choice([True, False]),
                "Promotional_Offers": random.choice([True, False])
            }
        }

        preferences.append(customer)

with open(json_file, "w", encoding="utf-8") as file:
    json.dump(preferences, file, indent=4)

print("Customer preferences JSON generated successfully!")
print("Total records:", len(preferences))
