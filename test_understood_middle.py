#!/usr/bin/env python3
"""대화 중간에도 understood 필드가 나오는지 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("="*70)
print("대화 중간 understood 필드 테스트")
print("="*70)

messages = []

# 턴 1: AI 시작
print("\n[턴 1] AI가 대화 시작...")
response = requests.post(
    f"{API_URL}/conversation",
    json={"messages": [], "scenario_id": 1},
    timeout=30
)

if response.status_code == 200:
    data = response.json()
    print(f"AI: {data['message']}")
    print(f"is_ending: {data['is_ending']}")
    print(f"understood: {data.get('understood')}")
    messages.append({"role": "assistant", "content": data['message']})
else:
    print(f"오류: {response.status_code}")
    exit(1)

# 턴 2: 사용자 자연스러운 답변
print("\n" + "="*70)
print("[턴 2] 사용자: 자연스러운 답변")
print("="*70)
user_msg = "네, 알고 있어요!"
print(f"사용자: {user_msg}")
messages.append({"role": "user", "content": user_msg})

response = requests.post(
    f"{API_URL}/conversation",
    json={"messages": messages},
    timeout=30
)

if response.status_code == 200:
    data = response.json()
    print(f"\nAI: {data['message']}")
    print(f"is_ending: {data['is_ending']}")
    print(f"understood: {data.get('understood')}")
    print(f"is_awkward: {data.get('is_awkward')}")

    if data.get('understood') is None:
        print("✅ understood가 None (자연스러운 대화 중)")
    elif data.get('understood') is False:
        print("⚠️ understood가 False (어색한 답변 감지)")

    messages.append({"role": "assistant", "content": data['message']})
else:
    print(f"오류: {response.status_code}")
    exit(1)

# 턴 3: 사용자 어색한 답변
print("\n" + "="*70)
print("[턴 3] 사용자: 어색한 답변 (판교어 이해 못함)")
print("="*70)
user_msg = "네, 집에서 생각해볼게요. 가방 챙기는 것도 있고요."
print(f"사용자: {user_msg}")
messages.append({"role": "user", "content": user_msg})

response = requests.post(
    f"{API_URL}/conversation",
    json={"messages": messages},
    timeout=30
)

if response.status_code == 200:
    data = response.json()
    print(f"\nAI: {data['message']}")
    print(f"is_ending: {data['is_ending']}")
    print(f"understood: {data.get('understood')}")
    print(f"is_awkward: {data.get('is_awkward')}")

    if data.get('understood') is False:
        print("✅ understood가 False로 정상 반환됨! (대화 중간에도 감지)")
    elif data.get('understood') is None:
        print("❌ understood가 None (어색한 답변인데 감지 못함)")

    messages.append({"role": "assistant", "content": data['message']})
else:
    print(f"오류: {response.status_code}")
    exit(1)

print("\n" + "="*70)
print("테스트 완료!")
print("="*70)
print("\n결과:")
print("• 대화 중간(is_ending=false)에도 understood 필드가 나와야 함")
print("• 자연스러운 답변: understood = None")
print("• 어색한 답변: understood = False")
print("="*70)
