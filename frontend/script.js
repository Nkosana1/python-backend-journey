console.log("Car Inventory Dashboard started");

const appName = "Car Inventory Dashboard";

let totalCars = 3;

const cars = [
    {id: 1, brand: "Ferrari", model: "F40"},
    {id: 2, brand: "Toyota", model: "GR Supra"},
    {id: 4, brand: "Porsche", model: "911 GT3 RS"}
];

console.log(appName);
console.log("Total vehicles:", totalCars);

for (const car of cars) {
    console.log(car);
}


const carList = document.getElementById("car-list");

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

    } catch (error) {
        console.error("Error:", error);
    }
}

fetchCars();
