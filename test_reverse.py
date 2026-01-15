#!/usr/bin/env python3
"""판교어 → 일반어 역변환 테스트"""

import requests

API_URL = "http://localhost:8000"

def test_to_normal(sentence):
    print(f"\n{'🔵'*35}")
    print(f"💬 입력 (판교어): '{sentence}'")
    print('─' * 70)

    response = requests.post(
        f"{API_URL}/to-normal",
        json={"sentence": sentence},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()

        print(f"\n✨ 일반어 변환:")
        print(data['translated'])

        if data['found_terms']:
            print(f"\n📌 발견된 판교어: {len(data['found_terms'])}개")
            for term in data['found_terms']:
                print(f"   • {term['용어']}")
        else:
            print(f"\n📌 {data['message']}")

    else:
        print(f"❌ 오류: {response.status_code}")

    print('─' * 70)

print("\n" + "="*70)
print("         🔄 판교어 → 일반어 변환 테스트")
print("="*70)

# 테스트 문장들 (판교어 포함)
pangyo_sentences = [
    "금일 아젠다 정리해서 타운홀미팅 전에 공유해 주세요",
    "명일 컨콜 있으니 양지 부탁드립니다",
    "금주까지 태스크 완료하고 PO에게 리포트 부탁합니다",
    "익일까지 백로그 정리해서 공유 가능할까요",
    "저 13층에서 점심 먹고 티클리닉 가려고요",
    "차주 스탠드업 미팅에서 액션아이템 공유할게요",
]

for sentence in pangyo_sentences:
    test_to_normal(sentence)

print("\n" + "="*70)
print("              ✨ 테스트 완료! ✨")
print("="*70)
print("\n💡 이제 판교어를 일반어로 변환할 수 있어요!")
print("   사용법: ./to_normal.sh \"판교어 문장\"\n")
