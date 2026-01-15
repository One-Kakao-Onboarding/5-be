#!/usr/bin/env python3
"""evaluate-minutes API 호출 예시"""

import requests
import json

API_URL = "http://localhost:8000"

# Step 1: 회의 생성
print("="*70)
print("Step 1: 회의 대화 생성")
print("="*70)

meeting_response = requests.post(
    f"{API_URL}/generate-meeting",
    json={"scenario_id": 1, "turn_count": 4},
    timeout=60
)

meeting_data = meeting_response.json()
print(f"✅ 회의 생성 완료: {meeting_data['scenario']}")
print(f"\n회의 대화:")
for msg in meeting_data['dialogue']:
    print(f"  {msg['speaker']}: {msg['message'][:50]}...")

print(f"\n핵심 포인트:")
for i, point in enumerate(meeting_data['key_points'], 1):
    print(f"  {i}. {point}")

# Step 2: 유저가 작성한 회의록 (예시)
user_minutes = """
# 신규 프로젝트 킥오프 회의록

## 회의 정보
- 날짜: 2024년 1월 15일
- 참석자: 직원A, 직원B

## 회의 내용

### 1. 스프린트 계획 수립
- 신규 모바일 앱 개발 프로젝트를 위한 스프린트 계획 필요
- PO와 함께 백로그를 정리하고 기개디 팀과 협업
- 초기 스쿼드 구성이 핵심

### 2. TF 회의 및 역할 분배
- 명일까지 TF 회의 개최 예정
- 각 메이커들이 아이디어 공유
- 데드라인 설정하여 빠른 개발 진행

### 3. 워킹데이 기준 스프린트 주기 설정
- 작일 논의 사항을 토대로 워킹데이 기준 스프린트 주기 설정
- Agile 방식으로 유연하게 접근
- 각 참여자들에게 역할 분배

### 4. 시제품 출시 계획
- 신속한 시제품 출시 목표
- 백로그 지속 업데이트를 통한 당기순이익 극대화

## 액션 아이템
- 명일 TF 회의 일정 확정
- 스쿼드 구성 및 역할 분배
- 백로그 정리 및 스프린트 주기 설정
"""

print("\n" + "="*70)
print("Step 2: 회의록 평가 요청")
print("="*70)

# 요청 데이터
request_data = {
    "dialogue": meeting_data['dialogue'],
    "key_points": meeting_data['key_points'],
    "user_minutes": user_minutes,
    "used_terms": meeting_data['used_terms']
}

print(f"\n[요청]")
print(f"URL: {API_URL}/evaluate-minutes")
print(f"Method: POST")
print(f"Body:")
print(f"  - dialogue: {len(request_data['dialogue'])}개 대화")
print(f"  - key_points: {len(request_data['key_points'])}개 포인트")
print(f"  - used_terms: {len(request_data['used_terms'])}개 판교어")
print(f"  - user_minutes: {len(user_minutes)} 글자")

# API 호출
response = requests.post(
    f"{API_URL}/evaluate-minutes",
    json=request_data,
    timeout=60
)

print(f"\n[응답]")
print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    data = response.json()

    print("\n" + "="*70)
    print("📊 평가 결과")
    print("="*70)

    print(f"\n✅ 평가: {'PASS' if data['is_well_written'] else 'FAIL'}")
    print(f"📈 점수: {data['score']}/100")

    print(f"\n💬 종합 피드백:")
    print(f"   {data['feedback']}")

    if data['missing_points']:
        print(f"\n⚠️  빠진 핵심 포인트:")
        for point in data['missing_points']:
            print(f"   - {point}")
    else:
        print(f"\n✅ 모든 핵심 포인트 포함")

    if data['misunderstood_terms']:
        print(f"\n❌ 오해한 판교어:")
        for term in data['misunderstood_terms']:
            print(f"   - {term}")
    else:
        print(f"\n✅ 판교어 이해 정확")

    if data['suggestions']:
        print(f"\n💡 개선 제안:")
        for i, suggestion in enumerate(data['suggestions'], 1):
            print(f"   {i}. {suggestion}")

    print("\n" + "="*70)
    print("Full Response JSON:")
    print("="*70)
    print(json.dumps(data, indent=2, ensure_ascii=False))
else:
    print(response.text)

print("\n" + "="*70)
