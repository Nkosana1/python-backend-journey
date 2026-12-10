import os
import psycopg
from psycopg.rows import dict_row

def get_connection():
    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname="car_inventory",
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"]



    )

def get_all_cars():
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                "SELECT id, brand, model FROM cars ORDER BY id"
            )
            return cursor.fetchall()