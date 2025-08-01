from fastapi import Header, HTTPException
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

def verify_token(x_token: str = Header(...)):
    # if x_token != API_KEY:
    if x_token != "mysecuretoken":
        raise HTTPException(status_code=403, detail="Invalid token")