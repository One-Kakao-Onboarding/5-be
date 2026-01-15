# 판교어 변환 API - 빠른 시작 가이드

**5분 안에 바로 사용하기**

---

## 🚀 기본 정보

```
Base URL: http://localhost:8000
Content-Type: application/json
```

---

## 📋 API 목록

### 1️⃣ 일반어 → 판교어

```javascript
POST /translate

// 요청
{
  "sentence": "내일 회의 있어요"
}

// 응답
{
  "original": "내일 회의 있어요",
  "translated": "명일 회의 있어요",
  "changes": "\"내일\"을 \"명일\"로 바꿨습니다.",
  "similar_terms": [...]
}
```

### 2️⃣ 판교어 → 일반어

```javascript
POST /to-normal

// 요청
{
  "sentence": "금일 아젠다 정리해 주세요"
}

// 응답
{
  "original": "금일 아젠다 정리해 주세요",
  "translated": "오늘 회의 안건을 정리해 주세요.",
  "changes": "\"금일\"을 \"오늘\"로, \"아젠다\"를 \"회의 안건\"으로 바꿨습니다.",
  "found_terms": [...]
}
```

---

## 💻 JavaScript 예시

### Fetch API

```javascript
// 일반어 → 판교어
const translateToPangyo = async (sentence) => {
  const response = await fetch('http://localhost:8000/translate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ sentence })
  });
  return await response.json();
};

// 사용
const result = await translateToPangyo('내일 회의 있어요');
console.log(result.translated); // "명일 회의 있어요"
console.log(result.changes);    // 변환 내역
```

```javascript
// 판교어 → 일반어
const translateToNormal = async (sentence) => {
  const response = await fetch('http://localhost:8000/to-normal', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ sentence })
  });
  return await response.json();
};

// 사용
const result = await translateToNormal('금일 아젠다 정리');
console.log(result.translated);  // "오늘 회의 안건을 정리"
console.log(result.found_terms); // 발견된 판교어 목록
```

### Axios

```javascript
import axios from 'axios';

const API = axios.create({
  baseURL: 'http://localhost:8000',
  headers: { 'Content-Type': 'application/json' }
});

// 일반어 → 판교어
const result1 = await API.post('/translate', {
  sentence: '내일 회의 있어요'
});

// 판교어 → 일반어
const result2 = await API.post('/to-normal', {
  sentence: '금일 아젠다 정리'
});
```

---

## 🎯 React Hook 예시

```javascript
import { useState } from 'react';

function useTranslate() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const toPangyo = async (sentence) => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch('http://localhost:8000/translate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ sentence })
      });
      if (!res.ok) throw new Error('변환 실패');
      return await res.json();
    } catch (err) {
      setError(err.message);
      return null;
    } finally {
      setLoading(false);
    }
  };

  const toNormal = async (sentence) => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch('http://localhost:8000/to-normal', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ sentence })
      });
      if (!res.ok) throw new Error('변환 실패');
      return await res.json();
    } catch (err) {
      setError(err.message);
      return null;
    } finally {
      setLoading(false);
    }
  };

  return { toPangyo, toNormal, loading, error };
}

// 사용 예시
function App() {
  const { toPangyo, toNormal, loading, error } = useTranslate();
  const [result, setResult] = useState(null);

  const handleTranslate = async () => {
    const data = await toPangyo('내일 회의 있어요');
    setResult(data);
  };

  return (
    <div>
      <button onClick={handleTranslate} disabled={loading}>
        {loading ? '변환 중...' : '변환'}
      </button>
      {error && <p>오류: {error}</p>}
      {result && (
        <div>
          <p>원문: {result.original}</p>
          <p>변환: {result.translated}</p>
          <p>설명: {result.changes}</p>
        </div>
      )}
    </div>
  );
}
```

---

## ⚡ 중요 포인트

### ✅ DO

```javascript
// 1. 응답의 translated와 changes를 각각 사용
const { translated, changes } = result;
console.log('변환된 문장:', translated);
console.log('변환 내역:', changes);

// 2. 에러 처리
try {
  const result = await fetch(...);
  if (!result.ok) throw new Error('API 오류');
} catch (error) {
  console.error(error);
}

// 3. 타임아웃 설정 (30초 이상)
const controller = new AbortController();
setTimeout(() => controller.abort(), 30000);
fetch(url, { signal: controller.signal });
```

### ❌ DON'T

```javascript
// 1. result 필드 사용 (deprecated)
const result = data.result; // ❌ 사용하지 마세요

// 2. 짧은 타임아웃
setTimeout(() => abort(), 5000); // ❌ 너무 짧음

// 3. 에러 처리 없음
await fetch(...); // ❌ try-catch 없음
```

---

## 📦 응답 필드 요약

### /translate (일반어 → 판교어)

| 필드 | 타입 | 설명 |
|------|------|------|
| `original` | string | 원문 |
| `translated` | string | 변환된 문장 ⭐ |
| `changes` | string | 변환 내역 ⭐ |
| `similar_terms` | array | 관련 판교어 |

### /to-normal (판교어 → 일반어)

| 필드 | 타입 | 설명 |
|------|------|------|
| `original` | string | 원문 |
| `translated` | string | 변환된 문장 ⭐ |
| `changes` | string | 변환 내역 ⭐ |
| `found_terms` | array | 발견된 판교어 |

---

## 🔍 테스트

### cURL로 빠른 테스트

```bash
# 서버 상태 확인
curl http://localhost:8000/health

# 일반어 → 판교어
curl -X POST http://localhost:8000/translate \
  -H "Content-Type: application/json" \
  -d '{"sentence": "내일 회의"}'

# 판교어 → 일반어
curl -X POST http://localhost:8000/to-normal \
  -H "Content-Type: application/json" \
  -d '{"sentence": "금일 아젠다"}'
```

### 브라우저 Console에서 테스트

```javascript
// F12 -> Console에서 실행
fetch('http://localhost:8000/translate', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ sentence: '내일 회의' })
})
.then(r => r.json())
.then(console.log);
```

---

## 📞 도움말

- **상세 명세서**: `API_SPEC.md` 참고
- **API 문서**: http://localhost:8000/docs
- **평균 응답 시간**: 2-3초

---

**이제 바로 사용하세요! 🚀**
