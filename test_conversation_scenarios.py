#!/usr/bin/env python3
"""대화 API 다양한 시나리오 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         📋 대화 API 시나리오 테스트")
print("="*70)

# 시나리오 1: 빈 배열로 시작 (AI가 첫 대화 생성)
print("\n\n【 시나리오 1 】빈 배열로 시작 - AI가 첫 대화 생성")
print("-"*70)
try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": []},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"✅ 성공!")
        print(f"AI 첫 메시지: {data['message']}")
        print(f"턴 수: {data['turn_count']}")
    else:
        print(f"❌ 실패: {response.status_code}")
        print(response.text)
except Exception as e:
    print(f"❌ 예외: {e}")

# 시나리오 2: AI 메시지로 시작
print("\n\n【 시나리오 2 】AI 메시지로 시작")
print("-"*70)
try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={
            "messages": [
                {"role": "assistant", "content": "안녕하세요! 금일 회의 준비 완료하셨나요?"}
            ]
        },
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"✅ 성공!")
        print(f"AI 응답: {data['message']}")
        print(f"턴 수: {data['turn_count']}")
    else:
        print(f"❌ 실패: {response.status_code}")
        print(response.text)
except Exception as e:
    print(f"❌ 예외: {e}")

# 시나리오 3: AI → User → AI 정상 흐름
print("\n\n【 시나리오 3 】정상 대화 흐름 (AI → User → AI)")
print("-"*70)
try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={
            "messages": [
                {"role": "assistant", "content": "안녕하세요! 금일 스탠드업 미팅 참석하실 거죠?"},
                {"role": "user", "content": "네, 오늘 아침 회의 참석할게요!"}
            ]
        },
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"✅ 성공!")
        print(f"AI 응답: {data['message']}")
        print(f"턴 수: {data['turn_count']}")
        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"사용된 판교어: {', '.join(terms)}")
    else:
        print(f"❌ 실패: {response.status_code}")
        print(response.text)
except Exception as e:
    print(f"❌ 예외: {e}")

# 시나리오 4: 사용자가 판교어를 이해 못하는 경우
print("\n\n【 시나리오 4 】사용자가 판교어를 이해 못하는 경우 (5턴)")
print("-"*70)

messages = [
    {"role": "assistant", "content": "안녕하세요! 금일 스탠드업 미팅 참석하실 거죠?"}
]

# 사용자가 이해 못한 것처럼 엉뚱한 답변
user_responses = [
    "네, 무슨 미팅이요?",
    "아 그거요? 잘 모르겠는데요.",
    "무슨 말인지 잘 이해가 안 가네요.",
    "음... 네?"
]

for i, user_response in enumerate(user_responses, 1):
    print(f"\n👤 사용자 [{i}]: {user_response}")
    messages.append({"role": "user", "content": user_response})

    try:
        response = requests.post(
            f"{API_URL}/conversation",
            json={"messages": messages},
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            print(f"💬 AI [{i+1}]: {data['message']}")

            if data.get('used_terms'):
                terms = [t['용어'] for t in data['used_terms']]
                print(f"   📚 판교어: {', '.join(terms)}")

            print(f"   📊 진행: {data['turn_count']}/5 턴")

            messages.append({"role": "assistant", "content": data['message']})

            if data['is_ending']:
                print("\n" + "="*70)
                print("✨ 대화 마무리!")
                print("="*70)
                if data.get('understood') is not None:
                    if data['understood']:
                        print("✅ 평가: 사용자가 판교어를 이해했습니다.")
                    else:
                        print("❌ 평가: 사용자가 판교어를 이해하지 못했습니다.")
                break
        else:
            print(f"❌ 오류: {response.status_code}")
            print(response.text)
            break

    except Exception as e:
        print(f"❌ 예외: {e}")
        break

print("\n" + "="*70)
print("테스트 완료!")
print("="*70)
