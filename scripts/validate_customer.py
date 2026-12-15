
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim

# Create Spark session
spark = SparkSession.builder \
    .appName("BankFlow_Data_Quality") \
    .master("local[*]") \
    .getOrCreate()

# Read customer CSV
df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("source_data/customers/customers.csv")

# Mandatory fields
mandatory_fields = [
    "Customer_ID",
    "First_Name",
    "Last_Name",
    "Email"
]

# Identify missing or empty values
invalid_condition = None

for field in mandatory_fields:
    condition = col(field).isNull() | (trim(col(field)) == "")

    if invalid_condition is None:
        invalid_condition = condition
    else:
        invalid_condition = invalid_condition | condition

# Separate valid and rejected records
invalid_records = df.filter(invalid_condition)
valid_records = df.filter(~invalid_condition)

# Display results
print("Total Records:", df.count())
print("Valid Records:", valid_records.count())
print("Rejected Records:", invalid_records.count())


# Duplicate Customer_ID detection

duplicate_records = df.groupBy("Customer_ID") \
    .count() \
    .filter(col("count") > 1)

print("Duplicate Customer IDs:")
duplicate_records.show()

print("Number of duplicate IDs:", duplicate_records.count())

# Invalid Age detection

invalid_age_records = df.filter(
    (col("Age") < 18) | (col("Age") > 100)
)

print("Invalid Age Records:")
invalid_age_records.show()

print("Number of Invalid Age Records:", invalid_age_records.count())
# Invalid Email Detection

invalid_email_records = df.filter(
    ~col("Email").rlike(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
)

print("Invalid Email Records:")
invalid_email_records.show()

print("Number of Invalid Email Records:", invalid_email_records.count())