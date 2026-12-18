import pandas as pd
import matplotlib.pyplot as plt
# Load the retail sales dataset
file_path = "input/retail-sales-raw (1).csv"

df = pd.read_csv(file_path)

# Display dataset information
print("DATASET LOADED SUCCESSFULLY!")
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())


# DATA QUALITY CHECK

print("\n--- DATA QUALITY CHECK ---")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nReturned Transactions:")
print(df["returned"].value_counts())

print("\nInvalid Dates:")
print(pd.to_datetime(df["date"], errors="coerce").isna().sum())

print("\nDataset Information:")
print(df.info())


# INSPECT DATA QUALITY ISSUES

print("\n--- MISSING PRICE RECORDS ---")
print(df[df["unit_price"].isnull()])

print("\n--- INVALID DATE RECORDS ---")
invalid_dates = pd.to_datetime(df["date"], errors="coerce").isna()
print(df[invalid_dates])

print("\n--- DUPLICATE RECORDS ---")
print(df[df.duplicated(keep=False)].sort_values("order_id"))

print("\n--- CATEGORY VALUES ---")
print(df["category"].value_counts(dropna=False))


# STEP 16: DATA CLEANING

print("\n--- STARTING DATA CLEANING ---")

# Remove duplicate rows
df = df.drop_duplicates()

# Standardize category names
df["category"] = df["category"].str.strip().str.title()

# Convert date into proper date format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Remove rows with missing prices or invalid dates
df = df.dropna(subset=["unit_price", "date"])

# Save cleaned dataset
df.to_csv("output/cleaned_sales_data.csv", index=False)

print("\n--- CLEANING COMPLETED ---")

