import pandas as pd
import sqlite3

# Connect to SQLite (creates the file if it doesn't exist)
conn = sqlite3.connect("enterprise.db")

# Load your Kaggle CSV (Change 'sales_data.csv' to your file name)
df = pd.read_csv("sales_data.csv")

# Save it as a SQL table inside the database
df.to_sql("sales", conn, if_exists="replace", index=False)

print("Database initialized successfully!")
conn.close()