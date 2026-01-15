#!/usr/bin/env python3
"""새로운 응답 형식 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

# 테스트 문장
sentence = "금일 아젠다 정리해서 타운홀미팅 전에 공유해 주세요"

print(f"🔄 테스트 중: '{sentence}'\n")

response = requests.post(
    f"{API_URL}/to-normal",
    json={"sentence": sentence},
    timeout=30
)

if response.status_code == 200:
    data = response.json()

    print("="*70)
    print("📋 새로운 JSON 응답 형식:")
    print("="*70)
    print(json.dumps(data, ensure_ascii=False, indent=2))
    print("="*70)

    print("\n" + "="*70)
    print("📝 분리된 필드 확인:")
    print("="*70)
    print(f"\n💬 원문 (original):")
    print(f"   {data['original']}")

    print(f"\n✨ 변환된 문장 (translated):")
    print(f"   {data['translated']}")

    print(f"\n🔄 변환 내역 (changes):")
    print(f"   {data['changes']}")

    print(f"\n📌 발견된 판교어 (found_terms): {len(data['found_terms'])}개")
    for term in data['found_terms']:
        print(f"   • {term['용어']}")

    print("\n" + "="*70)
    print("✅ 변환된 문장과 변환 내역이 성공적으로 분리되었습니다!")
    print("="*70)

else:
    print(f"❌ 오류: {response.status_code}")
    print(response.text)
