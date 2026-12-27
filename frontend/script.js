console.log("Car Inventory Dashboard started");

const carList = document.getElementById("car-list");

function renderCars(cars) {
    carList.innerHTML = "";

    cars.forEach(function(car) {
        const row = document.createElement("tr");

        const idCell = document.createElement("td");
        idCell.textContent = car.id;

        const brandCell = document.createElement("td");
        brandCell.textContent = car.brand;

        const modelCell = document.createElement("td");
        modelCell.textContent = car.model;

        row.appendChild(idCell);
        row.appendChild(brandCell);
        row.appendChild(modelCell);

        carList.appendChild(row);
    });
}

async function fetchCars() {
    try {
        const response = await fetch(
            "http://127.0.0.1:8000/cars/db"
        );

        if (!response.ok) {
            throw new Error("Failed to fetch cars");
        }

        const data = await response.json();

        console.log("Database vehicles:", data);
        console.log("Total vehicles:", data.length);

        renderCars(data);

    } catch (error) {
        console.error("Error:", error);
    }
}

fetchCars();
