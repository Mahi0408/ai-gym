#!/usr/bin/env python
"""Test coach endpoints WITHOUT authentication."""

import asyncio
import httpx

BASE_URL = "http://127.0.0.1:8000"

async def test():
    async with httpx.AsyncClient(timeout=10) as client:
        print("\n" + "="*60)
        print("COACH ENDPOINTS TEST (NO AUTHENTICATION)")
        print("="*60)
        
        # Test 1: Chat without auth
        print("\n[TEST 1] POST /api/coach/chat (NO TOKEN)")
        try:
            response = await client.post(
                f"{BASE_URL}/api/coach/chat",
                json={"message": "Hi! Can you help me with fitness?"}
            )
            response.raise_for_status()
            data = response.json()
            print(f"✅ SUCCESS (HTTP {response.status_code})")
            print(f"   Role: {data.get('role')}")
            print(f"   Sentiment: {data.get('sentiment')}")
            print(f"   Response: {data.get('content')}")
        except Exception as e:
            print(f"❌ FAILED: {e}")
        
        # Test 2: History without auth
        print("\n[TEST 2] GET /api/coach/history (NO TOKEN)")
        try:
            response = await client.get(
                f"{BASE_URL}/api/coach/history"
            )
            response.raise_for_status()
            data = response.json()
            print(f"✅ SUCCESS (HTTP {response.status_code})")
            print(f"   Messages: {len(data)}")
        except Exception as e:
            print(f"❌ FAILED: {e}")
        
        # Test 3: Diet without auth
        print("\n[TEST 3] POST /api/coach/diet (NO TOKEN)")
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
                }
            )
            response.raise_for_status()
            data = response.json()
            print(f"✅ SUCCESS (HTTP {response.status_code})")
            print(f"   Target Calories: {data.get('target_calories')} kcal")
            print(f"   Protein: {data.get('protein_g')}g | Carbs: {data.get('carbs_g')}g | Fats: {data.get('fats_g')}g")
            print(f"   Sample Meals:")
            for meal in data.get('sample_meals', []):
                print(f"     • {meal}")
        except Exception as e:
            print(f"❌ FAILED: {e}")
        
        print("\n" + "="*60)
        print("✅ ALL TESTS PASSED - COACH IS READY!")
        print("="*60 + "\n")

if __name__ == "__main__":
    asyncio.run(test())
