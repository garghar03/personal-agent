from pydantic import BaseModel
from datetime import time
import os
from dotenv import load_dotenv

load_dotenv()

class ChatRequest(BaseModel):
    message: str

class Reminder(BaseModel):
    task: str
    time: str   # "21:00"
    frequency: str  # "daily"
    phone_number: str = os.getenv("WHATSAPP_TO_NUM", "+1XXXXXXXXXX")  # Default to .env or custom