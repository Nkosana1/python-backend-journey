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

        const actionCell = document.createElement("td");
        const deleteButton = document.createElement("button");

        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";
        deleteButton.type = "button";
        deleteButton.addEventListener("click", function(){
            deleteCar(car.id);
        });

        const editButton = document.createElement("button");
       
        editButton.textContent = "Edit";
        editButton.className = "edit-btn";
        editButton.type = "button";

        editButton.addEventListener("click", async () => {
            const updatedBrand = prompt(
                "Enter new brand:",
                car.brand
            );  

            if (updatedBrand === null) {
                return;
            }      

            const updatedModel = prompt(
                "Enter new model:",
                car.model
            );

            if (updatedModel === null) {
                return;
            }

            try {
                const response = await fetch(
                    `http://127.0.0.1:8000/cars/db/${car.id}`,
                    {

                        method: "PUT",
                        headers: {
                            "Content-Type": "application/json"
                        },

                        body: JSON.stringify({
                            brand: updatedBrand,
                            model: updatedModel

                        })

                     }

                );

                if (!response.ok) {
                    throw new Error("Failed to update vehicle");

                }

                alert("Vehicle updated successfully!");

                await fetchCars();

            } catch (error) {

                console.error(error);

                alert("Failed to update vehicle!");

            }




            
        });


        actionCell.appendChild(editButton);

        actionCell.appendChild(deleteButton);
        row.appendChild(actionCell);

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


const carForm = document.getElementById("add-car-form");

carForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const brand = document.getElementById("brand").value.trim();
    const model = document.getElementById("model").value.trim();

    if (!brand || !model) {
        alert("Please enter a brand and model.");
        return;
    }

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/cars/db",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ brand, model })
            }
        );

        if (!response.ok) {
            throw new Error("Failed to add vehicle");
        }

        carForm.reset();
        await fetchCars();

        alert("Vehicle added successfully!");

    } catch (error) {
        console.error("Error:", error);
        alert("Failed to add vehicle.");
    }
});

async function deleteCar(id) {
    const confirmed = confirm(
        "Are you sure you want to delete this vehicle?"
    );

    if (!confirmed) {
        return;
    }

    try {
        const response = await fetch(
            `http://127.0.0.1:8000/cars/db/${id}`,
            {
                method: "DELETE"
            }
        );

        if (!response.ok) {
            throw new Error("Failed to delete vehicle");
        }

        await fetchCars();

        alert("Vehicle deleted successfully!");

    } catch (error) {
        console.error("Error:", error);
        alert("Failed to delete vehicle.");
    }
}


function validateVehicle(brand,model) {
    if (!brand.trim() || !mode.trim()) {
        alert("Please enter both brand and model.");
        return false;
    }
    
    return true;
}
