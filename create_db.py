from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
 
load_dotenv()
 
DATABASE_URL = os.getenv("DATABASE_URL")
 
engine = create_engine(DATABASE_URL)
 
with engine.connect() as connection:
    connection.execute(text("commit"))
    connection.execute(text("CREATE DATABASE practicedb"))
 
print("Database practicedb created successfully!")