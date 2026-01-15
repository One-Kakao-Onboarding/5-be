#!/usr/bin/env python3
"""API 직접 테스트"""

import requests
import json

response = requests.post(
    "http://localhost:8000/to-normal",
    json={"sentence": "금일 아젠다 정리해 주세요"},
    timeout=30
)

print("Status:", response.status_code)
print("\nRaw Response:")
print(response.text)

print("\n" + "="*70)
data = response.json()
print("Parsed JSON:")
print(json.dumps(data, ensure_ascii=False, indent=2))
