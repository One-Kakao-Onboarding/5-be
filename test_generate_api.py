#!/usr/bin/env python3
"""generate-meeting API 호출 예시"""

import requests
import json

API_URL = "http://localhost:8000"

# 요청 데이터
request_data = {
    "scenario_id": 1,  # 1: 신규 프로젝트, 2: 스프린트 리뷰, 3: 릴리즈 계획
    "turn_count": 4    # 3~6 사이
}

print("="*70)
print("📋 /generate-meeting API 호출")
print("="*70)
print("\n[요청]")
print(f"URL: {API_URL}/generate-meeting")
print(f"Method: POST")
print(f"Body:")
print(json.dumps(request_data, indent=2, ensure_ascii=False))

# API 호출
response = requests.post(
    f"{API_URL}/generate-meeting",
    json=request_data,
    timeout=60
)

print(f"\n[응답]")
print(f"Status Code: {response.status_code}")
print(f"\nResponse Body:")

if response.status_code == 200:
    data = response.json()
    print(json.dumps(data, indent=2, ensure_ascii=False))
else:
    print(response.text)

print("\n" + "="*70)
