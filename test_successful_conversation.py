#!/usr/bin/env python3
"""성공적인 대화 시나리오 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         ✅ 성공적인 대화 시나리오 테스트")
print("="*70)
print("사용자가 판교어를 잘 이해하고 자연스럽게 대화하는 경우")
print("="*70)

messages = []

# 턴 1: AI 시작
print("\n💬 [턴 1] AI가 대화를 시작합니다...")
messages.append({
    "role": "assistant",
    "content": "안녕하세요! 금일 스탠드업 미팅 참석하실 거죠?"
})

# 턴 2: 사용자가 자연스럽게 이해하고 답변
user_response_1 = "네, 오늘 아침 회의 참석할게요!"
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
            print(f"   ⚠️  어색한 답변")
        else:
            print(f"   ✅ 자연스러운 대화")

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

# 턴 3: 판교어를 이해하고 일반어로 바꿔 말하기
user_response_2 = "네, 회의 안건도 미리 확인했습니다."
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
            print(f"   ⚠️  어색한 답변")
        else:
            print(f"   ✅ 자연스러운 대화")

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

# 턴 4: 자연스럽게 수용
user_response_3 = "좋아요! 그럼 회의실에서 뵙겠습니다."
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

        if data.get('is_awkward'):
            print(f"   ⚠️  어색한 답변")
        else:
            print(f"   ✅ 자연스러운 대화")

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

# 턴 5: 간단한 긍정 답변
user_response_4 = "네, 알겠습니다! 준비 잘 해올게요."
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

        if data.get('is_awkward'):
            print(f"   ⚠️  어색한 답변")
        else:
            print(f"   ✅ 자연스러운 대화")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"   📚 사용된 판교어: {', '.join(terms)}")

        if data['is_ending']:
            print("\n" + "="*70)
            print("🎉 대화 성공적으로 마무리!")
            print("="*70)
            print(f"   총 턴 수: {data['turn_count']}")
            print(f"   이해도: {'✅ 이해함' if data.get('understood') else '❌ 이해 못함'}")

            # 속마음 추출
            if '(' in data['message'] and ')' in data['message']:
                start = data['message'].find('(')
                end = data['message'].rfind(')') + 1
                inner_thought = data['message'][start:end]

                # 대화 부분
                conversation_part = data['message'][:start].strip()

                print(f"\n   💬 대화 문장:")
                print(f"   \"{conversation_part}\"")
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
print("\n📊 시나리오 요약:")
print("   1. 사용자가 판교어(스탠드업 미팅, 금일, 아젠다)를 자연스럽게 이해")
print("   2. 판교어를 일반어로 바꿔 말하기 (아젠다 → 회의 안건)")
print("   3. 5턴까지 모두 자연스럽게 진행")
print("   4. understood: true로 성공적 마무리")
print("   5. 긍정적인 속마음으로 대화 종료")
print("="*70)
