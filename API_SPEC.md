# 판교어 변환 API 명세서

프론트엔드 개발자용 API 문서

---

## 📋 기본 정보

| 항목 | 내용 |
|------|------|
| **Base URL** | `http://localhost:8000` |
| **인증** | 불필요 |
| **Content-Type** | `application/json` |
| **응답 형식** | JSON |
| **문자 인코딩** | UTF-8 |

---

## 🔄 1. 일반어 → 판교어 변환

일반적인 문장을 판교 IT 업계에서 사용하는 용어로 변환합니다.

### 엔드포인트
```
POST /translate
```

### 요청

**Headers:**
```
Content-Type: application/json
```

**Body:**
```json
{
  "sentence": "내일 회의 있어요",
  "top_k": 10
}
```

**Parameters:**
| 필드 | 타입 | 필수 | 기본값 | 설명 |
|------|------|------|--------|------|
| `sentence` | string | ✅ | - | 변환할 문장 |
| `top_k` | integer | ❌ | 10 | 검색할 유사 용어 개수 (1-20) |

### 응답

**성공 (200 OK):**
```json
{
  "original": "내일 회의 있어요",
  "translated": "명일 회의 있어요",
  "changes": "\"내일\"을 \"명일\"로 바꿨습니다.",
  "similar_terms": [
    {
      "용어": "명일",
      "정의": "내일'과 같은 뜻입니다. (작일 - 금일 - 명일)",
      "유사도": 0.554
    },
    {
      "용어": "아젠다",
      "정의": "Agenda. 회의 안건을 의미합니다.",
      "유사도": 0.485
    }
  ]
}
```

**응답 필드:**
| 필드 | 타입 | 설명 |
|------|------|------|
| `original` | string | 입력한 원본 문장 |
| `translated` | string | 판교어로 변환된 문장 |
| `changes` | string | 변환 내역 설명 |
| `similar_terms` | array | 유사한 판교어 용어 목록 |
| `similar_terms[].용어` | string | 판교어 용어 |
| `similar_terms[].정의` | string | 용어 정의 |
| `similar_terms[].유사도` | number | 유사도 점수 (0-1) |

### 예시

**cURL:**
```bash
curl -X POST http://localhost:8000/translate \
  -H "Content-Type: application/json" \
  -d '{"sentence": "내일 회의 있어요"}'
```

**JavaScript (Fetch):**
```javascript
const response = await fetch('http://localhost:8000/translate', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    sentence: '내일 회의 있어요',
    top_k: 10
  })
});

const data = await response.json();
console.log(data.translated);  // "명일 회의 있어요"
console.log(data.changes);     // "\"내일\"을 \"명일\"로 바꿨습니다."
```

**JavaScript (Axios):**
```javascript
const response = await axios.post('http://localhost:8000/translate', {
  sentence: '내일 회의 있어요',
  top_k: 10
});

console.log(response.data.translated);
console.log(response.data.changes);
```

---

## 🔙 2. 판교어 → 일반어 변환

판교어가 포함된 문장을 일반인이 이해하기 쉬운 표현으로 변환합니다.

### 엔드포인트
```
POST /to-normal
```

### 요청

**Headers:**
```
Content-Type: application/json
```

**Body:**
```json
{
  "sentence": "금일 아젠다 정리해 주세요"
}
```

**Parameters:**
| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| `sentence` | string | ✅ | 판교어가 포함된 문장 |

### 응답

**성공 (200 OK):**
```json
{
  "original": "금일 아젠다 정리해 주세요",
  "translated": "오늘 회의 안건을 정리해 주세요.",
  "changes": "\"금일\"을 \"오늘\"로, \"아젠다\"를 \"회의 안건\"으로 바꿨습니다.",
  "found_terms": [
    {
      "용어": "금일",
      "정의": "오늘을 의미합니다.",
      "위치": 0
    },
    {
      "용어": "아젠다",
      "정의": "Agenda. 회의 안건을 의미합니다.",
      "위치": 3
    }
  ],
  "message": "변환 완료"
}
```

**응답 필드:**
| 필드 | 타입 | 설명 |
|------|------|------|
| `original` | string | 입력한 원본 문장 |
| `translated` | string | 일반어로 변환된 문장 |
| `changes` | string | 변환 내역 설명 |
| `found_terms` | array | 발견된 판교어 목록 |
| `found_terms[].용어` | string | 판교어 용어 |
| `found_terms[].정의` | string | 용어 정의 |
| `found_terms[].위치` | number | 문장 내 위치 |
| `message` | string | 상태 메시지 |

### 예시

**cURL:**
```bash
curl -X POST http://localhost:8000/to-normal \
  -H "Content-Type: application/json" \
  -d '{"sentence": "금일 아젠다 정리해 주세요"}'
```

**JavaScript (Fetch):**
```javascript
const response = await fetch('http://localhost:8000/to-normal', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    sentence: '금일 아젠다 정리해 주세요'
  })
});

const data = await response.json();
console.log(data.translated);  // "오늘 회의 안건을 정리해 주세요."
console.log(data.changes);     // "\"금일\"을 \"오늘\"로..."
console.log(data.found_terms); // 발견된 판교어 배열
```

