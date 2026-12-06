# Self Assessment Questions
# 1. The charts are accurate, however, they don't mention any key findings, so next time I need to include them
#    in the title.  
# 2. Exercise 1: Out of all regions, the South drove the most revenue.
#    Exercise 2: December drove $200,735.89 in revenue, which was 26.2% above average.
#    Exercise 3: Order sizes vary greatly, which is why the median must be used to determine the average customer
#                order rather than the mean, which would show a less reliable amount due to outliers.
# 3. What I'll have to work more on is being able to provide findings using code to analyze values, averages, and
#    most importantly, determine trends in the business.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('data/clean_sales.csv', parse_dates = ["order_date"])
print(df.head())

# --- Exercise 1 ---
# Which region generates the most revenue?
print("--- Exercise 1 ---")
print(df.groupby("region")["revenue"].sum().reset_index())
by_region = df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending = False)
print(by_region)
plt.figure(figsize=(10,5))
plt.bar(by_region["region"], by_region["revenue"], color = "#006747", edgecolor="#CFC493")
plt.title("Total Revenue by Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

# --- Exercise 2 ---
# What are trends in total revenue across months?
print("--- Exercise 2 ---")
df['month'] = df['order_date'].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()
print(monthly)
plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#006747")
plt.title("Monthly Revenue Trend")
plt.xticks(range(1, 13))
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()
average = monthly["revenue"].mean()
peak = monthly.loc[monthly["revenue"].idxmax()]
pct_above = ((peak["revenue"] - average) / average) * 100
print(f"The peak month was Month {int(peak['month'])} (${peak['revenue']:,.2f}), which was {pct_above:.1f}% above average. (${average:,.2f})")
# ^ The peak month was December, which was 26.2% above average.

# --- Exercise 3 ---
# How are order sizes distributed for all sales?
print("--- Exercise 3 ---")
plt.figure(figsize=(10,5))
plt.hist(df["revenue"], bins=20, color="#006747", edgecolor="#CFC493")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
print(f"Mean order size: ${df["revenue"].mean()}")
print(f"Median order size: ${df["revenue"].median()}")
# The order size distribution is right-skewed, which means a business analyst should choose the median as the large outlier would inflate
# the mean.

# --- Exercise 4 ---
# Which product category generates the most revenue?
print("--- Exercise 4 ---")
cat_rev = df.groupby("product_category")["revenue"].sum().reset_index().sort_values("revenue", ascending = False)
plt.figure(figsize=(10, 5))
plt.bar(cat_rev["product_category"], cat_rev["revenue"], color="#006747", edgecolor="#CFC493")
plt.title("Total Revenue By Product Category")
plt.xlabel("Category")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()
# The business gets the most revenue from the Electronics category.

# --- Exercise 5 ---
print("--- Exercise 5 ---")
plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="#006747", edgecolor="#CFC493")
plt.title("Total Revenue by Region")
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
# Seaborn automatically adds the x and y axis labels from column names and can be set up simpler with less code.

# --- Exercise 6 ---
print("--- Exercise 6 ---")
by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"]
print(by_region.sort_values("aov", ascending=False))
# The South region has the most orders, and the North region has the highest average order value.

# --- Exercise 7 ---
# Added business questions for Exercises 1-4.