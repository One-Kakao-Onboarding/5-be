# 판교어 변환기 🏢

일반 문장을 판교 IT 업계 용어(판교어)로 변환하는 RAG 기반 시스템입니다.

## 기능

- **벡터 검색**: OpenAI Embeddings를 사용하여 의미적으로 유사한 판교어 검색
- **AI 변환**: GPT를 활용하여 자연스러운 판교어 문장 생성
- **다양한 인터페이스**: CLI, Python API, REST API, 웹 UI 제공

## 시스템 구조

```
사용자 문장 입력
    ↓
벡터화 (OpenAI Embeddings)
    ↓
유사도 검색 (Cosine Similarity)
    ↓
상위 10개 용어 선택
    ↓
GPT 변환 (GPT-4)
    ↓
판교어 문장 반환
```

## 설치 방법

### 1. 의존성 설치

```bash
pip3 install -r requirements.txt
```

### 2. 환경 변수 설정

`.env` 파일이 이미 있지만, 필요시 수정:

```bash
OPENAI_API_KEY=your-api-key-here
```

### 3. 데이터 파싱

```bash
python3 parse_dictionary.py
```

이 명령은:
- `용어사전.html`을 파싱하여 `dictionary.json` 생성
- 602개의 판교어 용어를 JSON 형식으로 저장

## 사용 방법

### 1. Python 라이브러리로 사용

```python
from pangyo_translator import PangyoTranslator

# 초기화 (처음 실행 시 벡터 생성, 약 1-2분 소요)
translator = PangyoTranslator()

# 문장 변환
result = translator.translate_to_pangyo("저희 13층에서 점심 먹을까요?")
print(result)
```

### 2. 대화형 CLI 사용

```bash
python3 translate_cli.py
```

실행 후 문장을 입력하면 판교어로 변환됩니다.

### 3. REST API 서버 실행

```bash
python3 api.py
```

서버가 시작되면:
- API 엔드포인트: `http://localhost:8000`
- API 문서: `http://localhost:8000/docs`

#### API 사용 예시

```bash
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"sentence": "저희 13층에서 점심 먹을까요?", "top_k": 10}'
```

### 4. 웹 UI 사용

1. API 서버 실행:
   ```bash
   python3 api.py
   ```

2. 웹 브라우저에서 `index.html` 열기

## 파일 구조

```
.
├── 용어사전.html          # 원본 판교어 용어 사전
├── dictionary.json        # 파싱된 JSON 용어 사전
├── vectors.pkl            # 생성된 임베딩 벡터 (자동 생성)
├── parse_dictionary.py    # HTML → JSON 파서
├── pangyo_translator.py   # 핵심 변환 로직
├── translate_cli.py       # CLI 인터페이스
├── api.py                 # REST API 서버
├── index.html             # 웹 UI
├── requirements.txt       # Python 의존성
├── .env                   # API 키 설정
└── README.md              # 이 파일
```

## 작동 원리

### 1. 데이터 준비
- HTML 용어 사전을 파싱하여 (용어, 정의) 쌍으로 구조화
- 602개의 판교어 용어 추출

### 2. 벡터화
- OpenAI `text-embedding-3-small` 모델 사용
- 각 용어의 "정의"를 벡터로 변환
- 벡터는 `vectors.pkl`에 저장되어 재사용

### 3. 검색
- 사용자 입력 문장을 벡터화
- 코사인 유사도로 가장 유사한 10개 용어 검색

### 4. 변환
- 검색된 용어들을 GPT에게 컨텍스트로 제공
- GPT가 자연스러운 판교어 문장으로 변환

## 예시

### 입력
```
저희 13층에서 점심 먹을까요?
```

### 출력
```
변환된 문장: "저희 칸틴에서 점심 먹을까요?"

변환 내역: "13층"을 "칸틴"으로 바꿨습니다.
칸틴은 사내 카페테리아를 의미하는 판교 IT 업계 용어입니다.
```

## 성능

- 초기 벡터 생성: 약 1-2분 (602개 용어)
- 벡터 로드: 1초 미만
- 문장 변환: 2-3초 (검색 + GPT 호출)

## 주의사항

1. 처음 실행 시 벡터 생성에 시간이 소요됩니다
2. OpenAI API 키가 필요합니다
3. API 호출 시 비용이 발생할 수 있습니다
4. 변환 결과는 GPT의 해석에 따라 달라질 수 있습니다

## 개선 가능한 점

- [ ] 더 정확한 용어 매칭을 위한 프롬프트 개선
- [ ] 사용자 피드백 기반 학습
- [ ] 로컬 LLM 지원 (비용 절감)
- [ ] 배치 처리 지원
- [ ] 캐싱 시스템 추가

## 라이선스

MIT

## 문의

이슈나 개선 사항이 있으면 알려주세요!
