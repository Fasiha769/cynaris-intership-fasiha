import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings('ignore')

# 1. Load datasets
customers = pd.read_csv('customers.csv')
products = pd.read_csv('products.csv')
sales = pd.read_csv('sales.csv')

# 2. Inspect sales dataset
print("First 5 Rows:")
print(sales.head())

print("\nDataset Information:")
sales.info()

print("\nStatistical Summary:")
print(sales.describe())

# 3. Check order counts
print("\nOrder Counts:")
print(sales['City'].value_counts())

# 4. Select columns
print("\nSelected Columns:")
print(sales[['Order_ID', 'City', 'Quantity', 'Unit_Price']].head())

# 5. Filter rows
print("\nSales Above 1000:")
print(sales[sales['Order_Value'] > 1000].head())

# 6. Check missing values
print("\nMissing Values:")
print(sales.isnull().sum())

# 7. Group and aggregate
print("\nTotal Sales by City:")
print(sales.groupby('City')['Order_Value'].sum())

# 8. Export cleaned data
cleaned_sales = sales.dropna()
cleaned_sales.to_csv('cleaned_sales_day5.csv', index=False)

print("\nCleaned sales data exported successfully.")