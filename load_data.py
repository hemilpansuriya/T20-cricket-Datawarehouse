import pandas as pd
from sqlalchemy import create_engine
import time
import os

MATCH_FILE = "matchwise_data.csv"
DELIVERY_FILE = "deliverywise_data.csv"

#connection to docker postgres

engine = create_engine('postgresql://airflow:airflow@localhost:5432/cricket_warehouse')

def run_etl():
    #check if files exist before starting
    if not os.path.exists(MATCH_FILE) or not os.path.exists(DELIVERY_FILE):
        print("Error: CSV files are not found")
        return
    
    try:
        print("Starting local ETL process...")
        #Load match data
        print(f"Reading {MATCH_FILE}...")
        df_m = pd.read_csv(MATCH_FILE)
        df_m['date'] = pd.to_datetime(df_m['date'])
        df_m.to_sql('matchwise_data' , engine , if_exists='replace' , index=False)
        print(f"Matchwise data loaded")

        #Load delivery data
        print(f"reading {DELIVERY_FILE}...")
        start_time = time.time()

        #use chunk to keep memory file low in docker
        for chunk in pd.read_csv(DELIVERY_FILE, chunksize=50000):
            chunk.to_sql('deliverywise_data', engine, if_exists='append', index=False)
            print("Ingested 50000 rows...")
            end_time = time.time()
            print(f"ETL complete. Time taken: {round(end_time - start_time, 2)} seconds.")
            
    except Exception as e:
        print(f"ETL failed: {e}")

if __name__ == "__main__":
    run_etl()