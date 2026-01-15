#!/usr/bin/env python3
"""판교어 대화 API 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

def test_conversation():
    print("="*70)
    print("         판교어 대화 튜터 테스트")
    print("="*70)

    # 테스트 시나리오: 사용자가 판교어를 이해하는 경우
    messages = []

    # 턴 1: AI 시작
    print("\n[턴 1] AI 시작 메시지")
    messages.append({"role": "assistant", "content": "안녕하세요! 금일 미팅 준비 다 하셨어요?"})
    print(f"AI: {messages[-1]['content']}")

    # 턴 1: 사용자 응답
    user_input = "네, 오늘 회의 준비 완료했습니다!"
    messages.append({"role": "user", "content": user_input})
    print(f"사용자: {user_input}")

    # AI 응답 요청
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"\n[턴 2] AI 응답:")
        print(f"AI: {data['message']}")
        print(f"  - 턴 수: {data['turn_count']}")
        print(f"  - 마무리: {data['is_ending']}")
        if data.get('used_terms'):
            print(f"  - 사용된 판교어: {[t['용어'] for t in data['used_terms']]}")

        messages.append({"role": "assistant", "content": data['message']})

        # 계속 대화...
        if not data['is_ending']:
            # 턴 2: 사용자 응답
            user_input2 = "네, 회의 안건 지금 보내드릴게요."
            messages.append({"role": "user", "content": user_input2})
            print(f"\n사용자: {user_input2}")

            # AI 응답 요청
            response2 = requests.post(
                f"{API_URL}/conversation",
                json={"messages": messages},
                timeout=30
            )

            if response2.status_code == 200:
                data2 = response2.json()
                print(f"\n[턴 3] AI 응답:")
                print(f"AI: {data2['message']}")
                print(f"  - 턴 수: {data2['turn_count']}")
                print(f"  - 마무리: {data2['is_ending']}")
                if data2.get('understood') is not None:
                    print(f"  - 사용자 이해도: {'✅ 이해함' if data2['understood'] else '❌ 이해 못함'}")

    print("\n" + "="*70)

def test_full_conversation():
    """전체 대화 시뮬레이션"""
    print("\n" + "="*70)
    print("         전체 대화 시뮬레이션 (최대 5턴)")
    print("="*70)

    messages = [
        {"role": "assistant", "content": "안녕하세요! 금일 스탠드업 미팅 참석하실 거죠?"},
    ]

    user_responses = [
        "네, 오늘 회의 참석할게요!",
        "회의 안건도 미리 공유해 주시면 감사하겠습니다.",
        "네, 잘 받았습니다. 그럼 회의실에서 뵙겠습니다!",
        "알겠습니다!",
        "감사합니다!"
    ]

    print(f"\n[턴 1] AI: {messages[0]['content']}")

    for idx, user_response in enumerate(user_responses, 1):
        # 사용자 응답
        messages.append({"role": "user", "content": user_response})
        print(f"\n사용자: {user_response}")

        # AI 응답 요청
        response = requests.post(
            f"{API_URL}/conversation",
            json={"messages": messages},
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            print(f"\n[턴 {idx + 1}] AI: {data['message']}")
            print(f"   (턴: {data['turn_count']}, 마무리: {data['is_ending']})")

            if data.get('understood') is not None:
                print(f"   💡 평가: {'✅ 사용자가 판교어를 이해함' if data['understood'] else '❌ 사용자가 판교어를 이해하지 못함'}")

            messages.append({"role": "assistant", "content": data['message']})

            if data['is_ending']:
                print("\n✅ 대화가 마무리되었습니다!")
                break
        else:
            print(f"❌ 오류: {response.status_code}")
            break

    print("\n" + "="*70)

if __name__ == "__main__":
    try:
        print("API 서버 상태 확인...")
        health = requests.get(f"{API_URL}/health", timeout=5)
        if health.status_code == 200:
            print("✅ API 서버 정상\n")

            # 간단한 테스트
            test_conversation()

            # 전체 대화 테스트
            test_full_conversation()
        else:
            print("❌ API 서버 응답 없음")
    except Exception as e:
        print(f"❌ 오류: {e}")
        print("API 서버가 실행 중인지 확인해주세요.")
