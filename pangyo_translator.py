#!/usr/bin/env python3
"""판교어 변환 시스템"""

import json
import os
import pickle
from pathlib import Path
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()

# OpenAI 클라이언트 초기화
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

class PangyoTranslator:
    def __init__(self, dictionary_path='dictionary.json', vectors_path='vectors.pkl'):
        self.dictionary_path = dictionary_path
        self.vectors_path = vectors_path
        self.dictionary = []
        self.vectors = None

        # 사전 로드
        self.load_dictionary()

        # 벡터가 없으면 생성, 있으면 로드
        if not Path(vectors_path).exists():
            print("벡터 파일이 없습니다. 벡터를 생성합니다...")
            self.create_vectors()
        else:
            print("기존 벡터 파일을 로드합니다...")
            self.load_vectors()

    def load_dictionary(self):
        """JSON 사전 로드"""
        with open(self.dictionary_path, 'r', encoding='utf-8') as f:
            self.dictionary = json.load(f)
        print(f"{len(self.dictionary)}개의 용어를 로드했습니다.")

    def get_embedding(self, text):
        """텍스트를 벡터로 변환"""
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding

    def create_vectors(self):
        """모든 정의를 벡터화"""
        print("정의들을 벡터화하는 중...")
        vectors = []

        for idx, entry in enumerate(self.dictionary):
            if (idx + 1) % 50 == 0:
                print(f"{idx + 1}/{len(self.dictionary)} 처리 중...")

            # 정의를 벡터화
            vector = self.get_embedding(entry['정의'])
            vectors.append(vector)

        self.vectors = np.array(vectors)

        # 벡터 저장
        with open(self.vectors_path, 'wb') as f:
            pickle.dump(self.vectors, f)

        print("벡터 생성 및 저장 완료!")

    def load_vectors(self):
        """저장된 벡터 로드"""
        with open(self.vectors_path, 'rb') as f:
            self.vectors = pickle.load(f)
        print(f"{len(self.vectors)}개의 벡터를 로드했습니다.")

    def cosine_similarity(self, vec1, vec2):
        """코사인 유사도 계산"""
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

    def search_similar_terms(self, query, top_k=10):
        """유사한 용어 검색"""
        # 쿼리를 벡터화
        query_vector = self.get_embedding(query)

        # 모든 벡터와의 유사도 계산
        similarities = []
        for idx, vector in enumerate(self.vectors):
            similarity = self.cosine_similarity(query_vector, vector)
            similarities.append((idx, similarity))

        # 유사도 순으로 정렬
        similarities.sort(key=lambda x: x[1], reverse=True)

        # 상위 top_k개 반환
        results = []
        for idx, similarity in similarities[:top_k]:
            results.append({
                '용어': self.dictionary[idx]['용어'],
                '정의': self.dictionary[idx]['정의'],
                '유사도': similarity
            })

        return results

    def translate_to_pangyo(self, sentence):
        """일반 문장을 판교어로 변환"""
        print(f"\n입력 문장: {sentence}")

        # 유사한 용어 검색
        print("\n유사한 판교어를 검색 중...")
        similar_terms = self.search_similar_terms(sentence, top_k=10)

        print("\n검색된 상위 10개 용어:")
        for idx, term in enumerate(similar_terms, 1):
            print(f"{idx}. {term['용어']} (유사도: {term['유사도']:.3f})")

        # GPT에게 변환 요청
        print("\nGPT로 문장 변환 중...")

        # 용어 사전 정보 구성
        terms_context = "\n".join([
            f"- {term['용어']}: {term['정의']}"
            for term in similar_terms
        ])

        prompt = f"""당신은 판교 IT 업계의 용어를 이해하고 일반 문장을 판교식 표현으로 바꾸는 전문가입니다.

다음은 판교어 용어 사전입니다:
{terms_context}

사용자의 문장: "{sentence}"

위 문장에서 판교어 용어 사전의 '정의'와 동일하거나 유사한 의미를 가진 부분이 있다면, 해당하는 '용어'로 바꿔서 판교 사람들이 쓰는 문장으로 변환해주세요.

주의사항:
1. 한 문장에 여러 개의 판교어가 있을 수 있습니다.
2. 자연스러운 문장으로 만들어주세요.
3. 판교어로 바꿀 부분이 없다면 원문을 그대로 반환하세요.
4. 바꾼 부분이 있다면, 어떤 표현을 어떤 판교어로 바꿨는지 간단히 설명해주세요.

형식:
변환된 문장: [판교어로 변환된 문장]
변환 내역: [바꾼 내용 설명 (바꾼 부분이 있을 경우만)]
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 판교 IT 용어 변환 전문가입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        result = response.choices[0].message.content

        # 변환된 문장과 변환 내역 분리
        translated_sentence = ""
        changes = ""

        # 전체 텍스트에서 "변환된 문장:"과 "변환 내역:" 사이를 파싱
        if "변환된 문장:" in result and "변환 내역:" in result:
            # "변환된 문장:" 다음부터 "변환 내역:" 전까지
            start_idx = result.find("변환된 문장:") + len("변환된 문장:")
            end_idx = result.find("변환 내역:")
            translated_sentence = result[start_idx:end_idx].strip().strip('"').strip()

            # "변환 내역:" 다음부터 끝까지
            changes_start = result.find("변환 내역:") + len("변환 내역:")
            changes = result[changes_start:].strip()

        elif "변환된 문장:" in result:
            # "변환된 문장:"만 있는 경우
            start_idx = result.find("변환된 문장:") + len("변환된 문장:")
            translated_sentence = result[start_idx:].strip().strip('"').strip()
            changes = ""

        else:
            # 파싱 실패 시 전체 결과를 translated에 넣기
            translated_sentence = result
            changes = ""

        return {
            'original': sentence,
            'translated': translated_sentence,
            'changes': changes
        }

    def find_pangyo_terms(self, sentence):
        """문장에서 판교어 용어 찾기"""
        found_terms = []

        # 사전의 모든 용어를 확인
        for entry in self.dictionary:
            term = entry['용어']
            if term and term in sentence:
                found_terms.append({
                    '용어': term,
                    '정의': entry['정의'],
                    '위치': sentence.find(term)
                })

        # 위치순으로 정렬
        found_terms.sort(key=lambda x: x['위치'])
        return found_terms

    def translate_to_normal(self, sentence):
        """판교어를 일반어로 변환"""
        print(f"\n입력 문장: {sentence}")

        # 문장에서 판교어 찾기
        print("\n판교어 용어 검색 중...")
        found_terms = self.find_pangyo_terms(sentence)

        if not found_terms:
            return {
                'original': sentence,
                'translated': sentence,
                'found_terms': [],
                'message': '판교어가 발견되지 않았습니다. 원문을 그대로 반환합니다.'
            }

        print(f"\n발견된 판교어: {len(found_terms)}개")
        for term in found_terms:
            print(f"- {term['용어']}: {term['정의'][:50]}...")

        # GPT에게 일반어로 변환 요청
        print("\nGPT로 일반어 변환 중...")

        # 용어 정보 구성
        terms_info = "\n".join([
            f"- {term['용어']}: {term['정의']}"
            for term in found_terms
        ])

        prompt = f"""당신은 판교 IT 업계 용어를 일반인이 이해하기 쉬운 표현으로 바꾸는 전문가입니다.

