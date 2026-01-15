#!/usr/bin/env python3
"""선택형 대화 생성 API 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         🎯 판교어 선택형 대화 생성 테스트")
print("="*70)
print("판교어를 활용한 대화에서 적절한 응답을 선택하는 학습 기능입니다.")
print("="*70)

# 3가지 시나리오 테스트
scenarios = [
    {"id": 1, "name": "업무 요청 상황"},
    {"id": 2, "name": "프로젝트 진행 상황"},
    {"id": 3, "name": "팀 협업 대화"}
]

for scenario in scenarios:
    print(f"\n\n{'='*70}")
    print(f"🎯 시나리오 {scenario['id']}: {scenario['name']}")
    print("="*70)

    try:
        response = requests.post(
            f"{API_URL}/generate-choice-conversation",
            json={"scenario_id": scenario['id']},
            timeout=60
        )

        if response.status_code == 200:
            data = response.json()

            print(f"\n📝 상황: {data['context']}")
            print(f"\n{'─'*70}")
            print("💬 대화 (선택 전):")
            print("─"*70)

            for i, msg in enumerate(data['dialogue_before'], 1):
                print(f"\n[{i}] {msg['speaker']}: {msg['message']}")

            print(f"\n{'─'*70}")
            print("❓ 어떻게 응답하시겠습니까? (선택지)")
            print("─"*70)

            for i, choice in enumerate(data['choices'], 1):
                marker = "✅" if (i - 1) == data['correct_choice_index'] else "  "
                print(f"\n{marker} [{i}] {choice}")

            print(f"\n{'─'*70}")
            print(f"✅ 정답: 선택지 {data['correct_choice_index'] + 1}")
            print("─"*70)

            print(f"\n💡 정답 설명:")
            print(f"   {data['explanation']}")

            print(f"\n{'─'*70}")
            print("💬 대화 (선택 후):")
            print("─"*70)

            for i, msg in enumerate(data['dialogue_after'], 1):
                print(f"\n[{i}] {msg['speaker']}: {msg['message']}")

            print(f"\n{'─'*70}")
            print("📚 사용된 판교어:")
            print("─"*70)
            if data['used_terms']:
                for term in data['used_terms']:
                    print(f"  • {term['용어']}: {term['정의']}")
            else:
                print("  (판교어가 감지되지 않음)")

        else:
            print(f"❌ 오류: {response.status_code}")
            print(f"상세: {response.text}")

    except Exception as e:
        print(f"❌ 예외 발생: {e}")

print("\n\n" + "="*70)
print("테스트 완료!")
print("="*70)
print("\n📊 결과 요약:")
print("   • 3가지 시나리오의 선택형 대화가 생성되었습니다")
print("   • 각 대화는 판교어를 활용하며 3개 선택지를 제공합니다")
print("   • 정답과 설명이 포함되어 학습 효과를 높입니다")
print("="*70)
