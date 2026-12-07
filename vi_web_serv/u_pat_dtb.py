from fastapi import FastAPI
from pydantic import BaseModel
import os
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client
from dotenv import load_dotenv
load_dotenv()  
sb_url: str = os.getenv("sb_url")
sb_key: str = os.getenv("sb_key")
supabase: Client = create_client(sb_url,sb_key)




app = FastAPI() 

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class u_formula(BaseModel):
  message : str

@app.post("/")
async def receive_user_formula(data: u_formula):
    received_formula = data.message
    def receive_user_formula(data: str):
        supabase.table("user_formula").insert({"formula": received_formula}).execute()
        return f"Received formula: {received_formula}"
    f_info = receive_user_formula(received_formula)
    return {
        "response_formula_info" : f_info
    }