# W1D1 - Indian E-Commerce Sales Analytics
# Data Analyst Intern - Cynaris Solutions

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings('ignore')

# Load datasets
customers = pd.read_csv('customers.csv')
products = pd.read_csv('products.csv')
sales = pd.read_csv('sales.csv')

# Display first 5 rows
print("CUSTOMERS DATA")
print(customers.head())

print("\nPRODUCTS DATA")
print(products.head())

print("\nSALES DATA")
print(sales.head())
# Check dataset size
print("\nSALES DATASET SHAPE")
print(sales.shape)

# Display all column names
print("\nSALES DATASET COLUMNS")
print(sales.columns.tolist())
selected_data = sales[
    ['Order_ID', 'City', 'Quantity', 'Order_Value']
]

print("\nSELECTED SALES DATA")
print(selected_data.head(10))
# SQL CONCEPT: WHERE

filtered_sales = sales[sales['Order_Value'] > 5000]

print("\nSALES ABOVE 5000")
print(filtered_sales.head(10))

print("\nNumber of filtered records:")
print(len(filtered_sales))
# SQL CONCEPT: WHERE with AND

and_filtered = sales[
    (sales['Order_Value'] > 5000) &
    (sales['Quantity'] > 2)
]

print("\nSALES USING AND CONDITION")
print(and_filtered.head(10))
print("Total records:", len(and_filtered))
# SQL CONCEPT: WHERE with OR

or_filtered = sales[
    (sales['Order_Value'] > 10000) |
    (sales['Quantity'] > 5)
]

print("\nSALES USING OR CONDITION")
print(or_filtered.head(10))
print("Total records:", len(or_filtered))
# SQL CONCEPT: WHERE with NOT

not_filtered = sales[
    sales['Order_Status'] != 'Cancelled'
]

print("\nSALES EXCLUDING CANCELLED ORDERS")
print(not_filtered.head(10))
print("Total records:", len(not_filtered))
git status