import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("sales_data.csv")
print("First 5 rows:\n", df.head())

# Info
print("\nDataset Info:")
print(df.info())

# Group by Product
product_sales = df.groupby("Product")["Sales"].sum().reset_index()
print("\nTotal Sales by Product:\n", product_sales)

# Plot Product Sales
plt.figure(figsize=(8,5))
plt.bar(product_sales["Product"], product_sales["Sales"], color="skyblue")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.show()

# Group by Region
region_sales = df.groupby("Region")["Sales"].sum().reset_index()
plt.figure(figsize=(8,5))
plt.bar(region_sales["Region"], region_sales["Sales"], color="orange")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.show()
