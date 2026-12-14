# Compunet Connections Internship – II

This repository contains the tasks, projects, and practical implementations completed after **Task 10**.

The focus of this phase is on backend development using **FastAPI, MongoDB, and MySQL**, along with database integration, authentication, and relationship management.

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
- JWT Authentication
- Git and GitHub

## Internship Tasks

| **Task** | **Topic** | **Status** |
|---|---|---|
| Task 11 | FastAPI with MongoDB – MongoDB basics and database integration | Completed |
| Task 12 | FastAPI with MongoDB – CRUD Operations | Completed |
| Task 13 | FastAPI with MongoDB – Three-collection relationships | Upcoming |
| Task 14 | FastAPI with MySQL – Three-table relationships | Upcoming |

## Task 11 and 12 – FastAPI with MongoDB

**Objective:** Learn MongoDB fundamentals and integrate MongoDB with FastAPI applications.

### Project 1: MongoDB CRUD Operations

**Features Implemented**

- Connected FastAPI to MongoDB Atlas using PyMongo.
- Created the `internship_db` database.
- Created and accessed the `students` collection.
- Implemented Create, Read, Update, and Delete (CRUD) operations.
- Used Pydantic models for request validation.
- Tested API endpoints using Swagger UI.

**API Endpoints**

| **Method** | **Endpoint** | **Description** |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/test-db` | Test MongoDB connection |
| POST | `/students` | Add a student |
| GET | `/students` | Retrieve students |
| PUT | `/students/{name}` | Update student details |
| DELETE | `/students/{name}` | Delete a student |

### Project 2: FastAPI MongoDB JWT Authentication

**Objective:** Implement secure user authentication using FastAPI, MongoDB, password hashing, and JSON Web Tokens (JWT).

**Features Implemented**

- Connected FastAPI to MongoDB Atlas using PyMongo.
- Implemented user registration and login.
- Used Passlib and bcrypt for password hashing and verification.
- Generated JWT access tokens using Python-JOSE.
- Implemented JWT token verification.
- Protected API endpoints using `HTTPBearer` and FastAPI dependencies.
- Added duplicate email validation.
- Stored user information securely in MongoDB.

**API Endpoints**

| **Method** | **Endpoint** | **Description** |
|---|---|---|
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate user and generate JWT |
| GET | `/verify-token` | Verify JWT access token |
| GET | `/me` | Retrieve authenticated user details |

## Project Structure

```text
compunet-connections-internship-2/
│
├── task 11&12/
│   ├── .gitignore
│   ├── README.md
│   ├── main.py
│   └── requirements.txt
│
├── fastapi-mongodb-jwt-authentication/
│   ├── .gitignore
│   ├── README.md
│   ├── auth.py
│   ├── database.py
│   ├── main.py
│   └── requirements.txt
│
├── task 13/
│
└── README.md
```

## Learning Outcomes

- Understanding MongoDB databases and collections.
- Integrating MongoDB Atlas with FastAPI.
- Implementing CRUD operations.
- Working with Pydantic models and request validation.
- Understanding password hashing and JWT authentication.
- Building protected API endpoints.
- Organizing backend projects and managing them using Git and GitHub.
