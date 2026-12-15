from pyspark.sql import SparkSession, Row
from pyspark.sql.functions import col, trim, upper, when, concat_ws, lit
spark = SparkSession.builder \
    .appName("BankFlow_Transaction_Validation") \
    .master("local[*]") \
    .getOrCreate()
df = spark.read\
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("source_data/transactions/transactions.csv")
print("Original records:", df.count())

test1 = df.limit(1) \
    .withColumn("Transaction_ID", lit(999991)) \
    .withColumn("Transaction_Amount", lit(-500.0))

test2 = df.limit(1) \
    .withColumn("Transaction_ID", lit(999992)) \
    .withColumn("Transaction_Type", lit("Invalid")) \
    .withColumn("Transaction_Status", lit("Unknown"))

df = df.unionByName(test1).unionByName(test2)

print("Records after adding test data:", df.count())

df.filter(col("Transaction_ID").isin(999991, 999992)).show(truncate=False)

# Check negative transaction amounts

invalid_amount_records = df.filter(
    col("Transaction_Amount") < 0
)

print("Total Transaction Records:", df.count())

print("Invalid Transaction Amount Records:")
invalid_amount_records.show()

print(
    "Number of Invalid Amount Records:",
    invalid_amount_records.count()
)

# Check invalid transaction statuses

allowed_statuses = ["Success", "Failed", "Pending"]

invalid_status_records = df.filter(
    ~col("Transaction_Status").isin(allowed_statuses)
)

print("Invalid Transaction Status Records:")
invalid_status_records.show()

print(
    "Number of Invalid Transaction Status Records:",
    invalid_status_records.count()
)
# Check invalid transaction types

allowed_types = ["Credit","Debit"]

invalid_type_records = df.filter(
    ~col("Transaction_Type").isin(allowed_types)
)

print("Invalid Transaction Type Records:")
invalid_type_records.show()

print(
    "Number of Invalid Transaction Type Records:",
    invalid_type_records.count()
)
# Define allowed values
allowed_statuses = ["SUCCESS", "FAILED", "PENDING"]
allowed_types = ["CREDIT", "DEBIT"]

# Combine all validation rules
invalid_condition = (
    col("Transaction_Amount").isNull() |
    (col("Transaction_Amount") < 0) |
    col("Transaction_Status").isNull() |
    (~upper(trim(col("Transaction_Status"))).isin(allowed_statuses)) |
    col("Transaction_Type").isNull() |
    (~upper(trim(col("Transaction_Type"))).isin(allowed_types))
)

# Separate valid and rejected records
valid_records = df.filter(~invalid_condition)
rejected_records = df.filter(invalid_condition)

print("Total Transactions:", df.count())
print("Valid Transactions:", valid_records.count())
print("Rejected Transactions:", rejected_records.count())

# Save the results
valid_records.write.mode("overwrite").option("header", True) \
    .csv("output/transactions/valid")

rejected_records.write.mode("overwrite").option("header", True) \
    .csv("output/transactions/rejected")

print("Valid and rejected transaction files saved!")
# Generate rejection reasons

rejected_with_reason = df.withColumn(
    "Rejection_Reason",
    concat_ws(
        ",",
        when(col("Transaction_Amount").isNull(), lit("NULL_AMOUNT")),
        when(col("Transaction_Amount") < 0, lit("NEGATIVE_AMOUNT")),
        when(
            ~upper(trim(col("Transaction_Status"))).isin(allowed_statuses),
            lit("INVALID_STATUS")
        ),
        when(
            ~upper(trim(col("Transaction_Type"))).isin(allowed_types),
            lit("INVALID_TYPE")
        )
    )
).filter(col("Rejection_Reason") != "")

print("Rejected Records with Reasons:")
rejected_with_reason.show(20, truncate=False)

print("Total Rejected with Reasons:", rejected_with_reason.count())

total_count = df.count()
valid_count = valid_records.count()
rejected_count = rejected_records.count()

print("========== RECONCILIATION ==========")
print("Total Records:", total_count)
print("Valid Records:", valid_count)
print("Rejected Records:", rejected_count)

if total_count == valid_count + rejected_count:
    print("RECONCILIATION PASSED")
else:
    print("RECONCILIATION FAILED")
# Save rejection report

rejected_with_reason.write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/transactions/rejection_report")

print("Rejection report saved successfully!")