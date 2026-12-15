
import csv
import random
from pathlib import Path
from datetime import date
from faker import Faker

# Initialize Faker with Indian locale
fake = Faker("en_IN")
Faker.seed(42)
random.seed(42)

# Project folder path
project_path = Path(__file__).resolve().parent.parent

# CSV output location
output_file = (
    project_path / "source_data" / "customers" / "customers.csv"
)

# Indian city and state combinations
locations = [
    ("Hyderabad", "Telangana"),
    ("Chennai", "Tamil Nadu"),
    ("Bangalore", "Karnataka"),
    ("Mumbai", "Maharashtra"),
    ("Pune", "Maharashtra"),
    ("Delhi", "Delhi"),
    ("Kolkata", "West Bengal"),
    ("Vijayawada", "Andhra Pradesh"),
    ("Visakhapatnam", "Andhra Pradesh"),
    ("Kochi", "Kerala"),
    ("Jaipur", "Rajasthan"),
    ("Lucknow", "Uttar Pradesh"),
    ("Coimbatore", "Tamil Nadu"),
    ("Mysore", "Karnataka"),
    ("Nellore", "Andhra Pradesh")
]

# Create output folder if it doesn't exist
output_file.parent.mkdir(parents=True, exist_ok=True)

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Customer_ID",
        "First_Name",
        "Last_Name",
        "Date_of_Birth",
        "Age",
        "City",
        "State",
        "Email",
        "Phone_Number",
        "Customer_Since"
    ])

    for i in range(1, 1001):

        dob = fake.date_of_birth(
            minimum_age=18,
            maximum_age=70
        )

        today = date.today()
        age = today.year - dob.year - (
            (today.month, today.day) < (dob.month, dob.day)
        )

        city, state = random.choice(locations)

        first_name = fake.first_name()
        last_name = fake.last_name()

        writer.writerow([
            100000 + i,
            first_name,
            last_name,
            dob,
            age,
            city,
            state,
            f"customer{i}@example.com",
            f"{random.randint(6, 9)}{random.randint(100000000, 999999999)}",
            fake.date_between(start_date="-10y", end_date="today")
        ])

print("Customer dataset generated successfully!")
print("Total records: 1000")
print("Output:", output_file)
