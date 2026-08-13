
# E-Commerce Customer 360: End-to-End Microsoft Fabric Project

## 📌 Project Overview
This project demonstrates an end-to-end data engineering and business intelligence solution built entirely on **Microsoft Fabric**. It extracts raw e-commerce data from Azure Data Lake Storage Gen2 (ADLS), processes it through a Medallion Architecture (Bronze, Silver, Gold), and serves it to a Power BI dashboard using a Direct Lake semantic model.

## 🏗️ Architecture & Data Flow
The project follows the standard **Medallion Architecture**:

1. **Source Data (ADLS Gen2):** Raw CSV files containing mock e-commerce data (`customers`, `orders`, `payments`, `support_tickets`, `web_activities`).
2. **Bronze Layer (Raw Data):** A Fabric Data Pipeline dynamically fetches metadata and copies all CSV files from ADLS to the Fabric Lakehouse as **Parquet** files.
3. **Silver Layer (Cleaned Data):** PySpark notebooks read the Parquet files, perform data cleaning (handling nulls, standardizing dates, removing duplicates, mapping data types), and write the results to **Delta Tables**.
4. **Gold Layer (Aggregated Data):** A PySpark notebook joins the cleaned Silver tables into a centralized `gold_customer360` Delta Table, creating a single source of truth for reporting.
5. **Serving Layer (Power BI):** A Direct Lake semantic model is built directly on top of the Gold Delta table to power an interactive Power BI dashboard without data duplication.

## 🛠️ Technology Stack
* **Data Integration:** Microsoft Fabric Data Pipelines (Get Metadata, ForEach, Copy Data)
* **Storage:** Azure Data Lake Storage Gen2 (ADLS), Fabric OneLake
* **Data Processing:** Apache Spark (PySpark), Delta Lake
* **Business Intelligence:** Power BI (Direct Lake Semantic Model, DAX)

## 🚀 Step-by-Step Implementation

### 1. Data Ingestion (Pipeline)
* Created an Azure Data Lake Storage Gen2 connection using Account Keys.
* Built a dynamic Fabric pipeline using a **Get Metadata** activity to read child items (file names) from the source directory.
* Passed the output to a **ForEach** loop (`@activity('Get Metadata1').output.childItems`) containing a **Copy Data** activity.
* Copied the CSV files and converted them to Parquet format in the Bronze folder of the Fabric Lakehouse.

### 2. Data Transformation (PySpark)
Developed a robust PySpark notebook to transform the raw Parquet files:
* **Customers:** Standardized emails to lowercase, capitalized names, formatted DOBs, and removed duplicates.
* **Orders:** Cast IDs to integers, handled multiple date formats (`yyyy/MM/dd`, `dd-MM-yyyy`), and standardized status strings.
* **Payments:** Cleaned payment methods (removed spaces), handled absolute values for amounts, and cleaned string "NULL" values.
* All cleaned dataframes were written as Delta Tables (`mode('overwrite')`) to the Silver layer.

### 3. Data Modeling & Reporting
* Renamed conflicting columns (e.g., `amount` to `order_amount` and `payment_amount`) to prevent ambiguous joins.
* Performed a series of `LEFT JOIN` operations using `customer_id` as the primary key to generate the `gold_customer360` table.
* Published a Power BI report analyzing:
  * Order Amount by Location
  * Order Amount by Gender & Payment Method
  * Ticket Count by Resolution Status
  * Order Trends by Date & Device Type

## 📈 Dashboard Preview
*(Add a screenshot of your Power BI dashboard here)*
