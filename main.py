import os
from fastapi import FastAPI
from supabase import create_client, Client
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Test Supabase API")

url: str = os.environ.get("SUPABASE_URL", "")
key: str = os.environ.get("SUPABASE_KEY", "")

if not url or not key:
    print("Warning: SUPABASE_URL or SUPABASE_KEY not set.")

supabase: Client = create_client(url, key)

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Supabase App!"}

@app.get("/records")
def get_records():
    # Fetch all rows from the 'records' table
    response = supabase.table("records").select("*").execute()
    return response.data
