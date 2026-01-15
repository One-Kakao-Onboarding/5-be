#!/usr/bin/env python3
"""판교어 변환 CLI"""

import sys
from pangyo_translator import PangyoTranslator

def main():
    """대화형 CLI"""
    print("=" * 60)
    print("판교어 변환기")
    print("=" * 60)
    print("일반 문장을 입력하면 판교어로 변환해드립니다.")
    print("종료하려면 'quit' 또는 'exit'를 입력하세요.")
    print("=" * 60)

    # 번역기 초기화
    print("\n시스템 초기화 중...")
    translator = PangyoTranslator()

    print("\n준비 완료!\n")

    while True:
        try:
            # 사용자 입력
            sentence = input("\n문장을 입력하세요: ").strip()

            # 종료 명령 확인
            if sentence.lower() in ['quit', 'exit', '종료', '끝']:
                print("\n판교어 변환기를 종료합니다. 안녕히 가세요!")
                break

            # 빈 입력 확인
            if not sentence:
                print("문장을 입력해주세요.")
                continue

            # 변환 실행
            result = translator.translate_to_pangyo(sentence)
            print("\n" + "=" * 60)
            print(result)
            print("=" * 60)

        except KeyboardInterrupt:
            print("\n\n판교어 변환기를 종료합니다. 안녕히 가세요!")
            break
        except Exception as e:
            print(f"\n오류가 발생했습니다: {e}")
            print("다시 시도해주세요.")

if __name__ == "__main__":
    main()
