from pymongo.errors import DuplicateKeyError
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, EmailStr, Field
from database import users_collection, test_connection
from auth import (
    hash_password,
    verify_password,
    create_access_token,
    verify_access_token
)

app = FastAPI(title="Login Authentication API with JWT")
security = HTTPBearer()

# Login request model
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


@app.on_event("startup")
def startup_event():
    test_connection()


# Home endpoint
@app.get("/")
def home():
    return {"message": "Login Authentication API is running!"}

@app.post("/register")
def register(user: RegisterRequest):

    hashed_password = hash_password(user.password)

    try:
        users_collection.insert_one({
            "email": user.email,
            "hashed_password": hashed_password
        })

    except DuplicateKeyError:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return {
        "message": "User registered successfully!"
    }

# Login endpoint
@app.post("/login")
def login(user: LoginRequest):

    # Find user by email
    existing_user = users_collection.find_one(
        {"email": user.email}
    )

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # Verify password
    if not verify_password(
        user.password,
        existing_user["hashed_password"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # Generate JWT token
    access_token = create_access_token(
        {"sub": user.email}
    )

    return {
        "message": "Login successful!",
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": 86400
    }

@app.get("/verify-token")
def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    payload = verify_access_token(token)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    return {
        "message": "Token is valid!",
        "user_email": payload.get("sub")
    }

@app.get("/me")
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    # Extract JWT token
    token = credentials.credentials

    # Verify token
    payload = verify_access_token(token)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    # Get email from token
    email = payload.get("sub")

    # Find user in MongoDB
    user = users_collection.find_one(
        {"email": email},
        {"_id": 0, "email": 1}
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "Authenticated user details",
        "user": user
    }
