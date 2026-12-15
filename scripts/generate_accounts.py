
import csv
import random
from pathlib import Path
from datetime import date, timedelta

random.seed(42)

# Find project folder
project_path = Path(__file__).resolve().parent.parent

# Input customer file
customer_file = (
    project_path / "source_data" / "customers" / "customers.csv"
)

# Output account file
output_file = (
    project_path / "source_data" / "accounts" / "accounts.csv"
)

# Read existing customer IDs
with open(customer_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    customer_ids = [row["Customer_ID"] for row in reader]

account_types = ["Savings", "Current", "Salary", "Fixed Deposit"]
statuses = ["Active", "Active", "Active", "Inactive"]

output_file.parent.mkdir(parents=True, exist_ok=True)

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Account_ID",
        "Customer_ID",
        "Account_Type",
        "Account_Balance",
        "Account_Status",
        "Opening_Date"
    ])

    for i in range(1, 2001):

        customer_id = random.choice(customer_ids)

        account_type = random.choice(account_types)

        balance = round(random.uniform(1000, 500000), 2)

        opening_date = (
            date.today() - timedelta(days=random.randint(30, 3000))
        )

        writer.writerow([
            500000 + i,
            customer_id,
            account_type,
            balance,
            random.choice(statuses),
            opening_date
        ])

print("Accounts dataset generated successfully!")
print("Total accounts: 2000")
print("Output:", output_file)
