#!/usr/bin/env python3
"""테스트 파싱"""

from bs4 import BeautifulSoup

with open('용어사전.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, 'html.parser')
table = soup.find('table')
rows = table.find_all('tr')

print(f"총 행 개수: {len(rows)}")

# 첫 5개 데이터 행 테스트
for i in range(2, 7):
    row = rows[i]
    cells = row.find_all('td')
    print(f"\n=== 행 {i+1} ===")
    print(f"셀 개수: {len(cells)}")

    if len(cells) >= 6:
        용어 = cells[2].get_text(strip=True)
        정의 = cells[4].get_text(strip=True)
        print(f"용어: '{용어}'")
        print(f"정의: '{정의}'")
        print(f"조건: 용어={bool(용어)}, 정의={bool(정의)}")
    else:
        print(f"셀이 부족함: {len(cells)}")
