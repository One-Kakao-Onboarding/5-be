#!/usr/bin/env python3
"""당신만의 API 테스트 스크립트"""

import requests

# 여기에 테스트할 문장을 입력하세요!
my_sentence = "내일 회의 있어요"

print(f"🔄 '{my_sentence}' 변환 중...\n")

response = requests.post(
    "http://localhost:8000/translate",
    json={
        "sentence": my_sentence,
        "top_k": 5
    }
)

if response.status_code == 200:
    data = response.json()

    print("="*70)
    print(f"💬 입력: {data['original']}")
    print("="*70)
    print()
    print("✨ 변환 결과:")
    print(data['result'])
    print()
    print("📌 관련 판교어:")
    for i, term in enumerate(data['similar_terms'], 1):
        print(f"  {i}. {term['용어']} ({term['유사도']*100:.1f}%)")
    print("="*70)
else:
    print(f"❌ 오류: {response.status_code}")

print("\n💡 팁: 이 파일(my_test.py)을 열어서 my_sentence 값을 바꿔서 테스트하세요!")
