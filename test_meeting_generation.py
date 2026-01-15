#!/usr/bin/env python3
"""회의 대화 생성 API 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         📋 판교어 회의 대화 생성 테스트")
print("="*70)
print("판교어가 과하게 많이 사용된 회의 대화를 생성합니다.")
print("이 대화를 보고 유저가 회의록을 작성하고 평가할 수 있습니다.")
print("="*70)

# 3가지 시나리오 테스트
scenarios = [
    {"id": 1, "name": "신규 프로젝트 킥오프 회의"},
    {"id": 2, "name": "스프린트 리뷰 회의"},
    {"id": 3, "name": "제품 릴리즈 계획 회의"}
]

for scenario in scenarios:
    print(f"\n\n{'='*70}")
    print(f"🎯 시나리오 {scenario['id']}: {scenario['name']}")
    print("="*70)

    try:
        response = requests.post(
            f"{API_URL}/generate-meeting",
            json={
                "scenario_id": scenario['id'],
                "turn_count": 4
            },
            timeout=60
        )

        if response.status_code == 200:
            data = response.json()

            print(f"\n📌 회의 제목: {data['scenario']}")
            print(f"📝 상황: {data['context']}")
            print(f"🔢 대화 턴 수: {data['turn_count']}")
            print(f"\n{'─'*70}")
            print("💬 회의 대화:")
            print("─"*70)

            for i, msg in enumerate(data['dialogue'], 1):
                print(f"\n[{i}] {msg['speaker']}: {msg['message']}")

            print(f"\n{'─'*70}")
            print("📚 사용된 판교어:")
            print("─"*70)
            if data['used_terms']:
                for term in data['used_terms']:
                    print(f"  • {term['용어']}: {term['정의']}")
            else:
                print("  (판교어가 감지되지 않음)")

            print(f"\n{'─'*70}")
            print("🎯 회의 핵심 포인트 (회의록 평가용):")
            print("─"*70)
            if data['key_points']:
                for i, point in enumerate(data['key_points'], 1):
                    print(f"  {i}. {point}")
            else:
                print("  (핵심 포인트 없음)")

        else:
            print(f"❌ 오류: {response.status_code}")
            print(f"상세: {response.text}")

    except Exception as e:
        print(f"❌ 예외 발생: {e}")

print("\n\n" + "="*70)
print("테스트 완료!")
print("="*70)
print("\n📊 결과 요약:")
print("   • 3가지 시나리오의 회의 대화가 생성되었습니다")
print("   • 각 대화는 판교어를 과하게 사용합니다")
print("   • 핵심 포인트를 보고 유저의 회의록을 평가할 수 있습니다")
print("="*70)
