import os
from dotenv import load_dotenv
from twilio.rest import Client

# Load environment variables from .env file
load_dotenv()

# Get credentials from environment
twilio_sid = os.getenv("TWILIO_SID")
twilio_auth_token = os.getenv("TWILIO_AUTH_TOKEN")

# Validate credentials are present
if not twilio_sid or not twilio_auth_token:
    raise ValueError(
        "Missing Twilio credentials. Please set TWILIO_SID and "
        "TWILIO_AUTH_TOKEN in your .env file."
    )

# Initialize Twilio client
client = Client(twilio_sid, twilio_auth_token)

def send_whatsapp(message, phone_number=None):
    """Send WhatsApp message to specified phone number or default from env"""
    # Load sender from environment
    whatsapp_from = os.getenv("WHATSAPP_FROM_NUM")
    
    # Use provided phone number or default from env
    whatsapp_to = phone_number or os.getenv("WHATSAPP_TO_NUM")
    
    if not whatsapp_to:
        raise ValueError("No recipient phone number provided and WHATSAPP_TO_NUM not set in .env file")
    
    if not whatsapp_from:
        raise ValueError("WHATSAPP_FROM_NUM not set in .env file")
    
    # Ensure numbers have whatsapp: prefix if not already present
    from_num = whatsapp_from if whatsapp_from.startswith("whatsapp:") else f"whatsapp:{whatsapp_from}"
    to_num = whatsapp_to if whatsapp_to.startswith("whatsapp:") else f"whatsapp:{whatsapp_to}"
    
    client.messages.create(
        from_=from_num,
        to=to_num,
        body=f"Reminder: {message}"
    )