#!/usr/bin/env python3
"""generate-choice-conversation API 호출 예시"""

import requests
import json

API_URL = "http://localhost:8000"

# 요청 데이터
request_data = {
    "scenario_id": 1  # 1: 업무 요청, 2: 프로젝트 진행, 3: 팀 협업
}

print("="*70)
print("📋 /generate-choice-conversation API 호출")
print("="*70)
print("\n[요청]")
print(f"URL: {API_URL}/generate-choice-conversation")
print(f"Method: POST")
print(f"Body:")
print(json.dumps(request_data, indent=2, ensure_ascii=False))

# API 호출
response = requests.post(
    f"{API_URL}/generate-choice-conversation",
    json=request_data,
    timeout=60
)

print(f"\n[응답]")
print(f"Status Code: {response.status_code}")
print(f"\nResponse Body:")

if response.status_code == 200:
    data = response.json()

    print("\n" + "="*70)
    print("📝 상황")
    print("="*70)
    print(data['context'])

    print("\n" + "="*70)
    print("💬 대화 (선택 전)")
    print("="*70)
    for i, msg in enumerate(data['dialogue_before'], 1):
        print(f"\n[{i}] {msg['speaker']}: {msg['message']}")

    print("\n" + "="*70)
    print("❓ 선택지 (어떻게 응답하시겠습니까?)")
    print("="*70)
    for i, choice in enumerate(data['choices'], 1):
        marker = "✅ 정답" if (i - 1) == data['correct_choice_index'] else "       "
        print(f"\n{marker} [{i}] {choice}")

    print("\n" + "="*70)
    print(f"💡 정답: 선택지 {data['correct_choice_index'] + 1}")
    print("="*70)
    print(f"\n설명: {data['explanation']}")

    print("\n" + "="*70)
    print("💬 대화 (선택 후 - 정답을 선택했을 때)")
    print("="*70)
    for i, msg in enumerate(data['dialogue_after'], 1):
        print(f"\n[{i}] {msg['speaker']}: {msg['message']}")

    print("\n" + "="*70)
    print("📚 사용된 판교어")
    print("="*70)
    if data['used_terms']:
        for term in data['used_terms']:
            print(f"\n• {term['용어']}: {term['정의']}")
    else:
        print("(판교어 없음)")

    print("\n" + "="*70)
    print("📋 전체 응답 JSON")
    print("="*70)
    print(json.dumps(data, indent=2, ensure_ascii=False))
else:
    print(response.text)

print("\n" + "="*70)
