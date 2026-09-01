import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine


# ============================================================
# 1. PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"
DATABASE_DIR = BASE_DIR / "database"

PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# 2. INPUT FILES
# ============================================================

SALES_FILE = RAW_DATA_DIR / "da_sales_transactions.csv"
CUSTOMER_FILE = RAW_DATA_DIR / "da_customer_data.csv"
PRODUCT_FILE = RAW_DATA_DIR / "da_product_catalogue.csv"


# ============================================================
# 3. LOAD DATA
# ============================================================

print("Loading datasets...")

sales = pd.read_csv(SALES_FILE)
customers = pd.read_csv(CUSTOMER_FILE)
products = pd.read_csv(PRODUCT_FILE)

print(f"Sales records: {len(sales)}")
print(f"Customer records: {len(customers)}")
print(f"Product records: {len(products)}")


# ============================================================
# 4. STANDARDIZE COLUMN NAMES
# ============================================================

sales.columns = sales.columns.str.strip()
customers.columns = customers.columns.str.strip()
products.columns = products.columns.str.strip()


# ============================================================
# 5. CONVERT DATE COLUMNS
# ============================================================

sales["Date"] = pd.to_datetime(
    sales["Date"],
    errors="coerce"
)

customers["First_Purchase_Date"] = pd.to_datetime(
    customers["First_Purchase_Date"],
    errors="coerce"
)

customers["Last_Purchase_Date"] = pd.to_datetime(
    customers["Last_Purchase_Date"],
    errors="coerce"
)


# ============================================================
# 6. REMOVE DUPLICATE ROWS
# ============================================================

sales = sales.drop_duplicates()
customers = customers.drop_duplicates()
products = products.drop_duplicates()


# ============================================================
# 7. VALIDATE CUSTOMER AND PRODUCT REFERENCES
# ============================================================

missing_customers = (
    set(sales["Customer_ID"])
    - set(customers["Customer_ID"])
)

missing_products = (
    set(sales["Product_ID"])
    - set(products["Product_ID"])
)

print(
    f"Sales with missing customer references: "
    f"{len(missing_customers)}"
)

print(
    f"Sales with missing product references: "
    f"{len(missing_products)}"
)


# ============================================================
# 8. MERGE SALES WITH CUSTOMER DATA
# ============================================================

sales_enriched = sales.merge(
    customers,
    on="Customer_ID",
    how="left",
    suffixes=("", "_Customer")
)


# ============================================================
# 9. MERGE WITH PRODUCT DATA
# ============================================================

sales_enriched = sales_enriched.merge(
    products,
    on="Product_ID",
    how="left",
    suffixes=("", "_Product")
)


# ============================================================
# 10. CALCULATE REVENUE
# ============================================================

sales_enriched["Gross_Revenue"] = (
    sales_enriched["Units"]
    * sales_enriched["Unit_Price"]
)

sales_enriched["Discount_Amount"] = (
    sales_enriched["Gross_Revenue"]
    * sales_enriched["Discount_Pct"]
    / 100
)

sales_enriched["Net_Revenue"] = (
    sales_enriched["Gross_Revenue"]
    - sales_enriched["Discount_Amount"]
)


# ============================================================
# 11. CALCULATE RETURNED UNITS
# ============================================================

sales_enriched["Returned_Units"] = sales_enriched["Units"].where(
    sales_enriched["Return_Flag"] == 1,
    0
)


# ============================================================
# 12. SAVE PROCESSED DATA
# ============================================================

processed_file = (
    PROCESSED_DATA_DIR / "sales_enriched.csv"
)

sales_enriched.to_csv(
    processed_file,
    index=False
)

print(
    f"Processed dataset saved to: "
    f"{processed_file}"
)


# ============================================================
# 13. CREATE SQLITE DATABASE
# ============================================================

database_file = DATABASE_DIR / "pharma.db"

engine = create_engine(
    f"sqlite:///{database_file}"
)


# ============================================================
# 14. SAVE TABLES TO SQLITE
# ============================================================

sales.to_sql(
    "sales",
    engine,
    if_exists="replace",
    index=False
)

customers.to_sql(
    "customers",
    engine,
    if_exists="replace",
    index=False
)

products.to_sql(
    "products",
    engine,
    if_exists="replace",
    index=False
)

sales_enriched.to_sql(
    "sales_enriched",
    engine,
    if_exists="replace",
    index=False
)


# ============================================================
# 15. COMPLETION MESSAGE
# ============================================================

print("SQLite database created successfully.")
print("Pipeline completed successfully.")