import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# Load sales dataset
sales = pd.read_csv('sales.csv')

# 1. Find above-average sales
average_sales = sales['Order_Value'].mean()

above_average = sales[
    sales['Order_Value'] > average_sales
]

print("Above Average Sales:")
print(above_average)

# 2. Find highest sale in each city
city_top_sales = sales.loc[
    sales.groupby('City')['Order_Value'].idxmax()
]

print("\nHighest Sale in Each City:")
print(city_top_sales[['City', 'Order_ID', 'Order_Value']])

# 3. Create city sales summary
city_sales = sales.groupby('City').agg(
    total_sales=('Order_Value', 'sum')
).reset_index()

print("\nCity Sales Summary:")
print(city_sales)

# 4. Find cities above average total sales
average_city_sales = city_sales['total_sales'].mean()

result = city_sales[
    city_sales['total_sales'] > average_city_sales
]

print("\nCities Above Average Sales:")
print(result)