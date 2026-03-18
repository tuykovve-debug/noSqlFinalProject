from pymongo import MongoClient

client = MongoClient("mongodb://localhost:28000")

db = client["university"]

students = db["students"]
teachers = db["teachers"]
courses = db["courses"]
grades = db["grades"]