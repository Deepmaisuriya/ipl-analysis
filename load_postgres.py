import pandas as pd
from sqlalchemy import create_engine, URL

# PostgreSQL connection details
url = URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password="Your_password",
    host="localhost",
    port=5432,
    database="ipl",
)
engine = create_engine(url)

# Load the CSV into a table named "deliveries"
df = pd.read_csv("data/deliveries.csv")
df.to_sql("deliveries", engine, if_exists="replace", index=False, chunksize=10000)
print("Loaded rows:", len(df))