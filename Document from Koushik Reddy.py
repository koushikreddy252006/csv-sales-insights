# ============================
# Task 5 : Data Analysis on CSV Files
# ============================

# Step 1: Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 2: Create a Sample CSV (dummy sales data)
data = {
    "Date": ["2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02", "2025-01-03", "2025-01-03"],
    "Product": ["Laptop", "Phone", "Laptop", "Tablet", "Phone", "Tablet"],
    "Region": ["North", "South", "East", "West", "North", "South"],
    "Sales": [1200, 800, 1500, 600, 900, 700]
}

df = pd.DataFrame(data)

# Save CSV
df.to_csv("sales.csv", index=False)
print("✅ sales.csv created!\n")
print(df)

# Step 3: Load the CSV file
df = pd.read_csv("sales.csv")
print("\n📂 Loaded Data:")
print(df.head())

# Step 4: Basic Insights
print("\nℹ️ Info:")
print(df.info())

print("\n📊 Summary Stats:")
print(df.describe())

# Step 5: Grouping & Aggregation
sales_by_product = df.groupby("Product")["Sales"].sum()
sales_by_region = df.groupby("Region")["Sales"].sum()
sales_by_date = df.groupby("Date")["Sales"].sum()

print("\n💻 Sales by Product:")
print(sales_by_product)

print("\n💻 Sales by Region:")
print(sales_by_region)

print("\n💻 Sales by Date:")
print(sales_by_date)

# Step 6: Visualization

# Sales by Product
sales_by_product.plot(kind="bar", title="Sales by Product", color="skyblue")
plt.ylabel("Total Sales")
plt.show()

# Sales by Region
sales_by_region.plot(kind="pie", autopct='%1.1f%%', title="Sales by Region")
plt.ylabel("")
plt.show()

# Sales Trend (Date-wise)
sales_by_date.plot(kind="line", marker='o', title="Sales Trend Over Time", color="green")
plt.ylabel("Total Sales")
plt.show()