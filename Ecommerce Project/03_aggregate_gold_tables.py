# 1. Load tables, fix aliases, and rename duplicate columns
cust = spark.table('silver_customers').alias('c')

# Rename 'amount' to 'order_amount' to prevent collision
orders = spark.table('silver_orders').withColumnRenamed('amount', 'order_amount').alias('o')

# Rename 'amount' to 'payment_amount' to prevent collision
payments = spark.table('silver_payments').withColumnRenamed('amount', 'payment_amount').alias('p')

support_tickets = spark.table('silver_support_tickets').alias('st') 
web_activities = spark.table('silver_web_activities').alias('wa')

# 2. Perform the joins
customer_360 = (
    cust
    .join(orders, "customer_id", "left")
    .join(payments, "customer_id", "left")
    .join(support_tickets, "customer_id", "left")
    .join(web_activities, "customer_id", "left")
)

# 3. View and save the joined dataframe
# display(customer_360)
customer_360.write.format('delta').mode('overwrite').saveAsTable('gold_customer360')