다음은 문장에 포함된 판교어 용어와 그 의미입니다:
{terms_info}

원문: "{sentence}"

위 문장의 판교어 용어들을 일반인이 쉽게 이해할 수 있는 일반 표현으로 바꿔주세요.

주의사항:
1. 자연스러운 문장으로 만들어주세요.
2. 판교어의 의미를 일반어로 풀어서 설명하듯이 바꿔주세요.
3. 바꾼 부분이 있다면, 어떤 판교어를 어떤 일반어로 바꿨는지 간단히 설명해주세요.

형식:
변환된 문장: [일반어로 변환된 문장]
변환 내역: [바꾼 내용 설명]
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 판교 IT 용어를 일반어로 변환하는 전문가입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        result = response.choices[0].message.content

        # 변환된 문장과 변환 내역 분리
        translated_sentence = ""
        changes = ""

        # 전체 텍스트에서 "변환된 문장:"과 "변환 내역:" 사이를 파싱
        if "변환된 문장:" in result and "변환 내역:" in result:
            # "변환된 문장:" 다음부터 "변환 내역:" 전까지
            start_idx = result.find("변환된 문장:") + len("변환된 문장:")
            end_idx = result.find("변환 내역:")
            translated_sentence = result[start_idx:end_idx].strip().strip('"').strip()

            # "변환 내역:" 다음부터 끝까지
            changes_start = result.find("변환 내역:") + len("변환 내역:")
            changes = result[changes_start:].strip()

        elif "변환된 문장:" in result:
            # "변환된 문장:"만 있는 경우
            start_idx = result.find("변환된 문장:") + len("변환된 문장:")
            translated_sentence = result[start_idx:].strip().strip('"').strip()
            changes = ""

        else:
            # 파싱 실패 시 전체 결과를 translated에 넣기
            translated_sentence = result
            changes = ""

        return {
            'original': sentence,
            'translated': translated_sentence,
            'changes': changes,
            'found_terms': found_terms,
            'message': '변환 완료'
        }

def main():
    """메인 함수"""
    print("=" * 60)
    print("판교어 변환 시스템")
    print("=" * 60)

    # 번역기 초기화
    translator = PangyoTranslator()

    # 테스트 문장들
    test_sentences = [
        "저희 13층에서 점심 먹을까요?",
        "다음 주에 회사 사람들이랑 이야기하는 프로그램이 있어요",
        "나 휴게실에서 좀 쉬다 올게",
    ]

    print("\n" + "=" * 60)
    print("테스트 시작")
    print("=" * 60)

    for sentence in test_sentences:
        result = translator.translate_to_pangyo(sentence)
        print("\n" + "-" * 60)
        print(result)
        print("-" * 60)
        print()

if __name__ == "__main__":
    main()
