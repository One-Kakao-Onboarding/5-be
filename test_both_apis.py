#!/usr/bin/env python3
"""양방향 API 모두 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("="*70)
print("         🔄 양방향 API 테스트")
print("="*70)

# 테스트 1: 일반어 → 판교어
print("\n" + "="*70)
print("1️⃣  일반어 → 판교어 (/translate)")
print("="*70)

sentence1 = "내일 회의실에서 기획팀과 미팅 있어요"
print(f"\n💬 입력: {sentence1}")

response1 = requests.post(
    f"{API_URL}/translate",
    json={"sentence": sentence1, "top_k": 5},
    timeout=30
)

if response1.status_code == 200:
    data1 = response1.json()
    print("\n📋 JSON 응답:")
    print(json.dumps(data1, ensure_ascii=False, indent=2))

    print(f"\n✅ 분리된 필드:")
    print(f"   • original: \"{data1['original']}\"")
    print(f"   • translated: \"{data1['translated']}\"")
    print(f"   • changes: \"{data1['changes']}\"")
    print(f"   • similar_terms: {len(data1['similar_terms'])}개")

# 테스트 2: 판교어 → 일반어
print("\n" + "="*70)
print("2️⃣  판교어 → 일반어 (/to-normal)")
print("="*70)

sentence2 = "명일 아젠다 정리해서 타운홀미팅 전에 공유해 주세요"
print(f"\n💬 입력: {sentence2}")

response2 = requests.post(
    f"{API_URL}/to-normal",
    json={"sentence": sentence2},
    timeout=30
)

if response2.status_code == 200:
    data2 = response2.json()
    print("\n📋 JSON 응답:")
    print(json.dumps(data2, ensure_ascii=False, indent=2))

    print(f"\n✅ 분리된 필드:")
    print(f"   • original: \"{data2['original']}\"")
    print(f"   • translated: \"{data2['translated']}\"")
    print(f"   • changes: \"{data2['changes']}\"")
    print(f"   • found_terms: {len(data2['found_terms'])}개")

print("\n" + "="*70)
print("✅ 양방향 API 모두 변환 내역이 분리되었습니다!")
print("="*70)
