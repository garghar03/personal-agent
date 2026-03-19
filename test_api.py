#!/usr/bin/env python
import requests
import json
import sys

print("=" * 70)
print("TESTING API ENDPOINT")
print("=" * 70)

url = "http://localhost:8000/chat"
payload = {"message": "Remind me to call mom at 3pm"}

print(f"\nURL: {url}")
print(f"Payload: {json.dumps(payload, indent=2)}")

try:
    print("\nSending POST request...")
    response = requests.post(url, json=payload, timeout=10)
    
    print(f"\nStatus Code: {response.status_code}")
    print(f"Content-Type: {response.headers.get('content-type')}")
    
    print("\nResponse Body:")
    print("-" * 70)
    print(response.text[:1000])
    print("-" * 70)
    
    if response.status_code == 200:
        try:
            data = response.json()
            print("\nParsed JSON:")
            print(json.dumps(data, indent=2))
        except:
            print("Could not parse as JSON")
    else:
        print(f"\nError Response: {response.status_code}")
        
except Exception as e:
    import traceback
    print("\nEXCEPTION:")
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
