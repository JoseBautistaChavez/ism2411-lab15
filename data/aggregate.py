# Self Assessment Questions
# 1. 
#    
# 2. 
#    
# 3. 
#    

import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('data/clean_sales.csv', parse_dates = ["order_date"])
print(df.head())

# --- Exercise 1 ---
print("--- Exercise 1 ---")
print(df.groupby("region")["revenue"].sum().reset_index())
by_region = df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending = False)
print(by_region)
plt.figure(figsize=(10,5))
plt.bar(by_region["region"], by_region["revenue"], color = "#fbbf24")
plt.title("Total Revenue by Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

# --- Exercise 2 ---
print("--- Exercise 2 ---")
df['month'] = df['order_date'].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()
print(monthly)

# --- Exercise 3 ---
print("--- Exercise 3 ---")

# --- Exercise 4 ---
print("--- Exercise 4 ---")

# --- Exercise 5 ---
print("--- Exercise 5 ---")

# --- Exercise 6 ---
print("--- Exercise 6 ---")
by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"]
print(by_region.sort_values("aov", ascending=False))
# The South region has the most orders, and the North region has the highest average order value.

# --- Exercise 7 ---
print("--- Exercise 7 ---")