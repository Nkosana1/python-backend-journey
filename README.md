# Python Backend Engineering Journey



[![Car Inventory CI](https://github.com/Nkosana1/python-backend-journey/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Nkosana1/python-backend-journey/actions/workflows/ci.yml)



## Project: Car Inventory API



A RESTful backend application for managing vehicle

inventory using Python, FastAPI and PostgreSQL.



## Technology Stack



- Python 3.14

- FastAPI

- PostgreSQL

- Docker

- Docker Compose

- Pytest

- HTTPX

- GitHub Actions



## Features



- Create, read, update and delete vehicles

- Persistent database storage

- Duplicate vehicle prevention

- Input validation

- HTTP error handling

- API health monitoring

- Automated testing

- Integration testing

- Continuous integration



## API Endpoints



| Method | Endpoint | Description |

|--------|----------|-------------|

| GET | /health | API health check |

| GET | /cars/db | List vehicles |

| POST | /cars/db | Create vehicle |

| GET | /cars/db/{id} | Find vehicle |

| PUT | /cars/db/{id} | Update vehicle |

| DELETE | /cars/db/{id} | Delete vehicle |



## Getting Started



Requirements: Docker and Docker Compose.



Navigate to the project directory:



```bash

cd car-inventory-api

```



Set DB_PASSWORD in a local .env file before starting.

Do not commit real database credentials.



Start the application:



```bash

docker compose up --build -d

```



## API Documentation



http://127.0.0.1:8000/docs



## Testing



The project includes 16 automated API tests and

5 integration tests.



GitHub Actions automatically runs both test suites.



## Development Roadmap



- [x] Python fundamentals

- [x] REST API development

- [x] PostgreSQL integration

- [x] Docker containerization

- [x] Automated testing

- [x] Continuous integration

- [ ] Frontend development

- [ ] Authentication and authorization

- [ ] AWS cloud deployment



## Author



Nkosana Ncube



Aspiring Backend and Cloud Engineer.

## Day 80 - Backend Foundation Milestone

Completed on December 24, 2026.

- Docker containers successfully built and started.
- PostgreSQL database health verified.
- FastAPI health endpoint verified.
- Database connectivity and data retrieval verified.
- GitHub Actions CI pipeline passing.
- Environment variable protection verified.
- Swagger UI documentation verified.

The backend foundation is complete.

Next phase: Frontend development using HTML, CSS
and JavaScript.





