import uuid


import httpx

BASE_URL = "http://127.0.0.1:8000"

def test_database_get_cars():
    response = httpx.get(f"{BASE_URL}/cars/db")

    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_database_car_not_found():
    response = httpx.get(
        f"{BASE_URL}/cars/db/99999"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Car not found!"



def test_database_crud_lifecycle():
    unique_model = f"Test-{uuid.uuid4().hex[:8]}"

    response = httpx.post(
        f"{BASE_URL}/cars/db",
        json={
            "brand": "BMW",
            "model": unique_model
        }
    )

    assert response.status_code == 201
    car_id = response.json()["id"]
    url = f"{BASE_URL}/cars/db/{car_id}"

    try:
        response = httpx.get(url)
        assert response.status_code == 200
        assert response.json()["model"] == unique_model

        response = httpx.put(
            url,
            json={
                "brand": "BMW",
                "model": unique_model + "-Updated"
            }
        )

        assert response.status_code == 200

        response = httpx.get(url)
        assert response.json()["model"] == unique_model + "-Updated"

        response = httpx.delete(url)
        assert response.status_code == 200

        response = httpx.get(url)
        assert response.status_code == 404

    finally:
           httpx.delete(url)


def test_database_duplicate_car():
    car = {
        "brand": "BMW",
        "model": f"Test-{uuid.uuid4().hex[:8]}"
    }

    response = httpx.post(
        f"{BASE_URL}/cars/db",
        json=car
    )

    assert response.status_code == 201
    car_id = response.json()["id"]

    try:
        duplicate = httpx.post(
            f"{BASE_URL}/cars/db",
            json=car
        )

        assert duplicate.status_code == 409

    finally:
        httpx.delete(
            f"{BASE_URL}/cars/db/{car_id}"
        )


def test_database_invalid_car():
    response = httpx.post(
        f"{BASE_URL}/cars/db",
        json={
            "brand": "Ferrari"
        }
    )

    assert response.status_code == 422