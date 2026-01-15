#!/usr/bin/env python3
"""판교어 용어사전을 JSON으로 파싱"""

import json
from bs4 import BeautifulSoup

# HTML 파일 읽기
with open('용어사전.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, 'html.parser')

# 테이블 찾기
table = soup.find('table')
rows = table.find_all('tr')

# 데이터 추출 (헤더 2개 행 건너뛰기)
dictionary = []
for row in rows[2:]:  # 첫 2개 행은 헤더
    cells = row.find_all(['td', 'th'])
    if len(cells) >= 6:
        순번 = cells[1].get_text(strip=True)
        용어 = cells[2].get_text(strip=True)
        카테고리 = cells[3].get_text(strip=True)
        정의 = cells[4].get_text(strip=True)
        용례 = cells[5].get_text(strip=True)

        entry = {
            '순번': 순번,
            '용어': 용어,
            '카테고리': 카테고리,
            '정의': 정의,
            '용례': 용례
        }
        # 빈 항목 제외
        if 용어 and 정의:
            dictionary.append(entry)
        else:
            print(f"스킵: 용어='{용어}', 정의='{정의}'")

# JSON 파일로 저장
with open('dictionary.json', 'w', encoding='utf-8') as f:
    json.dump(dictionary, f, ensure_ascii=False, indent=2)

print(f"총 {len(dictionary)}개의 용어를 파싱했습니다.")
print("\n처음 3개 항목:")
for item in dictionary[:3]:
    print(f"- {item['용어']}: {item['정의'][:50]}...")
