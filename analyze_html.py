#!/usr/bin/env python3
"""HTML 파일 구조 분석 스크립트"""

from bs4 import BeautifulSoup

# HTML 파일 읽기
with open('용어사전.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, 'html.parser')

# 테이블 찾기
tables = soup.find_all('table')
print(f"테이블 개수: {len(tables)}")

if tables:
    # 첫 번째 테이블의 행들 확인
    first_table = tables[0]
    rows = first_table.find_all('tr')
    print(f"\n총 행 개수: {len(rows)}")

    # 처음 5개 행의 구조 출력
    print("\n=== 처음 5개 행의 구조 ===")
    for idx, row in enumerate(rows[:5]):
        cells = row.find_all(['td', 'th'])
        print(f"\n행 {idx + 1}: {len(cells)}개 셀")
        for cell_idx, cell in enumerate(cells):
            text = cell.get_text(strip=True)
            print(f"  셀 {cell_idx + 1}: {text[:50]}...")  # 처음 50자만 출력
