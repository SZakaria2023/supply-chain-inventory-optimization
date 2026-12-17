import os
import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")
sales_dir = os.path.join(data_dir, "monthly_sales")

os.makedirs(sales_dir, exist_ok=True)
random.seed(42)
np.random.seed(42)

# 1. Messy Dimensions (dimensions.xlsx)
products = [
    {"ProductID": "SKU-101", "ProductName": "  industrial sensor a1 ", "Category": "Electronics", "UnitCost": "$45.00", "UnitPrice": "$89.99", "ReorderPoint": 120},
    {"ProductID": "SKU-102", "ProductName": "HYDRAULIC PUMP X2", "Category": "Machinery", "UnitCost": "$210.50", "UnitPrice": "$399.00", "ReorderPoint": 40},
    {"ProductID": "SKU-103", "ProductName": "steel bearing pack ", "Category": "Hardware", "UnitCost": "$12.00", "UnitPrice": "$28.50", "ReorderPoint": 300},
    {"ProductID": "SKU-104", "ProductName": "Control Valve Pro", "Category": "Machinery", "UnitCost": "$85.00", "UnitPrice": "$165.00", "ReorderPoint": 75},
    {"ProductID": "SKU-105", "ProductName": "  thermal camera m4", "Category": "Electronics", "UnitCost": "$320.00", "UnitPrice": "$599.00", "ReorderPoint": 25},
    {"ProductID": "SKU-106", "ProductName": "Heavy Duty Conveyor Belt", "Category": "Hardware", "UnitCost": "$150.00", "UnitPrice": "$290.00", "ReorderPoint": 50},
    {"ProductID": "SKU-107", "ProductName": "pneumatic drill z9 ", "Category": "Tools", "UnitCost": "$95.00", "UnitPrice": "$185.00", "ReorderPoint": 60},
    {"ProductID": "SKU-108", "ProductName": "Safety Helmet V2", "Category": "Safety", "UnitCost": "$18.00", "UnitPrice": "$42.00", "ReorderPoint": 200},
]

suppliers = [
    {"SupplierID": "SUP-01", "SupplierName": "Apex Industrial Co.", "Country": "Germany", "LeadTimeDays": 12, "ContactEmail": "orders@apex-ind.example"},
    {"SupplierID": "SUP-02", "SupplierName": "GlobalMech Supplies", "Country": "China", "LeadTimeDays": 28, "ContactEmail": "sales@globalmech.example"},
    {"SupplierID": "SUP-03", "SupplierName": "Atlas Hardware Ltd", "Country": "Turkey", "LeadTimeDays": 15, "ContactEmail": "support@atlashw.example"},
    {"SupplierID": "SUP-04", "SupplierName": "EuroTech Components", "Country": "France", "LeadTimeDays": 9, "ContactEmail": "logistics@eurotech.example"},
]

warehouses = [
    {"WarehouseID": "WH-NORTH", "WarehouseName": "Algiers North Hub", "Region": "North", "MaxCapacity": 15000},
    {"WarehouseID": "WH-WEST", "WarehouseName": "Oran Port Depot", "Region": "West", "MaxCapacity": 12000},
    {"WarehouseID": "WH-EAST", "WarehouseName": "Constantine Logistics", "Region": "East", "MaxCapacity": 10000},
]

with pd.ExcelWriter(os.path.join(data_dir, "dimensions.xlsx"), engine="openpyxl") as writer:
    pd.DataFrame(products).to_excel(writer, sheet_name="Products_Raw", index=False, startrow=2)
    pd.DataFrame(suppliers).to_excel(writer, sheet_name="Suppliers", index=False)
    pd.DataFrame(warehouses).to_excel(writer, sheet_name="Warehouses", index=False)

# 2. 12 Monthly Sales CSVs (data/monthly_sales/sales_2025_XX.csv)
for month in range(1, 13):
    rows = []
    days_in_month = 28 if month == 2 else (30 if month in [4, 6, 9, 11] else 31)
    for _ in range(180):
        day = random.randint(1, days_in_month)
        date_str = f"2025-{month:02d}-{day:02d}"
        prod = random.choice(products)
        wh = random.choice(warehouses)
        qty = random.randint(1, 25)
        unit_price = float(prod["UnitPrice"].replace("$", ""))
        discount = random.choice([0, 0, 0, 0.05, 0.10])
        revenue = round(qty * unit_price * (1 - discount), 2)
        rows.append({
            "OrderID": f"ORD-{month:02d}-{random.randint(10000, 99999)}",
            "OrderDate": date_str,
            "ProductID": prod["ProductID"],
            "WarehouseID": wh["WarehouseID"],
            "UnitsSold": qty,
            "DiscountPct": discount,
            "Revenue": revenue
        })
    df_sales = pd.DataFrame(rows)
    df_sales.to_csv(os.path.join(sales_dir, f"sales_2025_{month:02d}.csv"), index=False)

# 3. Multi-Sheet Inventory Snapshot (data/inventory_master.xlsx)
with pd.ExcelWriter(os.path.join(data_dir, "inventory_master.xlsx"), engine="openpyxl") as writer:
    for wh in warehouses:
        inv_rows = []
        for prod in products:
            on_hand = random.randint(10, 450)
            damaged = random.choice([0, 0, 2, 5, None])
            inv_rows.append({
                "SnapshotDate": "2025-12-31",
                "ProductID": prod["ProductID"],
                "UnitsOnHand": on_hand,
                "DamagedUnits": damaged,
                "DailyHoldingCostPerUnit": round(random.uniform(0.05, 0.35), 2)
            })
        pd.DataFrame(inv_rows).to_excel(writer, sheet_name=wh["WarehouseID"], index=False)

# 4. Shipments & Supplier OTIF Log (data/shipments_log.csv)
shipment_rows = []
start_date = datetime(2025, 1, 1)
for i in range(400):
    sup = random.choice(suppliers)
    prod = random.choice(products)
    wh = random.choice(warehouses)
    order_dt = start_date + timedelta(days=random.randint(0, 350))
    expected_dt = order_dt + timedelta(days=sup["LeadTimeDays"])
    delay = random.choice([-2, -1, 0, 0, 0, 1, 3, 7, 12])
    actual_dt = expected_dt + timedelta(days=delay)
    ordered_qty = random.randint(50, 300)
    received_qty = ordered_qty if random.random() > 0.15 else int(ordered_qty * random.uniform(0.7, 0.95))
    
    shipment_rows.append({
        "ShipmentID": f"SHP-{1000+i}",
        "OrderDate": order_dt.strftime("%Y-%m-%d"),
        "ExpectedDeliveryDate": expected_dt.strftime("%Y-%m-%d"),
        "ActualDeliveryDate": actual_dt.strftime("%Y-%m-%d"),
        "SupplierID": sup["SupplierID"],
        "ProductID": prod["ProductID"],
        "WarehouseID": wh["WarehouseID"],
        "OrderedQty": ordered_qty,
        "ReceivedQty": received_qty
    })

pd.DataFrame(shipment_rows).to_csv(os.path.join(data_dir, "shipments_log.csv"), index=False)
print("Success! All files generated inside:", data_dir)
