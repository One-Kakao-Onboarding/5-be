#!/usr/bin/env python3
"""조기 종료 테스트 - 대화가 너무 어색하면 5턴 전에 종료"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         🛑 조기 종료 테스트")
print("="*70)
print("사용자가 판교어를 전혀 이해하지 못해서 매우 어색한 답변을 할 때")
print("5턴을 기다리지 않고 바로 대화를 종료하는지 테스트합니다.")
print("="*70)

messages = []

# 턴 1: AI 시작
print("\n💬 [턴 1] AI가 대화를 시작합니다...")
messages.append({
    "role": "assistant",
    "content": "안녕하세요! 금일 스탠드업 미팅에서 어제 액션아이템 진행 상황 공유 부탁드려요."
})

# 턴 2: 사용자가 매우 어색한 답변 (판교어 완전 무시)
user_response_1 = "네? 무슨 말씀이세요? 저는 오늘 점심 뭐 먹을지 고민 중인데요."
print(f"\n👤 [사용자 1] {user_response_1}")
messages.append({"role": "user", "content": user_response_1})

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"\n💬 [턴 2] AI: {data['message']}")
        print(f"   📊 진행: {data['turn_count']}/5 턴")

        if data.get('is_awkward'):
            print(f"   ⚠️  어색한 답변 감지!")

        if data.get('is_ending'):
            print("\n" + "="*70)
            print("🛑 조기 종료 발생!")
            print("="*70)
            print(f"   턴 수: {data['turn_count']}")
            print(f"   이해도: {'이해함' if data.get('understood') else '이해 못함'}")

            if '(' in data['message'] and ')' in data['message']:
                # 속마음 추출
                start = data['message'].find('(')
                end = data['message'].rfind(')') + 1
                inner_thought = data['message'][start:end]
                print(f"\n   💭 AI의 속마음:")
                print(f"   {inner_thought}")

            print("\n✅ 테스트 성공: 매우 어색한 답변 후 바로 종료됨!")
            exit(0)

        messages.append({"role": "assistant", "content": data['message']})
    else:
        print(f"❌ 오류: {response.status_code}")
        print(response.text)
        exit(1)

except Exception as e:
    print(f"❌ 예외: {e}")
    exit(1)

# 턴 3: 더 어색한 답변
user_response_2 = "아 그거요? 저는 오늘 날씨가 좋네요. 산책하러 가고 싶어요."
print(f"\n👤 [사용자 2] {user_response_2}")
messages.append({"role": "user", "content": user_response_2})

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"\n💬 [턴 3] AI: {data['message']}")
        print(f"   📊 진행: {data['turn_count']}/5 턴")

        if data.get('is_awkward'):
            print(f"   ⚠️  어색한 답변 감지!")

        if data.get('is_ending'):
            print("\n" + "="*70)
            print("🛑 조기 종료 발생!")
            print("="*70)
            print(f"   턴 수: {data['turn_count']}")
            print(f"   이해도: {'이해함' if data.get('understood') else '이해 못함'}")

            if '(' in data['message'] and ')' in data['message']:
                # 속마음 추출
                start = data['message'].find('(')
                end = data['message'].rfind(')') + 1
                inner_thought = data['message'][start:end]
                print(f"\n   💭 AI의 속마음:")
                print(f"   {inner_thought}")

            print("\n✅ 테스트 성공: 연속 어색한 답변 후 조기 종료됨!")
            exit(0)

        messages.append({"role": "assistant", "content": data['message']})
    else:
        print(f"❌ 오류: {response.status_code}")
        print(response.text)
        exit(1)

except Exception as e:
    print(f"❌ 예외: {e}")
    exit(1)

print("\n❌ 테스트 실패: 조기 종료가 발생하지 않았습니다.")
print("   대화가 3턴까지 진행되었지만 종료되지 않았습니다.")
