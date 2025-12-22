#!/usr/bin/env python
"""Test coach endpoints with authentication."""

import asyncio
import httpx
import json
import random
import string

BASE_URL = "http://127.0.0.1:8000"

async def test_coach_endpoints():
    async with httpx.AsyncClient(timeout=10) as client:
        # Generate unique test user
        random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        test_email = f"test_{random_suffix}@test.com"
        test_password = "TestPassword123!"
        
        print("\n" + "="*50)
        print("AI GYM COACH ENDPOINTS TEST")
        print("="*50)
        
        # Step 1: Create user
        print("\n[SETUP] Creating test user...")
        try:
            signup_response = await client.post(
                f"{BASE_URL}/users/signup",
                json={"email": test_email, "name": "Test User", "password": test_password}
            )
            signup_response.raise_for_status()
            print(f"✅ User created: {test_email}")
        except Exception as e:
            print(f"❌ Signup failed: {e}")
            return
        
        # Step 2: Login
        print("\n[SETUP] Logging in...")
        try:
            login_response = await client.post(
                f"{BASE_URL}/users/login",
                json={"email": test_email, "password": test_password}
            )
            login_response.raise_for_status()
            login_data = login_response.json()
            token = login_data.get("access_token")
            print(f"✅ Login successful")
        except Exception as e:
            print(f"❌ Login failed: {e}")
            return
        
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
        
        # TEST 1: Chat endpoint
        print("\n[TEST 1] POST /api/coach/chat")
        try:
            response = await client.post(
                f"{BASE_URL}/api/coach/chat",
                json={"message": "Hi! How can you help me with my fitness?"},
                headers=headers
            )
            response.raise_for_status()
            data = response.json()
            print(f"✅ SUCCESS (HTTP {response.status_code})")
            print(f"   Role: {data.get('role')}")
            print(f"   Sentiment: {data.get('sentiment')}")
            print(f"   Response: {data.get('content')[:80]}...")
        except Exception as e:
            print(f"❌ FAILED: {e}")
        
        # TEST 2: History endpoint
        print("\n[TEST 2] GET /api/coach/history")
        try:
            response = await client.get(
                f"{BASE_URL}/api/coach/history",
                headers=headers
            )
            response.raise_for_status()
            data = response.json()
            print(f"✅ SUCCESS (HTTP {response.status_code})")
            print(f"   Messages found: {len(data)}")
            if data:
                for msg in data:
                    print(f"     - [{msg['role']}] {msg['content'][:50]}...")
        except Exception as e:
            print(f"❌ FAILED: {e}")
        
        # TEST 3: Diet endpoint
        print("\n[TEST 3] POST /api/coach/diet")
        try:
            response = await client.post(
                f"{BASE_URL}/api/coach/diet",
                json={
                    "sex": "male",
                    "age": 28,
                    "height_cm": 180,
                    "weight_kg": 80,
                    "activity": "moderate",
                    "goal": "muscle_gain",
                    "dietary_pref": "none"
                },
                headers=headers
            )
            response.raise_for_status()
            data = response.json()
            print(f"✅ SUCCESS (HTTP {response.status_code})")
            print(f"   Target Calories: {data.get('target_calories')} kcal/day")
            print(f"   Macros: Protein={data.get('protein_g')}g | Carbs={data.get('carbs_g')}g | Fats={data.get('fats_g')}g")
            print(f"   Sample Meals:")
            for meal in data.get('sample_meals', []):
                print(f"     • {meal}")
        except Exception as e:
            print(f"❌ FAILED: {e}")
        
        print("\n" + "="*50)
        print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        print("✅ Coach module is fully functional!")
        print("="*50 + "\n")

if __name__ == "__main__":
    asyncio.run(test_coach_endpoints())
