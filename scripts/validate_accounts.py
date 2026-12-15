from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("BankFlow_Account_Validation") \
    .master("local[*]") \
    .getOrCreate()

df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("source_data/accounts/accounts.csv")

# Check negative account balances

invalid_balance_records = df.filter(
    col("Account_Balance") < 0
)

print("Total Account Records:", df.count())

print("Invalid Balance Records:")
invalid_balance_records.show()

print("Number of Invalid Balance Records:",
      invalid_balance_records.count())

# Check invalid account statuses

allowed_statuses = ["Active", "Inactive", "Closed"]

invalid_status_records = df.filter(
    ~col("Account_Status").isin(allowed_statuses)
)

print("Invalid Account Status Records:")
invalid_status_records.show()

print(
    "Number of Invalid Status Records:",
    invalid_status_records.count()
)