**JavaScript (Axios):**
```javascript
const response = await axios.post('http://localhost:8000/to-normal', {
  sentence: '금일 아젠다 정리해 주세요'
});

console.log(response.data.translated);
console.log(response.data.changes);
console.log(response.data.found_terms);
```

---

## ⚠️ 에러 처리

### 에러 응답 형식
```json
{
  "detail": "에러 메시지"
}
```

### 에러 코드

| 상태 코드 | 설명 | 원인 |
|-----------|------|------|
| `400` | Bad Request | 필수 필드 누락 또는 잘못된 형식 |
| `500` | Internal Server Error | 서버 내부 오류 |
| `503` | Service Unavailable | 서버가 실행되지 않음 |

### 에러 처리 예시

**JavaScript:**
```javascript
try {
  const response = await fetch('http://localhost:8000/translate', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      sentence: '내일 회의 있어요'
    })
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || '변환 실패');
  }

  const data = await response.json();
  return data;

} catch (error) {
  console.error('API 오류:', error.message);
  // 사용자에게 에러 메시지 표시
}
```

---

## 📊 응답 시간

| API | 평균 응답 시간 |
|-----|---------------|
| `/translate` | 2-3초 |
| `/to-normal` | 2-3초 |

**참고:** 첫 요청은 초기화 시간으로 인해 더 오래 걸릴 수 있습니다 (최대 5초).

---

## 🎯 사용 예시 (React)

### 1. 일반어 → 판교어 변환

```javascript
import { useState } from 'react';

function TranslateToPangyo() {
  const [input, setInput] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleTranslate = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/translate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          sentence: input,
          top_k: 5
        })
      });

      if (!response.ok) throw new Error('변환 실패');

      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.error('Error:', error);
      alert('변환 중 오류가 발생했습니다.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>일반어 → 판교어</h2>
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="변환할 문장을 입력하세요"
      />
      <button onClick={handleTranslate} disabled={loading}>
        {loading ? '변환 중...' : '변환'}
      </button>

      {result && (
        <div>
          <h3>원문</h3>
          <p>{result.original}</p>

          <h3>변환된 문장</h3>
          <p>{result.translated}</p>

          <h3>변환 내역</h3>
          <p>{result.changes}</p>

          <h3>관련 판교어</h3>
          <ul>
            {result.similar_terms.map((term, idx) => (
              <li key={idx}>
                <strong>{term.용어}</strong>: {term.정의}
                (유사도: {(term.유사도 * 100).toFixed(1)}%)
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default TranslateToPangyo;
```

### 2. 판교어 → 일반어 변환

```javascript
import { useState } from 'react';

function TranslateToNormal() {
  const [input, setInput] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleTranslate = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/to-normal', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          sentence: input
        })
      });

      if (!response.ok) throw new Error('변환 실패');

      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.error('Error:', error);
      alert('변환 중 오류가 발생했습니다.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>판교어 → 일반어</h2>
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="판교어가 포함된 문장을 입력하세요"
      />
      <button onClick={handleTranslate} disabled={loading}>
        {loading ? '변환 중...' : '변환'}
      </button>

      {result && (
        <div>
          <h3>원문 (판교어)</h3>
          <p>{result.original}</p>

          <h3>변환된 문장 (일반어)</h3>
          <p>{result.translated}</p>

          <h3>변환 내역</h3>
          <p>{result.changes}</p>

          <h3>발견된 판교어</h3>
          <ul>
            {result.found_terms.map((term, idx) => (
              <li key={idx}>
                <strong>{term.용어}</strong>: {term.정의}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default TranslateToNormal;
```

---

## 🔍 추가 API

### 헬스 체크

서버 상태를 확인합니다.

```
GET /health
```

**응답:**
```json
{
  "status": "ok"
}
```

### API 문서 (Swagger UI)

브라우저에서 접속하여 대화형 API 문서를 확인할 수 있습니다.

```
http://localhost:8000/docs
```

---

## 📝 중요 참고사항

1. **문자 인코딩**: 한글 처리를 위해 UTF-8 인코딩 필수
2. **응답 시간**: 각 요청마다 2-3초 소요 (GPT API 호출)
3. **동시 요청**: 가능하지만 순차 처리 권장
4. **CORS**: 이미 모든 origin 허용으로 설정됨
5. **타임아웃**: 클라이언트에서 최소 30초 이상 설정 권장

---

## 🚀 빠른 시작

### 1. 서버 실행 확인
```bash
curl http://localhost:8000/health
```

### 2. 간단한 테스트
```bash
# 일반어 → 판교어
curl -X POST http://localhost:8000/translate \
  -H "Content-Type: application/json" \
  -d '{"sentence": "내일 회의"}'

# 판교어 → 일반어
curl -X POST http://localhost:8000/to-normal \
  -H "Content-Type: application/json" \
  -d '{"sentence": "금일 아젠다"}'
```

---

## 📞 문의

- API 문서: http://localhost:8000/docs
- 상세 가이드: README.md 참고

---

**버전**: 1.0.0
**최종 업데이트**: 2026-01-15
