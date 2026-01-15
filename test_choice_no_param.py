#!/usr/bin/env python3
"""generate-choice-conversation API 테스트 (파라미터 없음)"""

import requests
import json

API_URL = "http://localhost:8000"

print("="*70)
print("📋 /generate-choice-conversation API 호출 (파라미터 없음)")
print("="*70)
print("\n[요청]")
print(f"URL: {API_URL}/generate-choice-conversation")
print(f"Method: POST")
print(f"Body: (없음 - 빈 객체)")

# API 호출 (파라미터 없음)
response = requests.post(
    f"{API_URL}/generate-choice-conversation",
    json={},  # 빈 객체
    timeout=60
)

print(f"\n[응답]")
print(f"Status Code: {response.status_code}")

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
    print("❓ 선택지")
    print("="*70)
    for i, choice in enumerate(data['choices'], 1):
        marker = "✅" if (i - 1) == data['correct_choice_index'] else "  "
        print(f"\n{marker} [{i}] {choice}")

    print(f"\n" + "="*70)
    print(f"✅ 정답: 선택지 {data['correct_choice_index'] + 1}")
    print("="*70)
    print(f"\n💡 설명: {data['explanation']}")

    print("\n" + "="*70)
    print("💬 대화 (선택 후)")
    print("="*70)
    for msg in data['dialogue_after']:
        print(f"{msg['speaker']}: {msg['message']}")

    print("\n" + "="*70)
    print("📚 사용된 판교어")
    print("="*70)
    if data['used_terms']:
        for term in data['used_terms']:
            print(f"• {term['용어']}: {term['정의']}")
    else:
        print("(없음)")

    print("\n" + "="*70)
    print("✅ 성공: 파라미터 없이 API 호출 완료")
    print("   시나리오가 랜덤으로 선택되었습니다.")
    print("="*70)
else:
    print(f"\n❌ 오류: {response.status_code}")
    print(response.text)

print()
