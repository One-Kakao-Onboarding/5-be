# 📡 판교어 변환 API 사용 가이드

## 🚀 API 서버 정보

**Base URL**: `http://localhost:8000`

---

## 📋 엔드포인트

### 1. 헬스 체크
```bash
GET http://localhost:8000/health
```

**예시:**
```bash
curl http://localhost:8000/health
```

**응답:**
```json
{"status": "ok"}
```

---

### 2. 문장 변환 (메인 기능)
```bash
POST http://localhost:8000/translate
```

**요청 형식:**
```json
{
  "sentence": "변환할 문장",
  "top_k": 10
}
```

**파라미터:**
- `sentence` (필수): 변환할 문장
- `top_k` (선택, 기본값: 10): 검색할 유사 용어 개수

---

## 💻 사용 방법

### 방법 1: curl 명령어 (터미널)

```bash
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"sentence": "내일 회의 있어요", "top_k": 5}'
```

### 방법 2: curl + 예쁘게 출력

```bash
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"sentence": "내일 회의 있어요"}' | python3 -m json.tool
```

### 방법 3: Python requests

```python
import requests

response = requests.post(
    "http://localhost:8000/translate",
    json={
        "sentence": "내일 회의 있어요",
        "top_k": 5
    }
)

result = response.json()
print(result['result'])
```

### 방법 4: JavaScript (Fetch API)

```javascript
fetch('http://localhost:8000/translate', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    sentence: '내일 회의 있어요',
    top_k: 5
  })
})
.then(response => response.json())
.then(data => console.log(data.result));
```

---

## 📤 응답 형식

```json
{
  "original": "내일 회의 있어요",
  "result": "변환된 문장: \"명일 회의 있어요\"\n\n변환 내역: \"내일\"을 \"명일\"로 바꿨습니다.",
  "similar_terms": [
    {
      "용어": "명일",
      "정의": "내일'과 같은 뜻입니다. (작일 - 금일 - 명일)",
      "유사도": 0.485
    },
    ...
  ]
}
```

**필드 설명:**
- `original`: 입력한 원본 문장
- `result`: 변환된 문장과 설명
- `similar_terms`: 유사한 판교어 용어 목록 (유사도 포함)

---

## 🎯 실전 예시

### 예시 1: 시간 표현
```bash
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"sentence": "오늘 야근하고 내일 휴가 써요"}'
```

### 예시 2: 장소 표현
```bash
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"sentence": "저 13층에서 점심 먹고 올게요"}'
```

### 예시 3: 회의 관련
```bash
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"sentence": "전 직원 참석하는 회의 언제예요?"}'
```

---

## 🔧 편리한 테스트 스크립트

아래 스크립트를 만들어서 사용하세요!

**test_my_sentence.sh:**
```bash
#!/bin/bash
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d "{\"sentence\": \"$1\", \"top_k\": 5}"
```

**사용법:**
```bash
chmod +x test_my_sentence.sh
./test_my_sentence.sh "내일 회의 있어요"
```

---

## 🌐 Swagger UI (대화형 API 문서)

브라우저에서 접속:
```
http://localhost:8000/docs
```

- 자동 생성된 API 문서
- 직접 테스트 가능한 인터페이스
- 모든 엔드포인트와 파라미터 설명 포함

---

## ⚡ 빠른 테스트용 명령어 모음

```bash
# 1. 간단한 문장
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"sentence": "내일 회의"}'

# 2. 복잡한 문장
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"sentence": "다음 주 월요일 회의실에서 프로젝트 담당자랑 미팅"}'

# 3. 상위 3개만 검색
curl -X POST "http://localhost:8000/translate" \
  -H "Content-Type: application/json" \
  -d '{"sentence": "저 13층 갈게요", "top_k": 3}'
```

---

## 🐛 문제 해결

### API 서버가 응답하지 않을 때
```bash
# 서버 상태 확인
curl http://localhost:8000/health

# 서버 재시작
python3 api.py
```

### CORS 오류가 날 때
- API는 이미 CORS가 활성화되어 있어서 웹에서도 호출 가능합니다

---

## 📊 성능

- **평균 응답 시간**: 2-3초
- **동시 요청**: 지원
- **타임아웃**: 30초

---

## 🎨 고급 사용법

### Python으로 배치 처리
```python
import requests

sentences = [
    "내일 회의 있어요",
    "저 13층 갈게요",
    "오늘 야근해요"
]

for sentence in sentences:
    response = requests.post(
        "http://localhost:8000/translate",
        json={"sentence": sentence}
    )
    result = response.json()
    print(f"{sentence} → {result['result']}\n")
```

---

즐거운 API 테스트 되세요! 🚀
