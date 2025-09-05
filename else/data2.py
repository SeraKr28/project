import np as np
import pandas as pd
import sqlite3
import seaborn as sns
import matplotlib.pyplot as plt


# Sample DataFrame
data = {'Product': ['A', 'B', 'C'], 'Sales': [100, 150, 200]}
df = pd.DataFrame(data)

# Print DataFrame
print(df)

# Basic calculation with NumPy
sales_array = np.array(df['Sales'])
print("Total Sales:", np.sum(sales_array))

# Plot sales
plt.figure(figsize=(6,4))
sns.barplot(x='Product', y='Sales', data=df)
plt.title("Sales by Product")
plt.show()

# Save to SQLite database
conn = sqlite3.connect('sales.db')
df.to_sql('sales_data', conn, if_exists='replace', index=False)
print("Data saved to database!")
conn.close()