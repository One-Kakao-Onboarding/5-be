#!/usr/bin/env python3
"""GPT 응답 디버깅"""

from pangyo_translator import PangyoTranslator

translator = PangyoTranslator()

sentence = "금일 아젠다 정리해 주세요"
print(f"테스트 문장: {sentence}\n")

result = translator.translate_to_normal(sentence)

print("\n" + "="*70)
print("결과:")
print("="*70)
print(f"translated: {result['translated']}")
print(f"changes: {result['changes']}")
print("="*70)
