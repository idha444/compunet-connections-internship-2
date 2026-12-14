# Task 11 – FastAPI with MongoDB

## Overview
This project demonstrates how to integrate FastAPI with MongoDB using PyMongo and MongoDB Atlas.

## Technologies Used
- Python
- FastAPI
- MongoDB Atlas
- MongoDB Compass
- PyMongo
- Pydantic
- Uvicorn

## Features
- Connected FastAPI with MongoDB Atlas.
- Created a database named `internship_db`.
- Created a collection named `students`.
- Implemented CRUD operations:
  - Create student (POST)
  - Retrieve students (GET)
  - Update student (PUT)
  - Delete student (DELETE)
- Added Pydantic validation for student data.
- Tested API endpoints using Swagger UI.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home endpoint |
| GET | `/test-db` | Test MongoDB connection |
| POST | `/students` | Create a student |
| GET | `/students` | Retrieve all students |
| PUT | `/students/{name}` | Update student details |
| DELETE | `/students/{name}` | Delete a student |

## How to Run

1. Create and activate a virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Configure the MongoDB connection string in the `.env` file.
4. Start the application:

```bash
python -m uvicorn main:app --reload
```

5. Open Swagger UI at `http://127.0.0.1:8000/docs`.

## Learning Outcome
Learned MongoDB fundamentals, MongoDB Atlas setup, PyMongo integration, FastAPI CRUD operations, and Pydantic validation.