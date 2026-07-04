import sys
import pandas as pd

# Ensure standard output uses UTF-8 to correctly render the Rupee symbol (₹) on Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# ---------------------------------------
# Sales Data Analysis Project
# ---------------------------------------

# Load CSV file
df = pd.read_csv("sales_data.csv")

print("=" * 50)
print("SALES DATA ANALYSIS")
print("=" * 50)

# Display first five rows
print("\nFirst Five Rows")
print(df.head())

# Dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values if any
df = df.fillna(0)

# ------------------------
# Analysis
# ------------------------

total_revenue = df["Total_Sales"].sum()

average_sale = df["Total_Sales"].mean()

highest_sale = df["Total_Sales"].max()

lowest_sale = df["Total_Sales"].min()

best_product = df.groupby("Product")["Quantity"].sum().idxmax()

best_quantity = df.groupby("Product")["Quantity"].sum().max()

print("\n" + "=" * 50)
print("SALES REPORT")
print("=" * 50)

print(f"Total Revenue      : ₹{total_revenue:,.2f}")
print(f"Average Sale       : ₹{average_sale:,.2f}")
print(f"Highest Sale       : ₹{highest_sale:,.2f}")
print(f"Lowest Sale        : ₹{lowest_sale:,.2f}")

print(f"\nBest Selling Product : {best_product}")
print(f"Total Quantity Sold  : {best_quantity}")

print("\nRevenue by Product\n")

product_sales = df.groupby("Product")["Total_Sales"].sum()

print(product_sales)

print("\nAnalysis Completed Successfully.")