#!/usr/bin/env python3
"""데모 테스트 - 재미있는 문장들"""

import requests
import time

API_URL = "http://localhost:8000"

def show_result(sentence):
    print(f"\n{'🔵'*35}")
    print(f"💬 입력: '{sentence}'")
    print('─' * 70)

    response = requests.post(
        f"{API_URL}/translate",
        json={"sentence": sentence, "top_k": 3},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()

        # 결과만 깔끔하게 출력
        result_lines = data['result'].split('\n')
        for line in result_lines:
            if line.strip():
                print(f"  {line}")

        print('\n  📌 관련 판교어:')
        for i, term in enumerate(data['similar_terms'][:3], 1):
            print(f"     {i}. {term['용어']} ({term['유사도']*100:.0f}%)")

    print('─' * 70)
    time.sleep(1)

print("\n" + "="*70)
print("         🏢 판교어 변환기 - 라이브 데모 🎯")
print("="*70)

# 실전 문장들
sentences = [
    "내일 9시에 회의실에서 미팅 있어요",
    "저 오늘 13층에서 점심 먹고 올게요",
    "다음 주까지 이 작업 완료해야 합니다",
    "전 직원이 참석하는 회의 언제예요?",
    "이번 프로젝트 담당자 누구죠?",
    "오늘 야근하고 내일 휴가 쓸게요",
]

for sentence in sentences:
    show_result(sentence)

print("\n" + "="*70)
print("              ✨ 데모 완료! ✨")
print("="*70)
print("\n💡 웹 UI에서 직접 시도해보세요!")
print("   브라우저에서 index.html이 열려있습니다.\n")
