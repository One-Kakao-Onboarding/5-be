#!/bin/bash
# 판교어 변환 API 간편 테스트 스크립트

if [ -z "$1" ]; then
    echo "사용법: ./easy_test.sh \"변환할 문장\""
    echo ""
    echo "예시:"
    echo "  ./easy_test.sh \"내일 회의 있어요\""
    echo "  ./easy_test.sh \"저 13층 갈게요\""
    echo "  ./easy_test.sh \"오늘 야근해야 해요\""
    exit 1
fi

echo "🔄 변환 중..."
echo ""

curl -s -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d "{\"sentence\": \"$1\", \"top_k\": 5}" | python3 -c "
import sys
import json

data = json.load(sys.stdin)
print('='*70)
print('💬 입력:', data['original'])
print('='*70)
print()
print('✨  변환 결과:')
print(data['result'])
print()
print('📌 관련 판교어 TOP 5:')
for i, term in enumerate(data['similar_terms'], 1):
    print(f'{i}. {term[\"용어\"]} (유사도: {term[\"유사도\"]*100:.1f}%)')
print('='*70)
"
