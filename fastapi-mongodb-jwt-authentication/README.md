# FastAPI MongoDB JWT Authentication API

A secure user authentication API built using **FastAPI** and **MongoDB**, featuring password hashing, login verification, and JWT access tokens with a 24-hour expiration.

## Features

- User registration with email validation
- Password hashing using bcrypt
- Secure login and password verification
- JWT access token generation
- 24-hour token expiration
- JWT token verification
- Protected user profile endpoint
- MongoDB Atlas integration
- Duplicate email prevention

## Technologies Used

- Python
- FastAPI
- MongoDB Atlas
- PyMongo
- Pydantic
- Passlib
- bcrypt
- Python-JOSE
- Uvicorn
- Python-dotenv

## Project Structure

```text
fastapi-mongodb-jwt-authentication/
│
├── auth.py
├── database.py
├── main.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd fastapi-mongodb-jwt-authentication
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
MONGO_URI=your_mongodb_connection_string
SECRET_KEY=your_secret_key
```

Keep your `.env` file private. Never upload it to GitHub.

### 5. Run the application

```bash
python -m uvicorn main:app --reload
```

### 6. Open Swagger UI

Visit:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate a user |
| GET | `/verify-token` | Verify JWT token |
| GET | `/me` | Retrieve authenticated user details |

## Authentication Workflow

1. A user registers with an email and password.
2. The password is hashed using bcrypt.
3. User details are stored in MongoDB.
4. The user logs in with their credentials.
5. The API verifies the password and generates a JWT.
6. The JWT is valid for 24 hours.
7. Protected endpoints validate the token before returning user information.

## Security Features

- Passwords are never stored in plain text.
- Duplicate email registrations are prevented using a MongoDB unique index.
- JWT tokens are signed using HS256.
- Invalid and expired tokens are rejected.
- Sensitive configuration values are stored in environment variables.

## Future Improvements

- Refresh token implementation
- User logout and token revocation
- Role-based access control
- Automated API testing

## Author

Developed as a personal backend development project to practise FastAPI, MongoDB, password hashing, and JWT authentication.