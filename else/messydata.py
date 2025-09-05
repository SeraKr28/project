import np as np
import pandas as pd
import sqlite3
import seaborn as sns
import matplotlib.pyplot as plt


sales_data = pd.read_csv('/Users/serafimkrastev/Downloads/Messy_Sales_Data.csv')

sales_data.dropna(inplace=True)
sales_data.drop_duplicates(inplace=True)
#print(sales_data.isna().sum())

sales_data['New Price'] = sales_data['Price Per Unit'] / (sales_data['Discount'] + 1)
print(sales_data['New Price'].head())

#print(sales_data['Product'].value_counts())
#print(sales_data.groupby('Region')['Sales Volume'].sum())

sales_data['Product'].value_counts().plot(kind='bar')
#plt.show()

sales_data['Date'] = pd.to_datetime(sales_data['Date'])
sales_data['YearMonth'] = sales_data['Date'].dt.to_period('M')

monthly_sales = sales_data.groupby('YearMonth')['Sales Volume'].sum()

monthly_sales.plot(kind='line', marker='o', title='Monthly Sales Trends')
plt.xlabel('Month')
plt.ylabel('Sales Volume')
plt.grid(True)
#plt.show()