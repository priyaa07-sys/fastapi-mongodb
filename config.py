
from pymongo import MongoClient
from pymongo.server_api import ServerApi

uri = "mongodb+...."#swap with mongodb url 

client = MongoClient(uri, server_api=ServerApi('1'))

db= client.todo_db
collection = db["todo_data"]

