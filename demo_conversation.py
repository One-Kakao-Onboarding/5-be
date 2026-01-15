#!/usr/bin/env python3
"""판교어 대화 데모"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         🗣️  판교어 대화 튜터 - 실전 데모")
print("="*70)
print("\n📌 규칙:")
print("   • AI와 최대 5번 대화")
print("   • AI가 판교어를 자연스럽게 사용")
print("   • 마지막에 사용자 이해도 평가")
print("   • (속으로 생각) 형식으로 마무리\n")
print("="*70)

# 시나리오: 사용자가 판교어를 잘 이해하는 경우
messages = [
    {"role": "assistant", "content": "안녕하세요! 금일 스탠드업 미팅 참석하실 거죠?"}
]

user_responses = [
    "네, 오늘 아침 회의 참석할게요!",
    "네, 회의 안건도 미리 확인했습니다.",
    "잘 받았습니다. 그럼 회의실에서 뵙겠습니다!",
    "알겠습니다!",
]

print(f"\n💬 [턴 1] AI: {messages[0]['content']}")

for turn_num, user_response in enumerate(user_responses, 1):
    print(f"\n👤 사용자: {user_response}")

    # 사용자 메시지 추가
    messages.append({"role": "user", "content": user_response})

    # AI 응답 요청
    try:
        response = requests.post(
            f"{API_URL}/conversation",
            json={"messages": messages},
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()

            # AI 응답 출력
            print(f"\n💬 [턴 {turn_num + 1}] AI: {data['message']}")

            # 사용된 판교어 표시
            if data.get('used_terms') and len(data['used_terms']) > 0:
                terms = [t['용어'] for t in data['used_terms']]
                print(f"   📚 사용된 판교어: {', '.join(terms)}")

            # 상태 정보
            print(f"   📊 진행: {data['turn_count']}/5 턴")

            # 마무리 확인
            if data['is_ending']:
                print("\n" + "="*70)
                print("✨ 대화 마무리!")
                print("="*70)

                if data.get('understood') is not None:
                    if data['understood']:
                        print("\n✅ 평가: 사용자가 판교어를 잘 이해했습니다!")
                        print("   👏 판교 IT 업계에서 소통하기 편하겠어요!")
                    else:
                        print("\n❌ 평가: 사용자가 판교어를 이해하지 못한 것 같습니다.")
                        print("   💡 판교어를 좀 더 학습하면 좋겠어요!")

                break

            # 메시지 추가
            messages.append({"role": "assistant", "content": data['message']})

        else:
            print(f"\n❌ 오류: {response.status_code}")
            print(response.text)
            break

    except Exception as e:
        print(f"\n❌ 예외 발생: {e}")
        break

print("\n" + "="*70)
print("데모 완료!")
print("="*70)
print("\n💡 다른 API 엔드포인트:")
print("   • POST /translate    - 일반어 → 판교어")
print("   • POST /to-normal    - 판교어 → 일반어")
print("   • POST /conversation - 대화 평가 (현재 기능)")
print("\n📚 자세한 사용법: CONVERSATION_API.md 참고")
print("="*70)
