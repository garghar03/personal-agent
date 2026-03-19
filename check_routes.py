#!/usr/bin/env python
from app import app

print("\n" + "="*70)
print("REGISTERED FASTAPI ROUTES")
print("="*70)

for route in app.routes:
    if hasattr(route, 'path'):
        methods = getattr(route, 'methods', set())
        name = getattr(route, 'name', 'unknown')
        print(f"\nPath: {route.path}")
        print(f"Methods: {methods}")
        print(f"Name: {name}")
        print(f"Endpoint: {getattr(route, 'endpoint', 'N/A')}")

print("\n" + "="*70)
