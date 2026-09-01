import pandas as pd
from pathlib import Path


# ============================================================
# 1. PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "processed" / "sales_enriched.csv"
PRODUCT_FILE = BASE_DIR / "data" / "raw" / "da_product_catalogue.csv"

OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# 2. LOAD DATA
# ============================================================

print("Loading processed data...")

sales = pd.read_csv(DATA_FILE)
products = pd.read_csv(PRODUCT_FILE)

sales["Date"] = pd.to_datetime(sales["Date"])

print(f"Sales records loaded: {len(sales)}")


# ============================================================
# 3. OVERALL BASELINE METRICS
# ============================================================

total_transactions = len(sales)

total_units = sales["Units"].sum()

total_revenue = sales["Net_Revenue"].sum()

unique_products = sales["Product_ID"].nunique()

unique_cities = sales["City"].nunique()

return_rate = (
    sales["Return_Flag"].sum()
    / total_transactions
    * 100
)


print("\n==============================")
print("OVERALL BASELINE METRICS")
print("==============================")

print(f"Total transactions : {total_transactions}")
print(f"Total units sold   : {total_units}")
print(f"Total net revenue  : {total_revenue:.2f}")
print(f"Unique products    : {unique_products}")
print(f"Unique cities      : {unique_cities}")
print(f"Return rate        : {return_rate:.2f}%")


# ============================================================
# 4. PRODUCT-LEVEL METRICS
# ============================================================

product_metrics = (
    sales.groupby("Product_ID")
    .agg(
        Total_Units_Sold=("Units", "sum"),
        Total_Revenue=("Net_Revenue", "sum"),
        Transaction_Count=("Transaction_ID", "count")
    )
    .reset_index()
)


# Add product catalogue information

product_metrics = product_metrics.merge(
    products[
        [
            "Product_ID",
            "Name",
            "Category",
            "Stock_Units",
            "Avg_Monthly_Sales"
        ]
    ],
    on="Product_ID",
    how="left"
)


# Calculate stock coverage

product_metrics["Stock_Months"] = (
    product_metrics["Stock_Units"]
    / product_metrics["Avg_Monthly_Sales"]
)


# Sort by demand

product_metrics = product_metrics.sort_values(
    "Total_Units_Sold",
    ascending=False
)


# Save product metrics

product_output = OUTPUT_DIR / "product_baseline_metrics.csv"

product_metrics.to_csv(
    product_output,
    index=False
)


print("\nProduct metrics saved to:")
print(product_output)


# ============================================================
# 5. REGIONAL METRICS
# ============================================================

regional_metrics = (
    sales.groupby("City")
    .agg(
        Total_Units_Sold=("Units", "sum"),
        Total_Revenue=("Net_Revenue", "sum"),
        Transaction_Count=("Transaction_ID", "count"),
        Returned_Units=("Returned_Units", "sum")
    )
    .reset_index()
)


regional_metrics["Return_Rate"] = (
    regional_metrics["Returned_Units"]
    / regional_metrics["Total_Units_Sold"]
    * 100
)


regional_metrics = regional_metrics.sort_values(
    "Total_Units_Sold",
    ascending=False
)


# Save regional metrics

regional_output = OUTPUT_DIR / "regional_baseline_metrics.csv"

regional_metrics.to_csv(
    regional_output,
    index=False
)


print("\nRegional metrics saved to:")
print(regional_output)


# ============================================================
# 6. MONTHLY DEMAND
# ============================================================

monthly_demand = (
    sales
    .set_index("Date")
    .resample("MS")["Units"]
    .sum()
    .reset_index()
)


monthly_demand.rename(
    columns={
        "Date": "Month",
        "Units": "Total_Units_Sold"
    },
    inplace=True
)


# Save monthly demand

monthly_output = OUTPUT_DIR / "monthly_demand.csv"

monthly_demand.to_csv(
    monthly_output,
    index=False
)


print("\nMonthly demand saved to:")
print(monthly_output)


# ============================================================
# 7. TOP AND BOTTOM PRODUCTS
# ============================================================

print("\n==============================")
print("TOP 10 PRODUCTS BY DEMAND")
print("==============================")

print(
    product_metrics[
        [
            "Product_ID",
            "Name",
            "Total_Units_Sold"
        ]
    ].head(10).to_string(index=False)
)


print("\n==============================")
print("BOTTOM 10 PRODUCTS BY DEMAND")
print("==============================")

print(
    product_metrics[
        [
            "Product_ID",
            "Name",
            "Total_Units_Sold"
        ]
    ].tail(10).to_string(index=False)
)


# ============================================================
# 8. TOP REGIONS
# ============================================================

print("\n==============================")
print("REGIONAL DEMAND")
print("==============================")

print(
    regional_metrics.to_string(index=False)
)


# ============================================================
# 9. COMPLETION MESSAGE
# ============================================================

print("\nBaseline metrics calculation completed successfully.")