import pandas as pd
from sqlalchemy import create_engine

# Read processed parquet
df = pd.read_parquet(
    "data/processed/orders.parquet"
)

print(df.head())

# SQL Server connection
connection_string = (
    "mssql+pyodbc://@localhost\\SQLEXPRESS/SalesETL?"
    "driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"

)

engine = create_engine(connection_string)

# Load into SQL table
df.to_sql(
    "Orders",
    engine,
    if_exists="append",
    index=False
)

print("Data loaded successfully")