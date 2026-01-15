#!/usr/bin/env python3
"""셀 구조 확인"""

from bs4 import BeautifulSoup

with open('용어사전.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, 'html.parser')
table = soup.find('table')
rows = table.find_all('tr')

print("=== 행 3 (첫 데이터 행) ===")
row = rows[2]

# td와 th 모두 찾기
all_cells = row.find_all(['td', 'th'])
print(f"td + th 셀 개수: {len(all_cells)}")

# td만 찾기
td_cells = row.find_all('td')
print(f"td만 셀 개수: {len(td_cells)}")

print("\n모든 셀 내용:")
for idx, cell in enumerate(all_cells):
    text = cell.get_text(strip=True)
    print(f"  {idx}: '{text}'")
