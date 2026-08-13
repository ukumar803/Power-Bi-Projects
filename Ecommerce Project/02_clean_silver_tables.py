from pyspark.sql.functions import col, trim, lower, upper, initcap, when, to_date, regexp_replace, coalesce, abs
from pyspark.sql.types import IntegerType, DoubleType

# ==========================================
# Clean Customers Table
# ==========================================
customers_clean = (
    customers_raw
    .withColumn('email', lower(trim(col('email'))))
    .withColumn('name', initcap(trim(col('name'))))
    .withColumn('gender', when(lower(col('gender')).isin('f','female'), 'Female')
                          .when(lower(col('gender')).isin('m', 'male'), 'Male')
                          .otherwise('other'))
    .withColumn('dob', to_date(regexp_replace(col('dob'),'/','-')))
    .withColumn('location', initcap(col('location')))
    .dropDuplicates(['customer_id'])
    .dropna(subset=['customer_id', 'email'])
)
customers_clean.write.format('delta').mode('overwrite').saveAsTable('silver_customers')

# ==========================================
# Clean Orders Table
# ==========================================
orders_clean = orders_raw.dropDuplicates(["order_id"])

orders_clean = (
    orders_clean
    .withColumn("order_id", col("order_id").cast(IntegerType()))
    .withColumn("customer_id", col("customer_id").cast(IntegerType()))
    .withColumn("order_date", coalesce(
        to_date(col("order_date"), "yyyy/MM/dd"),
        to_date(col("order_date"), "dd-MM-yyyy"),
        to_date(col("order_date"), "yyyy-MM-dd")
    ))
    .withColumn("amount", col("amount").cast(DoubleType()))
    .withColumn("amount", when(col("amount") < 0, None).otherwise(col("amount")))
    .withColumn("status", lower(trim(col("status"))))
    .withColumn("status", when(col("status").isNull() | (col("status") == ""), "unknown").otherwise(col("status")))
)
orders_clean.write.format('delta').mode('overwrite').saveAsTable('silver_orders')

# ==========================================
# Clean Payments Table
# ==========================================
payments_clean = (
    payments_raw
    .withColumn("payment_status", when(upper(trim(col("payment_status"))) == "NULL", None).otherwise(upper(trim(col("payment_status")))))
    .withColumn("payment_method", lower(regexp_replace(col("payment_method"), " ", "")))
    .withColumn("amount", when(col("amount") == "NULL", None).otherwise(col("amount")).cast("double"))
    .withColumn("amount", abs(col("amount")))
    .withColumn("payment_date", when(col("payment_date") == "n/a", None).otherwise(col("payment_date")))
    .withColumn("payment_date", coalesce(
        to_date(col("payment_date"), "yyyy-MM-dd"),
        to_date(col("payment_date"), "yyyy/MM/dd"),
        to_date(col("payment_date"), "dd-MM-yyyy"),
        to_date(col("payment_date"), "yyyyMMdd")
    ))
)
payments_clean.write.format('delta').mode('overwrite').saveAsTable('silver_payments')

# ==========================================
# Clean Support Tickets Table
# ==========================================
support_tickets_clean = (
    support_tickets_raw
    .withColumn("issue_type", when(upper(trim(col("issue_type"))) == "NA", None).otherwise(lower(trim(col("issue_type")))))
    .withColumn("resolution_status", when(upper(trim(col("resolution_status"))) == "NULL", None).otherwise(lower(trim(col("resolution_status")))))
    .withColumn("ticket_date", when(lower(trim(col("ticket_date"))) == "n/a", None).otherwise(trim(col("ticket_date"))))
    .withColumn("ticket_date", coalesce(
        to_date(col("ticket_date"), "yyyy-MM-dd"),
        to_date(col("ticket_date"), "dd-MM-yyyy"),
        to_date(col("ticket_date"), "yyyyMMdd"),
        to_date(col("ticket_date"), "yyyy/MM/dd")
    ))
)
support_tickets_clean.write.format('delta').mode('overwrite').saveAsTable('silver_support_tickets')

# ==========================================
# Clean Web Activities Table
# ==========================================
web_activities_clean = (
    web_activities_raw
    .withColumn("page_viewed", lower(trim(col("page_viewed"))))
    .withColumn("device_type", lower(trim(col("device_type"))))
    .withColumn("session_time", coalesce(
        to_date(col("session_time"), "yyyy-MM-dd"),
        to_date(col("session_time"), "dd-MM-yyyy"),
        to_date(col("session_time"), "yyyyMMdd"),
        to_date(col("session_time"), "yyyy/MM/dd")
    ))
)
web_activities_clean.write.format('delta').mode('overwrite').saveAsTable('silver_web_activities')