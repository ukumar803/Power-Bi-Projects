# Inventory and Supply Chain Management Analysis – Power BI

## 📊 Project Overview

This project is an interactive **Power BI dashboard for Inventory and Supply Chain Management Analysis**.

The dashboard provides a consolidated view of inventory performance, warehouse utilization, transportation costs, sales trends, lead time, backorders, and inventory turnover to support data-driven supply chain decisions.

## 🎯 Business Objectives

- Monitor warehouse utilization and inventory levels
- Analyze transportation costs across regions and product categories
- Track units sold over time
- Analyze lead time by product category
- Monitor backorders by order status
- Compare inventory levels across regions and categories
- Measure inventory efficiency using Days Sales of Inventory and Inventory Turnover Ratio
- Enable interactive analysis using Region and Category filters

## 📌 Key KPIs

| KPI | Purpose |
|---|---|
| Warehouse Utilization | Measures inventory/capacity utilization |
| Days Sales of Inventory (DSI) | Estimates how many days inventory is held |
| Inventory Turnover Ratio | Measures how frequently inventory is sold/replaced |
| Average Lead Time | Measures the average supply-chain lead time |
| Transportation Cost | Tracks logistics expenses |
| Units Sold | Measures sales volume |
| Backorders | Identifies orders that are not fulfilled immediately |

## 📈 Dashboard Visuals

### 1. Warehouse Utilization
Gauge showing current warehouse utilization against a 75% target.

### 2. Transportation Cost by Region and Category
Compares transportation costs across North, South, East, and West regions and different product categories.

### 3. Units Sold by Year
Shows the trend in units sold from 2020 to 2024.

### 4. Average Lead Time by Category
Compares the average lead time across product categories.

### 5. Backorders by Order Status
Shows fulfilled, pending, and cancelled order counts.

### 6. Inventory Level by Category and Region
Compares inventory levels across product categories and regions.

### 7. Interactive Filters
Region and Category slicers allow users to dynamically analyze the dashboard.

## 🧮 Key DAX Measures

### Warehouse Utilization

```DAX
Warehouse Utilization =
DIVIDE(
    SUM(Inventory_SupplyChain_Dataset[Inventory Level]),
    SUM(Inventory_SupplyChain_Dataset[Warehouse Capacity])
)
```

### Days Sales of Inventory

```DAX
Days Sales of Inventory =
DIVIDE(
    SUM(Inventory_SupplyChain_Dataset[Inventory Level]),
    SUM(Inventory_SupplyChain_Dataset[Cost of Goods Sold])
) * 365
```

> Note: For production reporting, DSI should use inventory value and COGS measured on a consistent time basis. Validate the dataset definitions before using this KPI for business decisions.

### Inventory Turnover Ratio

```DAX
Inventory Turnover Ratio =
DIVIDE(
    SUM(Inventory_SupplyChain_Dataset[Cost of Goods Sold]),
    SUM(Inventory_SupplyChain_Dataset[Average Inventory])
)
```

### Average Lead Time

```DAX
Average Lead Time =
AVERAGE(Inventory_SupplyChain_Dataset[Lead Time])
```

## 🗂️ Dataset

The project uses an **Inventory & Supply Chain dataset** containing fields related to:

- Date
- Region
- Category
- Supplier
- Warehouse
- Warehouse Capacity
- Inventory Level
- Average Inventory
- Units Sold
- Cost of Goods Sold
- Transportation Cost
- Lead Time
- Order Status
- Order Accuracy
- Backorder

**Dataset size:** 1,200 records.

## 🛠️ Tools & Technologies

- Power BI Desktop
- DAX
- Power Query
- Data Modeling
- Data Visualization
- Supply Chain Analytics

## 🔍 Business Questions Answered

- Which region has the highest transportation cost?
- Which product category has the highest inventory?
- Which categories have longer lead times?
- How efficiently is inventory being turned over?
- How many days of inventory are being held?
- What is the distribution of backorders by order status?
- Is warehouse utilization below or above the target?
- How are units sold changing over time?
- Which region/category combinations have high inventory levels?

## 📷 Dashboard Preview

![Inventory and Supply Chain Management Analysis](dashboard.png)

> Add your dashboard screenshot to the repository as `dashboard.png`.

## 🚀 How to Use

1. Clone or download this repository.
2. Open the `.pbix` file using Power BI Desktop.
3. Review the data model and DAX measures.
4. Use the Region and Category slicers to filter the dashboard.
5. Interact with the visuals to analyze inventory and supply chain performance.

## 📁 Suggested Repository Structure

```text
Inventory-Supply-Chain-PowerBI/
│
├── README.md
├── Inventory_SupplyChain_Dashboard.pbix
├── Inventory_SupplyChain_Dataset.csv
├── dashboard.png
└── screenshots/
    └── dashboard.png
```

## 💡 Future Enhancements

- Supplier performance scorecard
- ABC inventory classification
- Stockout and excess inventory analysis
- Demand forecasting using Python
- Inventory aging analysis
- OTIF (On-Time In-Full) analysis
- Supplier and warehouse drill-through pages
- Automated Power BI Service refresh

## 👨‍💻 Skills Demonstrated

**Power BI | DAX | Power Query | Data Modeling | KPI Development | Supply Chain Analytics | Inventory Analytics | Data Visualization | Business Intelligence**

---

### ⭐ Project Objective

The objective of this project is to demonstrate how **Power BI can transform supply chain and inventory data into actionable business insights** for inventory planning, warehouse management, logistics, and operational performance.
