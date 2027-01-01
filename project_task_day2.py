import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings('ignore')

# Load datasets
customers = pd.read_csv('customers.csv')
products = pd.read_csv('products.csv')
sales = pd.read_csv('sales.csv')

# INNER JOIN
inner_join = pd.merge(sales, customers, on='Customer_ID', how='inner')
print("INNER JOIN")
print(inner_join.head())

# LEFT JOIN
left_join = pd.merge(sales, customers, on='Customer_ID', how='left')
print("\nLEFT JOIN")
print(left_join.head())

# RIGHT JOIN
right_join = pd.merge(sales, customers, on='Customer_ID', how='right')
print("\nRIGHT JOIN")
print(right_join.head())

# FULL OUTER JOIN
full_join = pd.merge(sales, customers, on='Customer_ID', how='outer')
print("\nFULL OUTER JOIN")
print(full_join.head())