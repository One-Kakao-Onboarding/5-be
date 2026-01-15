#!/usr/bin/env python3
"""scenario_id 기능 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         🎬 Scenario ID 기능 테스트")
print("="*70)

# 테스트 1: scenario_id 없음 (기본 동작)
print("\n\n【 테스트 1 】scenario_id 없음 (기본 AI 생성)")
print("-"*70)

messages = [
    {"role": "assistant", "content": "안녕하세요!"}
]

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages},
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

# 테스트 2: scenario_id = 0 (기본 동작)
print("\n\n【 테스트 2 】scenario_id = 0 (기본 AI 생성)")
print("-"*70)

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages, "scenario_id": 0},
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

# 테스트 3: scenario_id = 1 (정해진 문장 1)
print("\n\n【 테스트 3 】scenario_id = 1 (정해진 문장)")
print("-"*70)
print("예상 응답: 저기 혹시 카카오 아지트가 어느 쪽인지 아시나요?")

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages, "scenario_id": 1},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        expected = "저기 혹시 카카오 아지트가 어느 쪽인지 아시나요?"

        print(f"\n✅ 성공!")
        print(f"AI 응답: {data['message']}")
        print(f"턴 수: {data['turn_count']}")

        if data['message'] == expected:
            print(f"✅ 정확한 문장 반환!")
        else:
            print(f"⚠️  예상과 다른 응답")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"📚 사용된 판교어: {', '.join(terms)}")

    else:
        print(f"❌ 실패: {response.status_code}")
        print(response.text)
except Exception as e:
    print(f"❌ 예외: {e}")

# 테스트 4: scenario_id = 2 (정해진 문장 2)
print("\n\n【 테스트 4 】scenario_id = 2 (정해진 문장)")
print("-"*70)
print("예상 응답: 리아님, 다음주 아젠다 정리해서 미팅 전에 공유 가능할까요?")

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages, "scenario_id": 2},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        expected = "리아님, 다음주 아젠다 정리해서 미팅 전에 공유 가능할까요?"

        print(f"\n✅ 성공!")
        print(f"AI 응답: {data['message']}")
        print(f"턴 수: {data['turn_count']}")

        if data['message'] == expected:
            print(f"✅ 정확한 문장 반환!")
        else:
            print(f"⚠️  예상과 다른 응답")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"📚 사용된 판교어: {', '.join(terms)}")

    else:
        print(f"❌ 실패: {response.status_code}")
        print(response.text)
except Exception as e:
    print(f"❌ 예외: {e}")

# 테스트 5: scenario_id = 99 (정의되지 않은 번호 - 기본 동작)
print("\n\n【 테스트 5 】scenario_id = 99 (정의되지 않은 번호, 기본 동작)")
print("-"*70)

try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages, "scenario_id": 99},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"✅ 성공! (기본 AI 생성으로 동작)")
        print(f"AI 응답: {data['message']}")
        print(f"턴 수: {data['turn_count']}")
    else:
        print(f"❌ 실패: {response.status_code}")
        print(response.text)
except Exception as e:
    print(f"❌ 예외: {e}")

# 테스트 6: 전체 대화 흐름 (scenario_id = 1로 시작)
print("\n\n【 테스트 6 】전체 대화 흐름 (scenario_id 사용)")
print("-"*70)

conversation = []

# 턴 1: scenario_id = 1
print("\n💬 [턴 1] scenario_id = 1")
try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": conversation, "scenario_id": 1},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"AI: {data['message']}")
        conversation.append({"role": "assistant", "content": data['message']})
    else:
        print(f"❌ 오류: {response.status_code}")
except Exception as e:
    print(f"❌ 예외: {e}")

# 사용자 응답
user_msg = "아, 저기 13층 옆에 있는 곳 말씀하시는 거죠?"
print(f"\n👤 [사용자]: {user_msg}")
conversation.append({"role": "user", "content": user_msg})

# 턴 2: scenario_id 없음 (AI 자동 생성)
print("\n💬 [턴 2] scenario_id 없음 (AI 자동 생성)")
try:
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": conversation},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"AI: {data['message']}")
        print(f"턴 수: {data['turn_count']}")

        if data.get('is_awkward'):
            print("⚠️  어색한 답변")
        else:
            print("✅ 자연스러운 대화")
    else:
        print(f"❌ 오류: {response.status_code}")
except Exception as e:
    print(f"❌ 예외: {e}")

print("\n" + "="*70)
print("테스트 완료!")
print("="*70)
print("\n📊 요약:")
print("   • scenario_id 없음/0: AI가 자동으로 대화 생성")
print("   • scenario_id = 1: '저기 혹시 카카오 아지트가...'")
print("   • scenario_id = 2: '리아님, 다음주 아젠다 정리해서...'")
print("   • 다른 숫자: AI가 자동으로 대화 생성")
print("="*70)
