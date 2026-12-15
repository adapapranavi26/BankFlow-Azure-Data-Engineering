
import pyodbc
import random
from faker import Faker
from datetime import datetime, timezone

fake = Faker()

server = "bankflow-sql.database.windows.net"
database = "BankFlowDB"
username = "bankflowadmin"
password = "Pappu@2609"

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"UID={username};"
    f"PWD={password};"
    "Encrypt=yes;"
    "TrustServerCertificate=no;"
    "Connection Timeout=30;"
)

cities = ["Hyderabad", "Bengaluru", "Chennai",
          "Mumbai", "Pune", "Delhi", "Nellore"]

account_types = ["Savings", "Current", "Salary"]

conn = pyodbc.connect(connection_string)
cursor = conn.cursor()

customers = []

for i in range(1000):
    customers.append((
        200001 + i,
        fake.first_name(),
        fake.last_name(),
        random.choice(cities),
        random.choice(account_types),
        round(random.uniform(5000, 500000), 2),
        datetime.now(timezone.utc).replace(tzinfo=None)
    ))

cursor.executemany("""
    INSERT INTO Customers
    (Customer_ID, First_Name, Last_Name, City,
     Account_Type, Balance, Last_Modified_Date)
    VALUES (?, ?, ?, ?, ?, ?, ?)
""", customers)

conn.commit()

print("Successfully inserted", len(customers), "customers!")

cursor.close()
conn.close()