print("Cleaned Dataset Shape:", df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicate Rows:")
print(df.duplicated().sum())

print("\nCleaned Categories:")
print(df["category"].value_counts())

print("\nCleaned file saved successfully!")


# STEP 17: SALES AND PROFIT CALCULATION

print("\n--- SALES AND PROFIT ANALYSIS ---")

# Exclude returned transactions
sales_df = df[df["returned"] == 0].copy()

# Calculate sales and cost
sales_df["net_sales"] = (
    sales_df["quantity"] * sales_df["unit_price"]
)

sales_df["cost"] = (
    sales_df["quantity"] * sales_df["unit_cost"]
)

# Calculate gross profit
sales_df["gross_profit"] = (
    sales_df["net_sales"] - sales_df["cost"]
)

# Calculate gross margin
sales_df["gross_margin"] = (
    sales_df["gross_profit"] / sales_df["net_sales"] * 100
)

print("\nFirst 5 calculated records:")
print(sales_df.head())

print("\nTotal Net Sales:")
print(sales_df["net_sales"].sum())

print("\nTotal Cost:")
print(sales_df["cost"].sum())

print("\nTotal Gross Profit:")
print(sales_df["gross_profit"].sum())

print("\nOverall Gross Margin:")
print(
    sales_df["gross_profit"].sum()
    / sales_df["net_sales"].sum() * 100
)


# STEP 18: MONTHLY SALES ANALYSIS

sales_df["month"] = sales_df["date"].dt.to_period("M").astype(str)

monthly_analysis = sales_df.groupby("month").agg(
    net_sales=("net_sales", "sum"),
    gross_profit=("gross_profit", "sum"),
    total_cost=("cost", "sum")
).reset_index()

monthly_analysis["margin_pct"] = (
    monthly_analysis["gross_profit"]
    / monthly_analysis["net_sales"] * 100
)

print("\n--- MONTHLY SALES ANALYSIS ---")
print(monthly_analysis)

print("\nHighest Sales Month:")
print(monthly_analysis.loc[
    monthly_analysis["net_sales"].idxmax()
])

# Save monthly analysis
monthly_analysis.to_csv(
    "output/monthly_analysis.csv", index=False
)


# STEP 19: REGION-WISE ANALYSIS

region_analysis = sales_df.groupby("region").agg(
    net_sales=("net_sales", "sum"),
    gross_profit=("gross_profit", "sum"),
    total_cost=("cost", "sum"),
    total_quantity=("quantity", "sum")
).reset_index()

region_analysis["margin_pct"] = (
    region_analysis["gross_profit"]
    / region_analysis["net_sales"] * 100
)

print("\n--- REGION-WISE SALES ANALYSIS ---")
print(region_analysis)

print("\nHighest Sales Region:")
print(region_analysis.loc[
    region_analysis["net_sales"].idxmax()
])

# Save region report
region_analysis.to_csv(
    "output/region_analysis.csv", index=False
)

# STEP 19: REGION-WISE ANALYSIS

region_analysis = sales_df.groupby("region").agg(
    net_sales=("net_sales", "sum"),
    gross_profit=("gross_profit", "sum"),
    total_cost=("cost", "sum"),
    total_quantity=("quantity", "sum")
).reset_index()

region_analysis["margin_pct"] = (
    region_analysis["gross_profit"]
    / region_analysis["net_sales"] * 100
)

print("\n--- REGION-WISE SALES ANALYSIS ---")
print(region_analysis)

print("\nHighest Sales Region:")
print(region_analysis.loc[
    region_analysis["net_sales"].idxmax()
])

# Save region report
region_analysis.to_csv(
    "output/region_analysis.csv", index=False
)

# STEP 20: CATEGORY-WISE ANALYSIS

category_analysis = sales_df.groupby("category").agg(
    net_sales=("net_sales", "sum"),
    gross_profit=("gross_profit", "sum"),
    total_cost=("cost", "sum"),
    total_quantity=("quantity", "sum")
).reset_index()

category_analysis["margin_pct"] = (
    category_analysis["gross_profit"]
    / category_analysis["net_sales"] * 100
)

print("\n--- CATEGORY-WISE SALES ANALYSIS ---")
print(category_analysis)

print("\nHighest Sales Category:")
print(category_analysis.loc[
    category_analysis["net_sales"].idxmax()
])

category_analysis.to_csv(
    "output/category_analysis.csv", index=False
)

# STEP 22: MONTHLY SALES CHART

plt.figure(figsize=(10, 5))

plt.bar(
    monthly_analysis["month"],
    monthly_analysis["net_sales"]
)

plt.title("Monthly Net Sales")
plt.xlabel("Month")
plt.ylabel("Net Sales")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("output/monthly_sales_chart.png")

plt.show()

# STEP 24: CATEGORY-WISE SALES CHART

plt.figure(figsize=(8, 5))

plt.bar(
    category_analysis["category"],
    category_analysis["net_sales"]
)

plt.title("Category-wise Net Sales")
plt.xlabel("Category")
plt.ylabel("Net Sales")

plt.tight_layout()

import os

save_path = os.path.abspath("output/category_sales_chart.png")

plt.savefig(save_path, dpi=300, bbox_inches="tight")

print("Category chart saved at:", save_path)
print("File exists:", os.path.exists(save_path))

plt.show()

# STEP 25: GROSS PROFIT CHART

plt.figure(figsize=(8, 5))

plt.bar(
    category_analysis["category"],
    category_analysis["gross_profit"]
)

plt.title("Category-wise Gross Profit")
plt.xlabel("Category")
plt.ylabel("Gross Profit")

plt.tight_layout()

import os

save_path = os.path.abspath("output/category_profit_chart.png")

plt.savefig(save_path, dpi=300, bbox_inches="tight")

print("Profit chart saved at:", save_path)
print("File exists:", os.path.exists(save_path))

plt.show()

# STEP 27: EXPORT EXCEL REPORT

with pd.ExcelWriter("output/sales_analysis_report.xlsx") as writer:

    df.to_excel(
    writer, sheet_name="Cleaned Data", index=False
    )

    monthly_analysis.to_excel(
        writer, sheet_name="Monthly Analysis", index=False
    )

    region_analysis.to_excel(
        writer, sheet_name="Region Analysis", index=False
    )

    category_analysis.to_excel(
        writer, sheet_name="Category Analysis", index=False
    )

print("Excel report created successfully!")


# STEP 28: FILL SWYNEX ANALYSIS TEMPLATE

from openpyxl import load_workbook

# Prepare data
report_data = df.copy()

report_data["month"] = report_data["date"].dt.to_period("M").astype(str)

# Exclude returned transactions from sales and profit
report_data["net_sales"] = (
    report_data["quantity"] * report_data["unit_price"]
).where(report_data["returned"] == 0, 0)

report_data["gross_profit"] = (
    report_data["quantity"] *
    (report_data["unit_price"] - report_data["unit_cost"])
).where(report_data["returned"] == 0, 0)

# Group data
final_analysis = report_data.groupby(
    ["month", "region", "category"]
).agg(
    net_sales=("net_sales", "sum"),
    gross_profit=("gross_profit", "sum"),
    total_transactions=("order_id", "count"),
    returned_transactions=("returned", "sum")
).reset_index()

# Calculate percentages
final_analysis["margin_pct"] = (
    final_analysis["gross_profit"] /
    final_analysis["net_sales"].replace(0, float("nan")) * 100
).fillna(0)

final_analysis["return_rate"] = (
    final_analysis["returned_transactions"] /
    final_analysis["total_transactions"] * 100
)

# Open SWYNEX template copy
workbook = load_workbook("output/final_analysis_report.xlsx")
sheet = workbook.active

# Fill data from row 4
for row_number, row_data in enumerate(
    final_analysis.itertuples(index=False), start=4
):
    values = [
        row_data.month,
        row_data.region,
        row_data.category,
        row_data.net_sales,
        row_data.gross_profit,
        row_data.margin_pct,
        row_data.return_rate
    ]

    for column_number, value in enumerate(values, start=1):
        sheet.cell(row=row_number, column=column_number, value=value)

workbook.save("output/final_analysis_report.xlsx")

print("SWYNEX Analysis Template completed successfully!")
