#!/usr/bin/env python3
"""generate-choice-conversation API 응답 예시"""

import requests
import json

API_URL = "http://localhost:8000"

print("="*70)
print("📋 /generate-choice-conversation API 응답 예시")
print("="*70)

print("\n[요청 방법]")
print(f"POST {API_URL}/generate-choice-conversation")
print("Body: {}")
print()

# API 호출
response = requests.post(
    f"{API_URL}/generate-choice-conversation",
    json={},
    timeout=60
)

if response.status_code == 200:
    data = response.json()

    print("="*70)
    print("[응답 JSON]")
    print("="*70)
    print(json.dumps(data, indent=2, ensure_ascii=False))

else:
    print(f"❌ 오류: {response.status_code}")
    print(response.text)

print()
