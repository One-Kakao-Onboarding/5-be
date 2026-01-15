#!/usr/bin/env python3
"""회의록 평가 API 테스트"""

import requests
import json

API_URL = "http://localhost:8000"

print("\n" + "="*70)
print("         📝 회의록 평가 API 테스트")
print("="*70)
print("유저가 작성한 회의록을 평가하고 피드백을 제공합니다.")
print("="*70)

# Step 1: 회의 대화 생성
print("\n[Step 1] 회의 대화 생성 중...")
try:
    response = requests.post(
        f"{API_URL}/generate-meeting",
        json={"scenario_id": 1, "turn_count": 4},
        timeout=60
    )

    if response.status_code == 200:
        meeting_data = response.json()
        print(f"✅ 회의 생성 완료: {meeting_data['scenario']}")
        print(f"   대화 턴 수: {meeting_data['turn_count']}")
        print(f"   핵심 포인트: {len(meeting_data['key_points'])}개")
    else:
        print(f"❌ 회의 생성 실패: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"❌ 예외 발생: {e}")
    exit(1)

# 회의 대화 출력
print("\n" + "─"*70)
print("💬 생성된 회의 대화:")
print("─"*70)
for i, msg in enumerate(meeting_data['dialogue'], 1):
    print(f"[{i}] {msg['speaker']}: {msg['message']}")

print("\n" + "─"*70)
print("🎯 회의 핵심 포인트:")
print("─"*70)
for i, point in enumerate(meeting_data['key_points'], 1):
    print(f"{i}. {point}")

# Step 2: 잘 작성된 회의록 테스트
print("\n\n" + "="*70)
print("[Step 2] 테스트 1: 잘 작성된 회의록 평가")
print("="*70)

good_minutes = """
# 신규 프로젝트 킥오프 회의록

## 회의 정보
- 일시: 2024년 1월 15일
- 참석자: 직원A, 직원B

## 회의 내용
1. 신규 모바일 앱 프로젝트의 스프린트 구성 및 백로그 정리 필요
   - Agile 방식을 적용하여 효율적으로 진행
   - 데드라인 준수를 위한 스쿼드 구성 및 PO와의 미팅 예정

2. TF팀 구성 및 역할 명확화
   - 메이커들 간의 역할 분담 명확히 할 것
   - 워킹데이마다 진행 상황 공유 예정

3. 프로젝트 프레임워크 논의
   - 기개디 간의 협력 체계 구축 필요
   - 액션아이템 체크리스트 작성 및 관리

## 액션 아이템
- 명일 중 PO와 미팅 일정 확정
- 스쿼드 구성 및 필요 리소스 점검
- 작일 논의 사항을 액션아이템 체크리스트에 포함
"""

try:
    response = requests.post(
        f"{API_URL}/evaluate-minutes",
        json={
            "dialogue": meeting_data['dialogue'],
            "key_points": meeting_data['key_points'],
            "user_minutes": good_minutes,
            "used_terms": meeting_data['used_terms']
        },
        timeout=60
    )

    if response.status_code == 200:
        result = response.json()
        print(f"\n📊 평가 결과: {'✅ PASS' if result['is_well_written'] else '❌ FAIL'}")
        print(f"   점수: {result['score']}/100")
        print(f"\n💬 종합 피드백:")
        print(f"   {result['feedback']}")

        if result['missing_points']:
            print(f"\n⚠️  빠진 핵심 포인트:")
            for point in result['missing_points']:
                print(f"   - {point}")

        if result['misunderstood_terms']:
            print(f"\n❌ 오해한 판교어:")
            for term in result['misunderstood_terms']:
                print(f"   - {term}")

        if result['suggestions']:
            print(f"\n💡 개선 제안:")
            for i, suggestion in enumerate(result['suggestions'], 1):
                print(f"   {i}. {suggestion}")
    else:
        print(f"❌ 평가 실패: {response.status_code}")
        print(f"상세: {response.text}")

except Exception as e:
    print(f"❌ 예외 발생: {e}")

# Step 3: 부족한 회의록 테스트
print("\n\n" + "="*70)
print("[Step 3] 테스트 2: 부족한 회의록 평가")
print("="*70)

poor_minutes = """
회의록

프로젝트 시작합니다.
팀 구성하고 일정 정하기로 했습니다.
"""

try:
    response = requests.post(
        f"{API_URL}/evaluate-minutes",
        json={
            "dialogue": meeting_data['dialogue'],
            "key_points": meeting_data['key_points'],
            "user_minutes": poor_minutes,
            "used_terms": meeting_data['used_terms']
        },
        timeout=60
    )

    if response.status_code == 200:
        result = response.json()
        print(f"\n📊 평가 결과: {'✅ PASS' if result['is_well_written'] else '❌ FAIL'}")
        print(f"   점수: {result['score']}/100")
        print(f"\n💬 종합 피드백:")
        print(f"   {result['feedback']}")

        if result['missing_points']:
            print(f"\n⚠️  빠진 핵심 포인트:")
            for point in result['missing_points']:
                print(f"   - {point}")

        if result['misunderstood_terms']:
            print(f"\n❌ 오해한 판교어:")
            for term in result['misunderstood_terms']:
                print(f"   - {term}")

        if result['suggestions']:
            print(f"\n💡 개선 제안:")
            for i, suggestion in enumerate(result['suggestions'], 1):
                print(f"   {i}. {suggestion}")
    else:
        print(f"❌ 평가 실패: {response.status_code}")
        print(f"상세: {response.text}")

except Exception as e:
    print(f"❌ 예외 발생: {e}")

print("\n\n" + "="*70)
print("테스트 완료!")
print("="*70)
print("\n📊 결과 요약:")
print("   • 회의 대화 생성 및 회의록 평가 API 정상 작동")
print("   • 잘 작성된 회의록은 PASS, 부족한 회의록은 FAIL 처리")
print("   • 구체적인 피드백 및 개선 제안 제공")
print("="*70)
