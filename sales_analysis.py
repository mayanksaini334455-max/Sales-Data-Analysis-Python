import pandas as pd
import matplotlib.pyplot as plt

# Read data from CSV file
df = pd.read_csv("sales_data.csv")

print("Sales Dataset:")
print(df)

# Profit Calculation
df["Profit"] = df["Sales"] - df["Expenses"]

# Total Sales & Profit
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("\nTotal Sales:", total_sales)
print("Total Profit:", total_profit)

# Highest Sales Month
max_sales = df.loc[df["Sales"].idxmax()]
print("\nHighest Sales Month:")
print(max_sales["Month"], "with sales =", max_sales["Sales"])

# Sales Graph
plt.figure()
plt.bar(df["Month"], df["Sales"])
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
for i in range(len(df)):
    plt.text(i, df["Sales"][i], df["Sales"][i], ha='center', va='bottom')
plt.savefig("sales_graph.png")
plt.show()

# Profit Graph
plt.figure()
plt.bar(df["Month"], df["Profit"])
plt.title("Monthly Profit")
plt.xlabel("Month")
plt.ylabel("Profit")
for i in range(len(df)):
    plt.text(i, df["Profit"][i], df["Profit"][i], ha='center', va='bottom')
plt.savefig("profit_graph.png")
plt.show()
