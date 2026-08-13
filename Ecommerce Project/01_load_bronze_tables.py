# 1. Read Raw Parquet Data from ADLS
customers_raw = spark.read.parquet('abfss://Ecommerce_Workspace@onelake.dfs.fabric.microsoft.com/Ecommerce_Lakehouse.Lakehouse/Files/Bronze/customers.parquet')
orders_raw = spark.read.parquet('abfss://Ecommerce_Workspace@onelake.dfs.fabric.microsoft.com/Ecommerce_Lakehouse.Lakehouse/Files/Bronze/orders.parquet')
payments_raw = spark.read.parquet('abfss://Ecommerce_Workspace@onelake.dfs.fabric.microsoft.com/Ecommerce_Lakehouse.Lakehouse/Files/Bronze/payments.parquet')
support_tickets_raw = spark.read.parquet('abfss://Ecommerce_Workspace@onelake.dfs.fabric.microsoft.com/Ecommerce_Lakehouse.Lakehouse/Files/Bronze/support_tickets.parquet')
web_activities_raw = spark.read.parquet('abfss://Ecommerce_Workspace@onelake.dfs.fabric.microsoft.com/Ecommerce_Lakehouse.Lakehouse/Files/Bronze/web_activities.parquet')

# 2. Write to Delta Bronze Tables
customers_raw.write.format('delta').mode('overwrite').saveAsTable('customers')
orders_raw.write.format('delta').mode('overwrite').saveAsTable('orders')
payments_raw.write.format('delta').mode('overwrite').saveAsTable('payments_raw')
support_tickets_raw.write.format('delta').mode('overwrite').saveAsTable('support_tickets')
web_activities_raw.write.format('delta').mode('overwrite').saveAsTable('web_activities_tickets')