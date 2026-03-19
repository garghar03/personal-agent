#!/usr/bin/env python
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

print("\n" + "="*70)
print("TESTING /CHAT ENDPOINT WITH TESTCLIENT")
print("="*70)

payload = {"message": "Remind me to call mom at 3pm"}

print(f"\nPayload: {payload}")
print("\nSending POST request to /chat...")

try:
    response = client.post("/chat", json=payload)
    
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print(f"\nResponse Body:")
    print(response.text[:500])
    
    if response.status_code == 200:
        print(f"\nJSON Response:")
        print(response.json())
    else:
        print(f"\nError: {response.status_code}")
        
except Exception as e:
    import traceback
    print("\nEXCEPTION:")
    traceback.print_exc()

print("\n" + "="*70)
