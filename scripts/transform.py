import pandas as pd

df = pd.read_csv("data/raw/orders.csv")

# Remove duplicates
df = df.drop_duplicates()

# Handle nulls
df = df.fillna(0)

df["OrderDate"] = pd.to_datetime(df["OrderDate"])
df["ShipDate"] = pd.to_datetime(df["ShipDate"])

# Save processed parquet
df.to_parquet(
    "data/processed/orders.parquet",
    index=False
)

print("Transformation completed successfully")

print(df.head())