# Task 13 – FastAPI with Redis Database

## Project: Product Inventory Management API

### Overview
This project demonstrates how to integrate Redis with FastAPI to build a Product Inventory Management API. It supports CRUD operations using Redis as the database.

### Technologies Used
- Python
- FastAPI
- Redis
- Docker
- Uvicorn
- Pydantic
- Swagger UI

### Project Structure
```text
task 13/
├── .venv/
├── main.py
├── database.py
├── schemas.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Features
- Connect FastAPI to Redis.
- Check Redis server connectivity.
- Create new products.
- Retrieve all products.
- Retrieve individual products.
- Update existing products.
- Delete products.
- Handle errors such as duplicate products and missing products.

### CRUD Endpoints

| Method | Endpoint | Operation |
|---|---|---|
| POST | `/products/{product_id}` | Create product |
| GET | `/products` | Get all products |
| GET | `/products/{product_id}` | Get one product |
| PUT | `/products/{product_id}` | Update product |
| DELETE | `/products/{product_id}` | Delete product |

### Running the Project

Start the Redis Docker container:

```bash
docker start redis-task13
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start FastAPI:

```bash
python -m uvicorn main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

### Learning Outcomes
- Understanding Redis fundamentals.
- Connecting Redis with FastAPI.
- Performing CRUD operations.
- Using Docker to run Redis.
- Testing APIs using Swagger UI.
- Handling HTTP status codes and exceptions.