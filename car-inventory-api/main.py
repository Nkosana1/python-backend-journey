from pydantic import BaseModel

import json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database import get_all_cars, add_car_to_db
from psycopg.errors import UniqueViolation
from database import get_car_by_id
from database import update_car_in_db
from database import delete_car_from_db

class Car(BaseModel):
    brand: str
    model: str

app = FastAPI(
    title="Car Inventory API",
    description="A REST API for managing vehicle inventory.",
    version="1.0.0"    


)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

def load_cars():
    with open("cars.json", "r") as file:
        return json.load(file)

@app.get("/")
def home():
    return {"message": "Welcome to my Car Inventory API"}


@app.get("/cars")
def get_cars():
    return load_cars()

@app.post("/cars", status_code=201)
def add_car(car: Car):
    cars = load_cars()

    for existing_car in cars:
        if (
 
            existing_car["brand"].strip().lower() == car.brand.strip().lower()
            and existing_car["model"].strip().lower() == car.model.strip().lower()

        ):

            raise HTTPException(
                status_code=409,
                detail="This car already exists!"

            )
    cars.append(car.model_dump())

    with open("cars.json", "w") as file:
        json.dump(cars, file, indent=4)

    return {
        "message": "Car saved successfully!",
        "car": car   

    }


@app.delete("/cars/db/{car_id}")
def delete_database_car(car_id: int):
    car = delete_car_from_db(car_id)

    if car is None:
        raise HTTPException(
            status_code=404,
            detail="Car not found!"
        )

    return {
        "message": "Car delete successfully!",
        "car": car
    }



@app.delete("/cars/{brand}/{model}", status_code=200)
def delete_car(brand:str,model:str):
    cars = load_cars()

    for car in cars:
        if (
            car["brand"].strip().lower() == brand.strip().lower()
            and car["model"].strip().lower() == model.strip().lower()
        ):
            cars.remove(car)

            with open("cars.json", "w") as file:
                json.dump(cars, file, indent=4)

            return {"message": "Car deleted successfully!"}


    raise HTTPException(
        status_code=404,
        detail="Car not found!"

    )

@app.get("/health")
def health_check():
    return {
    
        "status": "healthy",
        "service": "Car Inventory API"

    }

@app.put("/cars/db/{car_id}")
def update_database_car(car_id: int, car: Car):
    try:
        updated_car = update_car_in_db(
            car_id, car.brand, car.model
        )

        if updated_car is None:
            raise HTTPException(
                status_code=404,
                detail="Car not found!"
            )
        return updated_car

    except UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="This car already exists!"
        )



@app.put("/cars/{brand}/{model}")
def update_car(brand: str, model: str, updated_car: Car):
    cars = load_cars()

    for index, car in enumerate(cars):
        if (
            car["brand"].lower() == brand.lower()
            and car["model"].lower() == model.lower()
        ):
            for other_index, existing_car in enumerate(cars) :
                if (
                    other_index != index
                    and existing_car["brand"].lower() == updated_car.brand.lower()
                    and existing_car["model"].lower() == updated_car.model.lower()

                ):


                    raise HTTPException(
                        status_code=409,
                        detail="This car already exists!"
                    ) 

            cars[index] = updated_car.model_dump()

            with open("cars.json", "w") as file:
                json.dump(cars, file, indent=4)

            return {
                "message": "Car updated successfully!",
                "car": updated_car

            }

    raise HTTPException(
        status_code=404,
        detail="Car not found!"

    )


@app.get("/cars/db/{car_id}")
def read_database_car(car_id: int):
    car = get_car_by_id(car_id)

    if car is None:
        raise HTTPException(
            status_code=404,
            detail="Car not found!"
        )
    return car



@app.get("/cars/{brand}/{model}")
def get_car(brand: str, model: str):
    cars = load_cars()

    for car in cars:
        if (
            car["brand"].lower() == brand.lower()
            and car["model"].lower() == model.lower()

        ):
            return car

    raise HTTPException(
        status_code=404,
        detail="Car not found!"

    )

@app.get("/cars/db")
def read_database_cars():
    return get_all_cars()


@app.post("/cars/db", status_code=201)
def create_database_car(car: Car):
    try:
        return add_car_to_db(car.brand, car.model)
    except UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="This car already exists!"
        )



