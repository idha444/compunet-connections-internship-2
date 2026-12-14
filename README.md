# Compunet Connections Internship – Part 2

This repository contains the tasks, projects, and practical implementations completed during **Part 2 of my internship at Compunet Connections**.

The focus of this phase is on backend development using **FastAPI, MongoDB, and MySQL**, along with database integration and relationship management.

## Technologies Used

- Python
- FastAPI
- MongoDB Atlas
- MongoDB Compass
- PyMongo
- MySQL
- SQLAlchemy
- Pydantic
- Uvicorn
- Git and GitHub

## Internship Tasks

| Task | Topic | Status |
|---|---|---|
| Task 11 | FastAPI with MongoDB – MongoDB basics and database integration | Completed |
| Task 12 | FastAPI with MongoDB – CRUD Operations | Upcoming |
| Task 13 | FastAPI with MongoDB – Three-collection relationships | Upcoming |
| Task 14 | FastAPI with MySQL – Three-table relationships | Upcoming |

## Task 11 – FastAPI with MongoDB

**Objective:** Learn the basics of MongoDB and integrate MongoDB with a FastAPI application.

### Features Implemented
- Connected FastAPI to MongoDB Atlas using PyMongo.
- Created the `internship_db` database.
- Created and accessed the `students` collection.
- Implemented Create, Read, Update, and Delete operations.
- Used Pydantic models for request validation.
- Tested API endpoints using Swagger UI.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/test-db` | Test MongoDB connection |
| POST | `/students` | Add a student |
| GET | `/students` | Retrieve students |
| PUT | `/students/{name}` | Update student details |
| DELETE | `/students/{name}` | Delete a student |

## Project Structure

```text
compunet-connections-internship-2/
│
├── task 11/
│   ├── .gitignore
│   ├── README.md
│   ├── main.py
│   └── requirements.txt
│
└── README.md
```