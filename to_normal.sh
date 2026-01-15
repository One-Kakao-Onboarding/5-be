#!/bin/bash
# 판교어 → 일반어 변환 스크립트

if [ -z "$1" ]; then
    echo "사용법: ./to_normal.sh \"판교어가 포함된 문장\""
    echo ""
    echo "예시:"
    echo "  ./to_normal.sh \"금일 아젠다 정리해 주세요\""
    echo "  ./to_normal.sh \"명일 타운홀미팅 있어요\""
    echo "  ./to_normal.sh \"금주까지 태스크 완료해야 합니다\""
    exit 1
fi

echo "🔄 판교어를 일반어로 변환 중..."
echo ""

curl -s -X POST "http://localhost:8000/to-normal" \
  -H "Content-Type: application/json" \
  -d "{\"sentence\": \"$1\"}" | python3 -c "
import sys
import json

try:
    data = json.load(sys.stdin)
    print('='*70)
    print('💬 입력 (판교어):', data['original'])
    print('='*70)
    print()
    print('✨ 일반어 변환:')
    print(data['translated'])
    print()
    if data['found_terms']:
        print(f'📌 발견된 판교어: {len(data[\"found_terms\"])}개')
        for term in data['found_terms']:
            print(f'  • {term[\"용어\"]}: {term[\"정의\"][:60]}...')
    else:
        print('📌', data['message'])
    print('='*70)
except Exception as e:
    print(f'오류: {e}')
    print('API 서버가 실행 중인지 확인해주세요.')
"
