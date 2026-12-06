import os
import psycopg

def get_connection():
    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname="car_inventory",
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"]



    )