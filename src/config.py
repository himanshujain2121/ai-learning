from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")
ENVIRONMENT = os.getenv("ENVIRONMENT")

NAME = os.getenv("NAME")

print("Api key :",GROQ_API_KEY)
print("Model Name :",MODEL_NAME)
print("Environment :",ENVIRONMENT)

print("Name :",NAME)