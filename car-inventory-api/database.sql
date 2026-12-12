CREATE TABLE cars (
    id SERIAL PRIMARY KEY,
    brand VARCHAR(100) NOT NULL,
    model VARCHAR(100) NOT NULL

);

INSERT INTO cars (brand, model)
VALUES ('Ferrari', 'F40');

INSERT INTO cars (brand, model)
VALUES ('Toyota', 'GR Supra');

SELECT * FROM cars;

--Prevent case-insensitive duplicate cars
CREATE UNIQUE INDEX IF NOT EXISTS cars_brand_model_unique
ON cars (LOWER(brand), LOWER(model));