# End-to-End Supply Chain & Inventory Optimization Dashboard

![Executive Overview](images/01_Executive_Overview.png)

## 📌 Project Overview
This project is an end-to-end Business Intelligence and Data Analytics solution designed to monitor supply chain performance, evaluate vendor reliability, and optimize warehouse inventory. Built in **Power BI** on top of a custom **Python-generated** synthetic dataset, the dashboard enables stakeholders to track core KPIs, drill down into SKU-level performance, and simulate the operational impact of reducing supplier delivery delays.

---

## 🎯 Business Objectives
* **Executive Visibility:** Track overall revenue, order volume, and inventory health across regions and product categories.
* **Supplier Accountability:** Monitor On-Time In-Full (**OTIF %**) rates and actual vs. expected lead times to identify bottleneck vendors.
* **Inventory Optimization:** Consolidate multi-warehouse stock data to monitor holding costs, damaged units, and reorder points.
* **Predictive Simulation:** Model how percentage reductions in supplier delays affect average lead times using dynamic What-If parameters.

---

## 🛠️ Tech Stack & Architecture
* **Data Generation:** Python (`pandas`, `numpy`) for synthetic transactional logs and multi-sheet Excel workbooks.
* **ETL & Data Modeling:** Power Query (M) for multi-sheet ingestion, data cleaning, and building a Star Schema data model.
* **Visualization & Analytics:** Power BI Desktop & DAX (Time Intelligence, What-If Parameters, Dynamic Measures).

### Data Model (Star Schema)
The model follows best-practice star schema architecture with centralized `_Measures` tables:
* **Fact Tables:**
  * `Fact_Sales` – Historical customer order and revenue transactions.
  * `Fact_Shipments` – Inbound vendor shipment logs (`shipments_log.csv`) tracking promised vs. actual delivery dates.
  * `Fact_Inventory` – Consolidated stock snapshots appended from multi-sheet warehouse files (`WH-NORTH`, `WH-WEST`, `WH-EAST`).
* **Dimension Tables:**
  * `Dim_Product` – SKU attributes, unit costs, unit prices, and reorder points.
  * `Dim_Supplier` – Vendor profiles, locations, and SLA benchmarks.
  * `Dim_Warehouse` – Regional distribution center details.
  * `Dim_Date` – Custom calendar table supporting time-intelligence calculations.

---

## 📊 Dashboard Pages & Key Features

### 1. Executive Overview
* High-level KPI cards for **Total Revenue**, **Total Units Sold**, **OTIF %**, and **Total Inventory Value**.
* Dynamic trend analysis and regional performance breakdowns.

### 2. Supplier Performance & Lead-Time Simulation
* **Vendor Scorecard:** Evaluates suppliers by OTIF % and average delivery delay.
* **What-If Parameter (`Delay Reduction %`):** Interactive slider (`0%` to `30%` in `5%` increments) allowing users to compare **Avg Actual Lead Time** against **Simulated Avg Lead Time** in a clustered column chart.
* **Custom Report Page Tooltip (`Supplier_Tooltip`):** Hovering over any supplier reveals granular delivery metrics without cluttering the main canvas.

![Supplier Performance](images/02_Supplier_Performance.png)

### 3. Warehouse & Inventory Health
* Tracks **Units On Hand**, **Damaged Units**, and **Daily Holding Costs** across `WH-NORTH`, `WH-WEST`, and `WH-EAST`.
* Flags SKUs falling below their designated `ReorderPoint`.

![Inventory Health](images/03_Inventory_Health.png)

### 4. SKU Drill-Through Analysis (Hidden Page)
* Bound to `Dim_Product[ProductName]` so users can right-click any product across the report to inspect:
  * Summary cards for **Unit Cost**, **Unit Price**, **Reorder Point**, and **Total Units On Hand**.
  * Monthly **Total Units Sold** trend line.
  * Recent inbound shipment logs for that specific SKU.

![SKU Drill-Through](images/04_SKU_Drillthrough.png)

---

## 🧮 Highlighted DAX Measures

```dax
// Actual Average Lead Time (Days)
Avg Actual Lead Time = 
AVERAGE(Fact_Shipments[ActualLeadTimeDays])

// Simulated Lead Time based on What-If Parameter
Simulated Avg Lead Time = 
[Avg Actual Lead Time] * (1 - 'Delay Reduction %'[Delay Reduction % Value])

// Lead Time Saved (Days)
Lead Time Saved = 
[Avg Actual Lead Time] - [Simulated Avg Lead Time]
```

---

## 🚀 How to View & Use
1. **Quick Preview:** Browse the high-resolution dashboard screenshots in the `images/` folder above.
2. **Interactive Exploration:**
   * Download `Supply_Chain_Optimization.pbix` from this repository.
   * Open the file using **Microsoft Power BI Desktop** (free to download on Windows).
   * Test the `Delay Reduction %` slicer on the Supplier Performance page or right-click any product name to use the **SKU Drill-Through** feature.
3. **Reproduce the Dataset:** Run the Python script in the `scripts/` folder to regenerate the raw CSV and Excel source files.
