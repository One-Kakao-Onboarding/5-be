#!/usr/bin/env python3
"""어색한 답변 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         🧪 어색한 답변 반응 테스트")
print("="*70)

# 시나리오: 사용자가 판교어를 이해하지 못해서 어색한 답변
messages = []

# 턴 1: AI 시작
print("\n💬 [턴 1] AI가 대화를 시작합니다...")
messages.append({
    "role": "assistant",
    "content": "안녕하세요! 금일 스탠드업 미팅 참석하실 거죠?"
})

# 턴 2: 사용자가 어색한 답변 (판교어 이해 못함)
user_response_1 = "네, 무슨 미팅이요? 서서 하는 미팅인가요?"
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
            print(f"   ⚠️  어색한 답변 감지! AI가 불편한 내색을 냈습니다.")
        else:
            print(f"   ✅ 자연스러운 대화")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"   📚 사용된 판교어: {', '.join(terms)}")

        messages.append({"role": "assistant", "content": data['message']})
    else:
        print(f"❌ 오류: {response.status_code}")
        print(response.text)
        exit(1)

except Exception as e:
    print(f"❌ 예외: {e}")
    exit(1)

# 턴 3: 사용자가 또 어색한 답변
user_response_2 = "아 그거요? 잘 모르겠는데요. 언제 하는 건가요?"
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
            print(f"   ⚠️  어색한 답변 감지! AI가 불편한 내색을 냈습니다.")
        else:
            print(f"   ✅ 자연스러운 대화")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"   📚 사용된 판교어: {', '.join(terms)}")

        messages.append({"role": "assistant", "content": data['message']})
    else:
        print(f"❌ 오류: {response.status_code}")
        print(response.text)
        exit(1)

except Exception as e:
    print(f"❌ 예외: {e}")
    exit(1)

# 턴 4: 사용자가 자연스러운 답변
user_response_3 = "아, 매일 하는 그 짧은 회의요! 네 참석할게요."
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
            print(f"   ⚠️  어색한 답변 감지! AI가 불편한 내색을 냈습니다.")
        else:
            print(f"   ✅ 자연스러운 대화")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"   📚 사용된 판교어: {', '.join(terms)}")

        messages.append({"role": "assistant", "content": data['message']})
    else:
        print(f"❌ 오류: {response.status_code}")
        print(response.text)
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
        print(f"\n💬 [턴 5] AI: {data['message']}")
        print(f"   📊 진행: {data['turn_count']}/5 턴")

        if data.get('is_awkward'):
            print(f"   ⚠️  어색한 답변 감지! AI가 불편한 내색을 냈습니다.")

        if data.get('used_terms'):
            terms = [t['용어'] for t in data['used_terms']]
            print(f"   📚 사용된 판교어: {', '.join(terms)}")

        if data['is_ending']:
            print("\n" + "="*70)
            print("✨ 대화 마무리!")
            print("="*70)

            if data.get('understood') is not None:
                if data['understood']:
                    print("✅ 최종 평가: 사용자가 판교어를 이해했습니다.")
                else:
                    print("❌ 최종 평가: 사용자가 판교어를 이해하지 못했습니다.")
    else:
        print(f"❌ 오류: {response.status_code}")
        print(response.text)

except Exception as e:
    print(f"❌ 예외: {e}")

print("\n" + "="*70)
print("테스트 완료!")
print("="*70)
print("\n💡 결과 요약:")
print("   • AI가 사용자의 어색한 답변을 감지했는지 확인")
print("   • is_awkward 필드로 실시간 피드백 제공")
print("   • 마지막에 전체적인 이해도(understood) 평가")
print("="*70)
