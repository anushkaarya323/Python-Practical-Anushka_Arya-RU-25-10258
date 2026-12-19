
import pandas as pd
import numpy as np

# 1. Create sales DataFrame
data = {
    "Order_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115,
        101, 102
    ],

    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15",
        "2026-01-01", "2026-01-02"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", np.nan, "North", "West",
        "South", "East", "North", "West", "South",
        "North", "South"
    ],

    "Category": [
        "Electronics", "Clothing", "Furniture",
        "Electronics", np.nan, "Clothing",
        "Furniture", "Electronics", "Clothing",
        "Furniture", "Electronics", "Clothing",
        "Furniture", "Electronics", "Clothing",
        "Electronics", "Clothing"
    ],

    "Product": [
        "Laptop", "Shirt", "Chair", "Mobile",
        "Shoes", "Jeans", "Table", "Tablet",
        "Jacket", "Desk", "Phone", "Tshirt",
        "Sofa", "Camera", "Shoes",
        "Laptop", "Shirt"
    ],

    "Units_Sold": [
        5, 10, 3, 4, np.nan,
        8, 2, 6, 7, 3,
        5, 12, 2, 4, 9,
        5, 10
    ],

    "Unit_Price": [
        50000, 800, 3000, 20000, 2500,
        np.nan, 7000, 15000, 2000, 12000,
        18000, 900, 25000, 10000, 2500,
        50000, 800
    ]
}

df = pd.DataFrame(data)

print("ORIGINAL DATAFRAME")
print(df)

# 2. Remove duplicate records
df = df.drop_duplicates()

print("\nAFTER REMOVING DUPLICATES")
print(df)

# 3. Handle missing values using median and mode

# Numeric columns: median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Categorical columns: mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

print("\nCLEANED DATAFRAME")
print(df)

# 4. Calculate Total_Sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

# Demonstrating Series alignment
total_sales = units.mul(price)

df["Total_Sales"] = total_sales

print("\nTOTAL SALES")
print(df[["Order_ID", "Units_Sold",
          "Unit_Price", "Total_Sales"]])

# 5. Demonstrate loc indexing
print("\nUSING LOC")
print(df.loc[df["Region"] == "North"])

# 6. Demonstrate iloc indexing
print("\nUSING ILOC")
print(df.iloc[0:5, 0:5])

# 7. Filter sales greater than 50000
print("\nSALES ABOVE 50000")
filtered = df.loc[df["Total_Sales"] > 50000]
print(filtered)

# 8. Group by Region and calculate summaries
print("\nREGION-WISE SALES SUMMARY")

region_summary = df.groupby("Region").agg({
    "Total_Sales": ["sum", "mean", "count"],
    "Units_Sold": "sum"
})

print(region_summary)

# 9. Group by Category
print("\nCATEGORY-WISE SALES SUMMARY")

category_summary = df.groupby("Category").agg({
    "Total_Sales": ["sum", "mean", "count"],
    "Units_Sold": "sum"
})

print(category_summary)

# 10. Descriptive statistics
print("\nDESCRIPTIVE STATISTICS")
print(df.describe())

# 11. Check missing values
print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# 12. Save cleaned dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned sales data saved successfully!")
