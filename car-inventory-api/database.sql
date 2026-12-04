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