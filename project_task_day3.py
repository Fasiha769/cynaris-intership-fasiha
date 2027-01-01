import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# Load sales dataset
sales = pd.read_csv('sales.csv')

# 1. Total orders
print("Total Orders:", sales['Order_ID'].count())

# 2. Total sales
print("Total Sales:", sales['Order_Value'].sum())

# 3. Average order value
print("Average Order Value:", sales['Order_Value'].mean())

# 4. Highest order value
print("Highest Order Value:", sales['Order_Value'].max())

# 5. Lowest order value
print("Lowest Order Value:", sales['Order_Value'].min())

# 6. Sales grouped by city
city_summary = sales.groupby('City').agg(
    total_orders=('Order_ID', 'count'),
    total_sales=('Order_Value', 'sum')
)
print("\nSales by City:")
print(city_summary)

# 7. Average sales by city
print("\nAverage Sales by City:")
print(sales.groupby('City')['Order_Value'].mean())

# 8. Total quantity by city
print("\nTotal Quantity by City:")
print(sales.groupby('City')['Quantity'].sum())