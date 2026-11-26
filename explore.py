#explore.py
#Author: Keerthana Pallela
#Module 13 Lab: First DataFrame — Retail Sales Explorer

# Self-Assessment 
# 1.
# 2.
# 3.
 
import os 
import pandas as pd 
df = pd.read_csv("data/retail_sales.csv")  # read the CSV file into a DataFrame

print ("----Exercise 1: Load it----")
print(df.head())  
print(df.shape)  
print(df.columns.tolist())  
print(df.dtypes)  

print("----Exercise 2: Filter by region----")
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

print ("----Exercise 3: Top 5 by revenue----")
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)

top10 = df.sort_values("revenue", ascending=False).head(10)
print(top10)

print ("----Exercise 4: Two-condition filter----")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

print("----Exercise 5: A new column----")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print("Mean per-unit price:", df["per_unit"].mean())

print("----Exercise 6: Unique values----")
print(df["region"].unique())
print(df["region"].value_counts(dropna=False))  # also counts missing values

print("----Exercise 7: Select Columns----")
subset = df[["region", "product", "revenue"]]
print(subset.shape)

print("----Exercise 8: Save----")
df.to_csv("data/explored.csv", index=False)
print("File exists:", os.path.exists("data/explored.csv"))
with open("data/explored.csv") as f:
    print("Header:", f.readline().strip())