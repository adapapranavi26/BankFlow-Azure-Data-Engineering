
import csv
import random
from pathlib import Path
from datetime import date, timedelta

random.seed(42)

# Project folder
project_path = Path(__file__).resolve().parent.parent

# Input accounts file
account_file = (
    project_path / "source_data" / "accounts" / "accounts.csv"
)

# Output transactions file
output_file = (
    project_path / "source_data" / "transactions" / "transactions.csv"
)

# Read account IDs
with open(account_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    account_ids = [row["Account_ID"] for row in reader]

transaction_types = ["Credit", "Debit"]
transaction_modes = ["UPI", "NEFT", "IMPS", "ATM", "Debit Card"]
transaction_statuses = ["Success", "Success", "Success", "Failed", "Pending"]

output_file.parent.mkdir(parents=True, exist_ok=True)

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Transaction_ID",
        "Account_ID",
        "Transaction_Type",
        "Transaction_Amount",
        "Transaction_Date",
        "Transaction_Mode",
        "Transaction_Status"
    ])

    for i in range(1, 20001):

        account_id = random.choice(account_ids)

        transaction_type = random.choice(transaction_types)

        amount = round(random.uniform(100, 100000), 2)

        transaction_date = (
            date.today() - timedelta(days=random.randint(0, 730))
        )

        writer.writerow([
            900000 + i,
            account_id,
            transaction_type,
            amount,
            transaction_date,
            random.choice(transaction_modes),
            random.choice(transaction_statuses)
        ])

print("Transaction dataset generated successfully!")
print("Total transactions: 20000")
print("Output:", output_file)
