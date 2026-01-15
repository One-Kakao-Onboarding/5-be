#!/usr/bin/env python3
"""재미있는 테스트 문장들"""

import requests
import json
import time

API_URL = "http://localhost:8000"

def test_sentence(sentence, description=""):
    print(f"\n{'='*70}")
    if description:
        print(f"📝 {description}")
    print(f"{'='*70}")
    print(f"💬 입력: {sentence}")
    print()

    try:
        response = requests.post(
            f"{API_URL}/translate",
            json={"sentence": sentence, "top_k": 5},
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            print("🔄 변환 결과:")
            print("-" * 70)
            print(data['result'])
            print("-" * 70)

            print(f"\n🔍 관련 판교어 TOP 5:")
            for i, term in enumerate(data['similar_terms'], 1):
                print(f"  {i}. {term['용어']} (유사도: {term['유사도']*100:.1f}%)")
                print(f"     └ {term['정의'][:60]}...")
        else:
            print(f"❌ 오류: {response.status_code}")

    except Exception as e:
        print(f"❌ 에러 발생: {e}")

print("=" * 70)
print("🏢 판교어 변환기 - 재미있는 테스트 🎉")
print("=" * 70)

# 테스트 문장들
test_cases = [
    ("저희 회사 13층에서 점심 드실래요?", "장소 관련"),
    ("내일 오전에 회의가 있습니다", "시간 표현"),
    ("다음 주 월요일까지 작업 완료해야 해요", "마감 표현"),
    ("나 잠깐 휴게실 가서 쉬다 올게", "휴식 공간"),
    ("이번 프로젝트 담당자가 누구예요?", "업무 관련"),
    ("전 직원 참석하는 회의 있죠?", "회의 종류"),
    ("오늘 야근해야 할 것 같아요", "근무 시간"),
]

for sentence, description in test_cases:
    test_sentence(sentence, description)
    time.sleep(0.5)  # API 호출 간격

print("\n" + "=" * 70)
print("✅ 테스트 완료!")
print("=" * 70)
print("\n💡 웹 UI에서도 테스트해보세요:")
print("   브라우저에서 index.html을 열고 위 문장들을 입력해보세요!")
