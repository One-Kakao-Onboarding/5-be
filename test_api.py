#!/usr/bin/env python3
"""API 테스트 스크립트"""

import requests
import json

API_URL = "http://localhost:8000"

def test_translate(sentence):
    print(f"\n{'='*60}")
    print(f"입력: {sentence}")
    print('='*60)

    response = requests.post(
        f"{API_URL}/translate",
        json={"sentence": sentence, "top_k": 5}
    )

    if response.status_code == 200:
        data = response.json()
        print(f"\n{data['result']}")
        print(f"\n상위 5개 유사 용어:")
        for i, term in enumerate(data['similar_terms'], 1):
            print(f"{i}. {term['용어']} (유사도: {term['유사도']:.3f})")
            print(f"   {term['정의'][:60]}...")
    else:
        print(f"오류: {response.status_code}")
        print(response.text)

# 테스트 문장들
test_sentences = [
    "내일 회의실에서 미팅이 있습니다",
    "나 휴게실에서 좀 쉬다 올게",
    "다음 주에 회사 전체 회의가 있어요",
]

print("=" * 60)
print("API 테스트 시작")
print("=" * 60)

for sentence in test_sentences:
    test_translate(sentence)

print(f"\n{'='*60}")
print("테스트 완료!")
print("=" * 60)
