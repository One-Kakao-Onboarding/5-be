#!/usr/bin/env python3
"""AI가 질문 형태로 대화를 이끄는지 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         ❓ AI 질문 형태 대화 테스트")
print("="*70)
print("AI가 질문을 계속 던져서 사용자가 답변할 수 있는지 확인합니다.")
print("="*70)

messages = []

# 턴 1: AI 시작 (scenario_id = 1)
print("\n💬 [턴 1] AI가 대화를 시작합니다...")
try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": [], "scenario_id": 1},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"AI: {data['message']}")
        messages.append({"role": "assistant", "content": data['message']})

        # 질문 형태인지 확인
        if '?' in data['message'] or '요?' in data['message'] or '나요?' in data['message']:
            print("   ✅ 질문 형태 포함!")
        else:
            print("   ⚠️  질문 형태 없음")
    else:
        print(f"❌ 오류: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"❌ 예외: {e}")
    exit(1)

# 턴 2: 사용자 답변
user_response_1 = "네, 알고 있어요!"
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

        # 질문 형태인지 확인
        if '?' in data['message'] or '요?' in data['message'] or '나요?' in data['message'] or '까요?' in data['message']:
            print("   ✅ 질문 형태 포함!")
        else:
            print("   ⚠️  질문 형태 없음")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"   📚 사용된 판교어: {', '.join(terms)}")

        messages.append({"role": "assistant", "content": data['message']})
    else:
        print(f"❌ 오류: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"❌ 예외: {e}")
    exit(1)

# 턴 3: 사용자 답변
user_response_2 = "네, 준비 다 했습니다."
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

        # 질문 형태인지 확인
        if '?' in data['message'] or '요?' in data['message'] or '나요?' in data['message'] or '까요?' in data['message']:
            print("   ✅ 질문 형태 포함!")
        else:
            print("   ⚠️  질문 형태 없음")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"   📚 사용된 판교어: {', '.join(terms)}")

        messages.append({"role": "assistant", "content": data['message']})
    else:
        print(f"❌ 오류: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"❌ 예외: {e}")
    exit(1)

# 턴 4: 사용자 답변
user_response_3 = "네, 그렇게 하겠습니다."
print(f"\n👤 [사용자 3] {user_response_3}")
messages.append({"role": "user", "content": user_response_3})

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"\n💬 [턴 4] AI: {data['message']}")
        print(f"   📊 진행: {data['turn_count']}/5 턴")

        # 질문 형태인지 확인
        if '?' in data['message'] or '요?' in data['message'] or '나요?' in data['message'] or '까요?' in data['message']:
            print("   ✅ 질문 형태 포함!")
        else:
            print("   ⚠️  질문 형태 없음")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"   📚 사용된 판교어: {', '.join(terms)}")

        messages.append({"role": "assistant", "content": data['message']})
    else:
        print(f"❌ 오류: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"❌ 예외: {e}")
    exit(1)

# 턴 5: 마무리
user_response_4 = "네, 알겠습니다!"
print(f"\n👤 [사용자 4] {user_response_4}")
messages.append({"role": "user", "content": user_response_4})

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"\n💬 [턴 5 - 마무리] AI: {data['message']}")
        print(f"   📊 진행: {data['turn_count']}/5 턴")

        if data['is_ending']:
            print("\n" + "="*70)
            print("🎉 대화 마무리!")
            print("="*70)
            print(f"   이해도: {'✅ 이해함' if data.get('understood') else '❌ 이해 못함'}")

            # 속마음 추출
            if '(' in data['message'] and ')' in data['message']:
                start = data['message'].find('(')
                end = data['message'].rfind(')') + 1
                inner_thought = data['message'][start:end]
                print(f"\n   💭 AI의 속마음:")
                print(f"   {inner_thought}")
    else:
        print(f"❌ 오류: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"❌ 예외: {e}")
    exit(1)

print("\n" + "="*70)
print("테스트 완료!")
print("="*70)
print("\n📊 결과 요약:")
print("   • AI가 매 턴마다 질문 형태로 대화를 이끌었는지 확인")
print("   • 사용자가 답변하기 쉬운 질문을 던졌는지 확인")
print("   • 판교어를 포함하면서도 자연스럽게 대화했는지 확인")
print("="*70)
