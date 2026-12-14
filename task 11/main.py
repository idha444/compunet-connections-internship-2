from pydantic import BaseModel, Field
from fastapi import FastAPI
from pymongo import MongoClient
from dotenv import load_dotenv
import os


class Student(BaseModel):
    name: str
    age: int = Field(gt=0)
    course: str
    department: str
    marks: float = Field(ge=0, le=100)


# Load environment variables
load_dotenv()

# Connect to MongoDB Atlas
MONGO_URI = os.getenv("MONGO_URI")
client = MongoClient(MONGO_URI)

# Select database and collection
db = client["internship_db"]
students_collection = db["students"]

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI with MongoDB is running!"}

@app.get("/test-db")
def test_db():
    try:
        client.admin.command("ping")
        return {"message": "MongoDB connected successfully!"}
    except Exception as e:
        return {"error": str(e)}



@app.post("/students")
def create_student(student: Student):
    result = students_collection.insert_one(
        student.model_dump()
    )

    return {
        "message": "Student created successfully!",
        "student_id": str(result.inserted_id)
    }



@app.get("/students")
def get_students():
    students = list(students_collection.find({}, {"_id": 0}))

    return {
        "message": "Students retrieved successfully!",
        "students": students
    }



@app.put("/students/{name}")
def update_student(name: str, updated_data: Student):
    result = students_collection.update_one(
        {"name": name},
        {"$set": updated_data.model_dump()}
    )

    if result.matched_count == 0:
        return {"message": "Student not found"}

    return {"message": "Student updated successfully!"}



@app.delete("/students/{name}")
def delete_student(name: str):
    result = students_collection.delete_one(
        {"name": name}
    )

    if result.deleted_count == 0:
        return {"message": "Student not found"}

    return {"message": "Student deleted successfully!"}
