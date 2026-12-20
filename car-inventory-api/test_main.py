import uuid
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_get_cars():
    response = client.get("/cars")
    assert response.status_code == 200
    assert isinstance(response.json(),list)

def test_car_not_found():
    response = client.get("/cars/Unknown/Unknown")
    assert response.status_code == 404

def test_add_car(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    inventory = tmp_path / "cars.json"
    inventory.write_text("[]")

    response = client.post(

        "/cars",
        json={
            "brand": "Bugatti",
            "model": "Chiron"

        }


    )
    assert response.status_code in (200, 201)

def test_duplicate_car():
    cars = client.get("/cars").json()
    assert len(cars) > 0

    existing_car = cars[0]

    response = client.post("/cars", json=existing_car)

    assert response.status_code == 409

def test_update_car():
    cars = client.get("/cars").json()
    car = cars[0]

    brand = car["brand"]
    model = car["model"]

    response = client.put(
        f"/cars/{brand}/{model}",
        json=car

    )
    assert response.status_code == 200

def test_delete_car(tmp_path,monkeypatch):
    monkeypatch.chdir(tmp_path)

    (tmp_path / "cars.json").write_text(
     '[{"brand": "Ferrari", "model": "F40"}]'
    )

    response = client.delete("/cars/Ferrari/F40")

    assert response.status_code == 200

    response = client.get("/cars/Ferrari/F40")

    assert response.status_code == 404

def test_invalid_car():
    response = client.post(
        "/cars",  
        json={"brand": "Ferrari"}

    )

    assert response.status_code == 422

def test_get_database_cars():
    response = client.get("/cars/db")

    assert response.status_code == 200

    cars = response.json()

    assert isinstance(cars, list)
    assert len(cars) > 0

    assert "id" in cars[0]
    assert "brand" in cars[0]
    assert "model" in cars[0]


def test_create_database_car():
    from uuid import uuid4
    from database import get_connection

    brand = "Test Ferrari"
    model = uuid4().hex

    try:
        response = client.post(
            "/cars/db",
            json={"brand": brand, "model": model}
        )

        assert response.status_code == 201

        car = response.json()

        assert car["brand"] == brand
        assert car["model"] == model
        assert "id" in car

    finally:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM cars WHERE brand = %s AND model = %s",
                    (brand, model)
                )
                conn.commit()


def test_duplicate_database_car():
    from uuid import uuid4
    from database import get_connection

    brand = "Test Lamborghini"
    model = uuid4().hex

    try:
        response = client.post(
            "/cars/db",
            json={"brand": brand, "model": model }
        )

        assert response.status_code == 201

        duplicate = client.post(
            "/cars/db",
            json={
                "brand": brand.lower(),
                "model": model.upper()
            }
        )

        assert duplicate.status_code == 409
        assert duplicate.json()["detail"] == "This car already exists!"
   

    finally:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM cars WHERE LOWER(brand) = LOWER(%s) AND LOWER(model) = LOWER(%s)",
                    (brand, model)
                )
                conn.commit()



def test_get_database_car_by_id():
    response = client.post(
        "/cars/db",
        json={
            "brand": "Test Ferrari",
            "model": str(uuid.uuid4())
        }
    )

    assert response.status_code == 201
    car = response.json()
    car_id = car["id"]

    try:
        response = client.get(f"/cars/db/{car_id}")

        assert response.status_code == 200
        assert response.json()["id"] == car_id
        assert response.json()["brand"] == car["brand"]
        assert response.json()["model"] == car["model"]

    finally:
        client.delete(f"/cars/db/{car_id}")
  


def test_database_car_not_found():
    response = client.get("/cars/db/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Car not found!"



def test_update_database_car():
    from uuid import uuid4
    from database import get_connection

    brand = "Test Lamborghini"
    model = uuid4().hex

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO cars (brand, model) VALUES (%s, %s) RETURNING id",
                (brand, model)
            )
            car_id = cursor.fetchone()[0]
        conn.commit()

    try:
        response = client.put(
            f"/cars/db/{car_id}",
            json={
                "brand": brand,
                "model": model + "V12"
            }
        )

        assert response.status_code == 200

        response = client.get(f"/cars/db/{car_id}")

        assert response.status_code == 200
        assert response.json()["model"] == model + "V12"

    finally:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM cars WHERE id = %s",
                    (car_id,)
                )
            conn.commit()

def test_update_database_car_not_found():
    response = client.put(
        "/cars/db/999999",
        json={
            "brand": "Ferrari",
            "model": "F80"
        }
    )

    assert response.status_code == 404



def test_delete_database_car():
    response = client.post(
        "/cars/db",
        json={
            "brand": "Test Lamborghini",
            "model": str(uuid.uuid4())
        }
    )

    assert response.status_code == 201
    car_id = response.json()["id"]

    response = client.delete(f"/cars/db/{car_id}")
    assert response.status_code == 200

    response = client.get(f"/cars/db/{car_id}")
    assert response.status_code == 404