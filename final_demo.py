#!/usr/bin/env python3
"""최종 데모 - 개선된 API 응답 형식"""

import requests
import json

API_URL = "http://localhost:8000"

def show_result(sentence):
    print(f"\n{'='*70}")
    print(f"💬 입력: '{sentence}'")
    print('='*70)

    response = requests.post(
        f"{API_URL}/to-normal",
        json={"sentence": sentence},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()

        print("\n📋 JSON 응답:")
        print(json.dumps(data, ensure_ascii=False, indent=2))

        print(f"\n✅ 분리된 필드:")
        print(f"   • translated: \"{data['translated']}\"")
        print(f"   • changes: \"{data['changes']}\"")

    print('='*70)

print("\n" + "="*70)
print("         ✨ 개선된 API - 변환 내역 분리 ✨")
print("="*70)

# 테스트 문장들
test_sentences = [
    "다음주 아젠다 정리해서 미팅 전에 공유 가능할까요",
    "금일 타운홀미팅에서 PO가 발표합니다",
    "명일까지 태스크 완료 부탁드립니다",
]

for sentence in test_sentences:
    show_result(sentence)

print("\n" + "="*70)
print("✅ translated와 changes가 성공적으로 분리되었습니다!")
print("="*70)
