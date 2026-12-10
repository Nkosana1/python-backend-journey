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