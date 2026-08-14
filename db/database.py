from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()


db_username = os.getenv('DB_USERNAME')
db_password = os.getenv('DB_PASSWORD')

client = MongoClient(f"mongodb+srv://{db_username}:{db_password}@cluster0.yoczwia.mongodb.net/maternix?retryWrites=true&w=majority&appName=Cluster0")
db = client['maternix']

users_collection = db["users"]

plans_collection = db["plans"]

inquiries_collection = db["inquiries"]

users_collection.create_index("username", unique=True)
users_collection.create_index("email", unique=True)
users_collection.create_index("phone_number", unique=True)

def test_connection():
    """
    Tests the MongoDB connection.
    """
    try:
        client.admin.command("ping")
        print("Successfully connected to MongoDB Atlas.")
    except Exception as e:
        print(f"❌ MongoDB Connection Failed: {e}")


# Run only when executed directly
if __name__ == "__main__":
    test_connection()