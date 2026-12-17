import os
import psycopg
from psycopg.rows import dict_row

def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME", "car_inventory"),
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


def add_car_to_db(brand, model):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                INSERT INTO cars (brand, model)
                VALUES (%s, %s)
                RETURNING id, brand, model
                """,
                (brand, model)
            )
    
            car = cursor.fetchone()
            conn.commit()
   
            return car



def get_car_by_id(car_id):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                "SELECT id, brand, model FROM cars WHERE id = %s",
                (car_id,)
            )
            return cursor.fetchone()


def update_car_in_db(car_id, brand, model): 
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                UPDATE cars
                SET brand = %s, model = %s
                WHERE id = %s
                RETURNING id, brand, model
                """,
                (brand, model, car_id)
            )

            car = cursor.fetchone()
            conn.commit()

            return car
            

def delete_car_from_db(car_id):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                DELETE FROM cars
                WHERE id = %s
                RETURNING id, brand, model
                """,
                (car_id,)
            )

            car = cursor.fetchone()
            conn.commit()
  
            return car