
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)

db = client["auth_db"]
users_collection = db["users"]

# Ensure every user has a unique email
users_collection.create_index("email", unique=True)

def test_connection():
    try:
        client.admin.command("ping")
        print("MongoDB connected successfully!")

    except Exception as e:
        raise RuntimeError(
            f"MongoDB connection failed: {e}"
        )

