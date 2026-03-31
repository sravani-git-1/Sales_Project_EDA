import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# Create output folder
os.makedirs("outputs", exist_ok=True)
sns.set(style="whitegrid")
df = pd.read_csv("C:\\Users\\Siva Reddy\\Downloads\\sales_project\\super_store_data.csv")
print("\n First 5 rows:")
print(df.head())

# -------------------------------
# STEP 2: DATA CLEANING
# -------------------------------
print("\n Missing values:")
print(df.isnull().sum())

df.dropna(inplace=True)

print("\n Duplicate rows:", df.duplicated().sum())
df.drop_duplicates(inplace=True)

# Convert date column properly
df['Order.Date'] = pd.to_datetime(df['Order.Date'], errors='coerce')

# Remove invalid dates if any
df = df.dropna(subset=['Order.Date'])

# Create Year-Month column (IMPORTANT FIX)
df['YearMonth'] = df['Order.Date'].dt.to_period('M')

# -------------------------------
# STEP 3: BASIC ANALYSIS
# -------------------------------
print("\n Dataset Summary:")
print(df.describe())

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()

print(f"\n Total Sales: {total_sales}")
print(f" Total Profit: {total_profit}")

# -------------------------------
# STEP 4: BUSINESS QUESTIONS
# -------------------------------

# Region Sales
region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)

# Category Profit
category_profit = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)

# Monthly Sales (FIXED)
monthly_sales = df.groupby('YearMonth')['Sales'].sum()

# -------------------------------
# STEP 5: VISUALIZATIONS
# -------------------------------

# 1. Sales by Region
plt.figure()
sns.barplot(x=region_sales.index, y=region_sales.values)
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("outputs/sales_by_region.png")
plt.close()

# 2. Profit by Category
plt.figure()
sns.barplot(x=category_profit.index, y=category_profit.values)
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("outputs/profit_by_category.png")
plt.close()

# 3. Monthly Sales Trend (FIXED)
plt.figure()
monthly_sales.plot(marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/monthly_sales.png")
plt.close()

# 4. Sales Distribution
plt.figure()
sns.histplot(df['Sales'], bins=30)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("outputs/sales_distribution.png")
plt.close()

# 5. Profit Distribution
plt.figure()
sns.histplot(df['Profit'], bins=30)
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.tight_layout()
plt.savefig("outputs/profit_distribution.png")
plt.close()

# 6. Sales vs Profit
plt.figure()
sns.scatterplot(x='Sales', y='Profit', data=df)
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("outputs/sales_vs_profit.png")
plt.close()

print("\n All graphs saved in 'outputs' folder!")

# -------------------------------
# STEP 6: INSIGHTS (VERY IMPORTANT)
# -------------------------------

print("\n KEY INSIGHTS:")

print(f"1. Highest sales region: {region_sales.idxmax()}")
print(f"2. Most profitable category: {category_profit.idxmax()}")
print(f"3. Best sales month: {monthly_sales.idxmax()}")

# Additional insights
if category_profit.min() < 0:
    print("4. Some categories are generating losses.")

if df['Profit'].min() < 0:
    print("5. There are transactions with negative profit (loss).")

print("\n Analysis Complete!")