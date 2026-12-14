import pandas as pd
from sqlalchemy import create_engine

# PostgreSQL Configuration
username = "postgres"
password = "Vishal@12345"
host = "localhost"
port = "5432"
database = "Zomato_Analysis"

# Create Connection
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=username,
    password=password,
    host=host,
    port=5432,
    database=database
)

engine = create_engine(connection_url)

try:
    # Test Connection
    with engine.connect() as connection:
        print("PostgreSQL Connected Successfully!")

    # Load Clean Dataset
    df = pd.read_csv("data/processed/zomato_cleaned.csv")

    # Import Dataset
    df.to_sql(
        "zomato_restaurants",
        engine,
        if_exists="replace",
        index=False
    )

    print("Dataset Imported Successfully!")
    print("Total Records:", len(df))

except Exception as e:
    print("Error:", e)

finally:
    engine.dispose()