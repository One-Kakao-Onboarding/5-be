#!/usr/bin/env python3
"""빠른 테스트"""

from pangyo_translator import PangyoTranslator

print("판교어 변환 시스템 테스트\n")

translator = PangyoTranslator()

test_sentence = "내일 회의실에서 회의가 있어요"
print(f"\n입력: {test_sentence}")
print("\n" + "="*60)

result = translator.translate_to_pangyo(test_sentence)
print(result)
print("="*60)
