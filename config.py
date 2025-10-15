from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")  # Make sure this is correct
db = client["expense_tracker"]  # Database name
expenses_collection = db["expenses"]  # Collection name

