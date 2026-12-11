
import os
from urllib.parse import quote_plus
from pymongo import MongoClient
from dotenv import load_dotenv
load_dotenv()

username = quote_plus(os.getenv("MONGODB_USERNAME", ""))
password = quote_plus(os.getenv("MONGODB_PASSWORD", ""))
cluster = os.getenv("MONGODB_CLUSTER")
database_name = os.getenv("DATABASE_NAME")

if not all([username, password, cluster, database_name]):
    raise ValueError("Missing MongoDB environment variables")

MONGODB_URL = (
    f"mongodb+srv://{username}:{password}@{cluster}/"
)

client = MongoClient(MONGODB_URL, serverSelectionTimeoutMS=10000)

database = client[database_name]


def get_database():
    return database


def check_connection():
    try:
        client.admin.command("ping")
        return True
    except Exception as error:
        print(f"MongoDB connection failed: {error}")
        return False
