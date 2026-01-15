#!/usr/bin/env python3
"""디버깅을 위한 파싱 스크립트"""

from bs4 import BeautifulSoup

with open('용어사전.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, 'html.parser')
table = soup.find('table')
rows = table.find_all('tr')

print(f"총 행 개수: {len(rows)}")
print("\n=== 3번째 행 (첫 데이터 행) 상세 분석 ===")

row = rows[2]  # 3번째 행
cells = row.find_all(['td', 'th'])
print(f"셀 개수: {len(cells)}")

for idx, cell in enumerate(cells):
    text = cell.get_text(strip=True)
    print(f"\n셀 {idx}: '{text}'")
    print(f"  길이: {len(text)}")
    print(f"  비어있음: {not text}")
