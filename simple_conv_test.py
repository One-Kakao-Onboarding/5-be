#!/usr/bin/env python3
"""간단한 대화 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

# 간단한 대화 테스트
messages = [
    {"role": "assistant", "content": "안녕하세요! 금일 미팅 준비 다 하셨어요?"},
    {"role": "user", "content": "네, 오늘 회의 준비 완료했습니다!"}
]

print("요청 메시지:")
print(json.dumps(messages, ensure_ascii=False, indent=2))
print("\n" + "="*70)

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages},
        timeout=60
    )

    print(f"Status Code: {response.status_code}")
    print(f"Response:")

    if response.status_code == 200:
        data = response.json()
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(f"Error: {response.text}")

except Exception as e:
    print(f"Exception: {e}")
