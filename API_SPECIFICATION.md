# 판교어 변환 API - 프론트엔드 명세서

**버전**: 2.0.0
**최종 업데이트**: 2026-01-15

**서버 주소**:
- **실제 서버**: `http://192.168.8.204:8000` ⭐
- **로컬 개발**: `http://localhost:8000`

---

## 📋 목차

1. [기본 정보](#기본-정보)
2. [API 1: 일반어 → 판교어 변환](#api-1-일반어--판교어-변환)
3. [API 2: 판교어 → 일반어 변환](#api-2-판교어--일반어-변환)
4. [API 3: 판교어 대화 평가](#api-3-판교어-대화-평가)
5. [에러 처리](#에러-처리)
6. [React 통합 예제](#react-통합-예제)

---

## 기본 정보

### 서버 설정

| 항목 | 값 |
|------|-----|
| **실제 서버 URL** | `http://192.168.8.204:8000` ⭐ |
| **로컬 개발 URL** | `http://localhost:8000` |
| **인증** | 불필요 |
| **Content-Type** | `application/json` |
| **문자 인코딩** | `UTF-8` |
| **CORS** | 모든 origin 허용 |

**중요**: 프론트엔드 통합 시 **실제 서버 URL** (`http://192.168.8.204:8000`)을 사용하세요.

### API URL 설정 방법

#### React/Vue 환경변수 (.env)

```bash
# .env 파일
REACT_APP_API_URL=http://192.168.8.204:8000
# 또는
VITE_API_URL=http://192.168.8.204:8000
```

#### JavaScript 상수

```javascript
// config.js
export const API_BASE_URL = 'http://192.168.8.204:8000';

// 사용
import { API_BASE_URL } from './config';

fetch(`${API_BASE_URL}/translate`, {
  method: 'POST',
  // ...
});
```

#### TypeScript

```typescript
// config.ts
export const API_CONFIG = {
  BASE_URL: 'http://192.168.8.204:8000',
  TIMEOUT: 30000,
} as const;

// 사용
import { API_CONFIG } from './config';

fetch(`${API_CONFIG.BASE_URL}/translate`, {
  method: 'POST',
  // ...
});
```

### 타임아웃 권장사항

- `/translate`: 30초 이상
- `/to-normal`: 30초 이상
- `/conversation`: 30초 이상

---

## API 1: 일반어 → 판교어 변환

일반적인 한국어 문장을 판교 IT 업계에서 사용하는 용어로 변환합니다.

### 엔드포인트

```
POST /translate
```

### 요청 형식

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

### 응답 형식

**성공 (200 OK):**
```json
{
  "original": "내일 회의 있어요",
  "translated": "명일 회의 있어요",
  "changes": "\"내일\"을 \"명일\"로 바꿨습니다.",
  "similar_terms": [
    {
      "용어": "명일",
      "정의": "'내일'과 같은 뜻입니다. (작일 - 금일 - 명일)",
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
| `translated` | string | 판교어로 변환된 문장 ⭐ |
| `changes` | string | 변환 내역 설명 ⭐ |
| `similar_terms` | array | 유사한 판교어 용어 목록 |
| `similar_terms[].용어` | string | 판교어 용어 |
| `similar_terms[].정의` | string | 용어 설명 |
| `similar_terms[].유사도` | number | 유사도 점수 (0-1) |

### 사용 예시

**참고**: 아래 예제에서는 실제 서버 주소 `http://192.168.8.204:8000`을 사용합니다.

#### cURL

```bash
curl -X POST http://192.168.8.204:8000/translate \
  -H "Content-Type: application/json" \
  -d '{"sentence": "내일 회의 있어요", "top_k": 10}'
```

#### JavaScript (Fetch)

```javascript
// 실제 서버 주소 사용
const API_URL = 'http://192.168.8.204:8000';

const response = await fetch(`${API_URL}/translate`, {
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

#### JavaScript (Axios)

```javascript
import axios from 'axios';

const API_URL = 'http://192.168.8.204:8000';

const response = await axios.post(`${API_URL}/translate`, {
  sentence: '내일 회의 있어요',
  top_k: 10
});

console.log(response.data.translated);
console.log(response.data.changes);
```

---

## API 2: 판교어 → 일반어 변환

판교어가 포함된 문장을 일반인이 이해하기 쉬운 표현으로 변환합니다.

### 엔드포인트

```
POST /to-normal
```

### 요청 형식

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

### 응답 형식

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
| `translated` | string | 일반어로 변환된 문장 ⭐ |
| `changes` | string | 변환 내역 설명 ⭐ |
| `found_terms` | array | 발견된 판교어 목록 |
| `found_terms[].용어` | string | 판교어 용어 |
| `found_terms[].정의` | string | 용어 설명 |
| `found_terms[].위치` | number | 문장 내 위치 (인덱스) |
| `message` | string | 상태 메시지 |

### 사용 예시

**참고**: 아래 예제에서는 실제 서버 주소 `http://192.168.8.204:8000`을 사용합니다.

#### cURL

```bash
curl -X POST http://192.168.8.204:8000/to-normal \
  -H "Content-Type: application/json" \
  -d '{"sentence": "금일 아젠다 정리해 주세요"}'
```

#### JavaScript (Fetch)

```javascript
const API_URL = 'http://192.168.8.204:8000';

const response = await fetch(`${API_URL}/to-normal`, {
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
console.log(data.changes);     // 변환 내역
console.log(data.found_terms); // 발견된 판교어 배열
```

---

## API 3: 판교어 대화 평가

AI와 사용자가 대화하면서 사용자가 판교어를 이해하는지 평가하는 시스템입니다.

### 엔드포인트

```
POST /conversation
```

### 요청 형식

**Headers:**
```
Content-Type: application/json
```

**Body:**
```json
{
  "messages": [
    {"role": "assistant", "content": "안녕하세요! 금일 스탠드업 미팅 참석하실 거죠?"},
    {"role": "user", "content": "네, 오늘 아침 회의 참석할게요!"}
  ],
  "scenario_id": 0
}
```

**Parameters:**

| 필드 | 타입 | 필수 | 기본값 | 설명 |
|------|------|------|--------|------|
| `messages` | array | ✅ | - | 대화 히스토리 |
| `messages[].role` | string | ✅ | - | "assistant" 또는 "user" |
| `messages[].content` | string | ✅ | - | 메시지 내용 |
| `scenario_id` | integer | ❌ | 0 | 시나리오 ID (아래 참고) |

#### scenario_id 옵션

| 값 | 동작 |
|----|------|
| `0` 또는 생략 | AI가 자동으로 대화 생성 (기본) |
| `1` | "저기 혹시 카카오 아지트가 어느 쪽인지 아시나요?" |
| `2` | "리아님, 다음주 아젠다 정리해서 미팅 전에 공유 가능할까요?" |
| 기타 | AI가 자동으로 대화 생성 |

**참고:**
- `scenario_id`가 1 또는 2일 때는 `messages`를 빈 배열로 보낼 수 있습니다 (첫 메시지로 사용)
- 특정 시나리오에서 AI가 정해진 문장을 말하도록 강제할 때 사용

**프론트엔드 통합 가이드:**
- **2단계 기능 구현 시**: `messages`를 빈 배열 `[]`로 보내고 `scenario_id: 2`로 설정하면, AI가 "리아님, 다음주 아젠다 정리해서 미팅 전에 공유 가능할까요?" 문장으로 대화를 시작합니다.

  ```javascript
  // 2단계에서 사용 예시
  const response = await fetch('http://localhost:8000/conversation', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
      messages: [],        // 빈 배열
      scenario_id: 2       // 2단계 시나리오
    })
  });

  const data = await response.json();
  console.log(data.message);
  // 출력: "리아님, 다음주 아젠다 정리해서 미팅 전에 공유 가능할까요?"
  ```

### 응답 형식

**성공 (200 OK):**

#### 진행 중 응답
```json
{
  "message": "좋아요! 오늘 아침 회의에서 아젠다에 대해 이야기해보면 좋겠어요.",
  "is_ending": false,
  "turn_count": 2,
  "used_terms": [
    {
      "용어": "아젠다",
      "정의": "Agenda. 회의 안건을 의미합니다."
    }
  ],
  "understood": null,
  "is_awkward": false
}
```

#### 성공 종료 응답 (5턴 완료, 이해함)
```json
{
  "message": "알겠어요! 그럼 회의에서 뵙겠습니다~ (아, 이 친구 판교어를 완전히 이해하고 있네! 소통 너무 편하다~)",
  "is_ending": true,
  "turn_count": 5,
  "used_terms": [],
  "understood": true,
  "is_awkward": false
}
```

#### 실패 종료 응답 (조기 종료, 이해 못함)
```json
{
  "message": "알겠습니다! 그럼 다음에 또 이야기해요~ (음... 판교어를 전혀 이해 못 하는 것 같은데, 대화하기 진짜 힘들겠다...)",
  "is_ending": true,
  "turn_count": 2,
  "used_terms": [],
  "understood": false,
  "is_awkward": true
}
```

**응답 필드:**

| 필드 | 타입 | 설명 |
|------|------|------|
| `message` | string | AI의 응답 문장 (속마음 포함 가능) ⭐ |
| `is_ending` | boolean | 대화 종료 여부 ⭐ |
| `turn_count` | integer | 현재까지 AI가 말한 턴 수 (최대 5) |
| `used_terms` | array | 이번 턴에서 사용한 판교어 목록 |
| `used_terms[].용어` | string | 판교어 용어 |
| `used_terms[].정의` | string | 용어 설명 |
| `understood` | boolean \| null | 이해도 평가 결과 ⭐⭐⭐ |
| `is_awkward` | boolean \| null | 사용자 답변이 어색했는지 여부 |

#### understood 필드 설명

| 값 | 의미 | 상황 |
|----|------|------|
| `true` | ✅ 성공 | 사용자가 판교어를 이해함 |
| `false` | ❌ 실패 | 사용자가 판교어를 이해하지 못함 |
| `null` | 🔄 진행 중 | 아직 평가되지 않음 (대화 진행 중) |

**중요:** `is_ending === true`일 때만 `understood`가 boolean 값을 가집니다.

#### is_awkward 필드 설명

| 값 | 의미 |
|----|------|
| `true` | ⚠️ 사용자의 마지막 답변이 어색함 (판교어 이해 못함) |
| `false` | ✅ 자연스러운 답변 |
| `null` | 평가 안 함 |

### 대화 흐름

```
시작
  ↓
턴 1-4: 일반 대화
  • AI가 자연스럽게 판교어 사용
  • 매 턴마다 is_awkward로 실시간 피드백
  • is_ending: false
  • understood: null
  ↓
턴 5 또는 조기 종료: 마무리
  • AI가 속마음으로 평가 결과 표현
  • is_ending: true
  • understood: true (성공) 또는 false (실패)
```

### 조기 종료 조건

다음 경우 5턴 전에 대화가 종료됩니다:
- 사용자가 판교어를 전혀 이해하지 못해 매우 어색한 답변을 할 때
- AI가 "대화가 불가능하다"고 판단할 때

### 성공/실패 판단 로직

```javascript
const response = await fetch('http://localhost:8000/conversation', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({messages})
});

const data = await response.json();

if (data.is_ending) {
  // 대화 종료
  if (data.understood === true) {
    // ✅ 성공: 판교어를 잘 이해함
    showSuccessScreen();
  } else if (data.understood === false) {
    // ❌ 실패: 판교어를 이해하지 못함
    showFailureScreen();
  }
} else {
  // 🔄 진행 중
  if (data.is_awkward === true) {
    // 실시간 경고
    showWarning("방금 답변이 어색했어요!");
  }
  // 대화 계속...
}
```

### 사용 예시

**참고**: 아래 예제에서는 실제 서버 주소 `http://192.168.8.204:8000`을 사용합니다.

#### 기본 사용 (scenario_id 없음)

```javascript
const API_URL = 'http://192.168.8.204:8000';

let messages = [
  {role: "assistant", content: "안녕하세요! 금일 미팅 참석하실 거죠?"}
];

// 사용자 입력
const userInput = "네, 오늘 회의 참석할게요!";
messages.push({role: "user", content: userInput});

// API 호출
const response = await fetch(`${API_URL}/conversation`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({messages})
});

const data = await response.json();
console.log(data.message);      // AI 응답
console.log(data.is_ending);    // false (진행 중)
console.log(data.turn_count);   // 2
console.log(data.is_awkward);   // false (자연스러움)

// AI 응답 추가
messages.push({role: "assistant", content: data.message});

// 대화 계속...
```

#### 시나리오 사용 (scenario_id = 1)

```javascript
const API_URL = 'http://192.168.8.204:8000';

// 빈 배열로 시작 가능
const response = await fetch(`${API_URL}/conversation`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    messages: [],
    scenario_id: 1
  })
});

const data = await response.json();
console.log(data.message);
// 출력: "저기 혹시 카카오 아지트가 어느 쪽인지 아시나요?"
```

#### 2단계 시나리오 (scenario_id = 2) ⭐

```javascript
const API_URL = 'http://192.168.8.204:8000';

// 프론트엔드 2단계 기능에서 사용
const response = await fetch(`${API_URL}/conversation`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    messages: [],        // 빈 배열로 시작
    scenario_id: 2       // 2단계 시나리오
  })
});

const data = await response.json();
console.log(data.message);
// 출력: "리아님, 다음주 아젠다 정리해서 미팅 전에 공유 가능할까요?"

// 이후 대화는 일반 모드로 진행
const userResponse = "네, 다음 주 회의 안건 정리해서 공유드릴게요!";
messages.push({role: "assistant", content: data.message});
messages.push({role: "user", content: userResponse});

// 다음 턴부터는 scenario_id 없이 (AI 자동 생성)
const nextResponse = await fetch(`${API_URL}/conversation`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({messages})  // scenario_id 생략
});
```

#### 전체 대화 루프

```javascript
let messages = [];
let isEnded = false;

// AI 첫 메시지
const startResponse = await fetch('http://localhost:8000/conversation', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({messages: [], scenario_id: 1})
});

const startData = await startResponse.json();
messages.push({role: "assistant", content: startData.message});

while (!isEnded) {
  // 사용자 입력
  const userInput = prompt("답변:");
  messages.push({role: "user", content: userInput});

  // AI 응답
  const response = await fetch('http://localhost:8000/conversation', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({messages})
  });

  const data = await response.json();
  console.log(`AI: ${data.message}`);
  messages.push({role: "assistant", content: data.message});

  // 실시간 피드백
  if (data.is_awkward) {
    console.warn("⚠️ 어색한 답변!");
  }

  // 종료 확인
  if (data.is_ending) {
    isEnded = true;
    if (data.understood) {
      console.log("🎉 성공!");
    } else {
      console.log("😢 실패!");
    }
  }
}
```

---

## 에러 처리

### 에러 응답 형식

모든 API에서 에러 발생 시:

```json
{
  "detail": "에러 메시지"
}
```

### HTTP 상태 코드

| 코드 | 의미 | 원인 |
|------|------|------|
| `200` | OK | 성공 |
| `400` | Bad Request | 필수 필드 누락, 잘못된 형식 |
| `500` | Internal Server Error | 서버 내부 오류 |
| `503` | Service Unavailable | 서버가 실행되지 않음 |

### 에러 처리 예시

```javascript
const API_URL = 'http://192.168.8.204:8000';

try {
  const response = await fetch(`${API_URL}/translate`, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({sentence: '내일 회의'})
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
  alert(`오류가 발생했습니다: ${error.message}`);
}
```

---

## React 통합 예제

### 1. 일반어 → 판교어 변환 컴포넌트

```jsx
import { useState } from 'react';

// API 주소 설정
const API_URL = 'http://192.168.8.204:8000';

function TranslateToPangyo() {
  const [input, setInput] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleTranslate = async () => {
    if (!input.trim()) return;

    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_URL}/translate`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({sentence: input, top_k: 10})
      });

      if (!response.ok) {
        const err = await response.json();
        throw new Error(err.detail || '변환 실패');
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(err.message);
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

      {error && <div className="error">{error}</div>}

      {result && (
        <div className="result">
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
                <span> (유사도: {(term.유사도 * 100).toFixed(1)}%)</span>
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

### 2. 판교어 대화 평가 컴포넌트

```jsx
import { useState, useEffect } from 'react';

// API 주소 설정
const API_URL = 'http://192.168.8.204:8000';

function PangyoConversation() {
  const [messages, setMessages] = useState([]);
  const [userInput, setUserInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [isEnded, setIsEnded] = useState(false);
  const [result, setResult] = useState(null); // 'success' | 'failure' | null
  const [turnCount, setTurnCount] = useState(0);

  // 대화 시작
  useEffect(() => {
    startConversation();
  }, []);

  const startConversation = async () => {
    try {
      const response = await fetch(`${API_URL}/conversation`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({messages: [], scenario_id: 1})
      });

      const data = await response.json();
      setMessages([{role: 'assistant', content: data.message}]);
      setTurnCount(data.turn_count);
    } catch (error) {
      console.error('대화 시작 실패:', error);
    }
  };

  const handleSend = async () => {
    if (!userInput.trim() || isEnded) return;

    const newMessages = [
      ...messages,
      {role: 'user', content: userInput}
    ];
    setMessages(newMessages);
    setUserInput('');
    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/conversation`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({messages: newMessages})
      });

      if (!response.ok) {
        throw new Error('API 오류');
      }

      const data = await response.json();

      // AI 응답 추가
      setMessages([...newMessages, {role: 'assistant', content: data.message}]);
      setTurnCount(data.turn_count);

      // 실시간 피드백
      if (data.is_awkward && !data.is_ending) {
        alert('⚠️ 방금 답변이 조금 어색했어요!');
      }

      // 종료 확인
      if (data.is_ending) {
        setIsEnded(true);
        setResult(data.understood ? 'success' : 'failure');
      }

    } catch (error) {
      console.error('Error:', error);
      alert('오류가 발생했습니다.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="conversation-container">
      <h2>판교어 대화 학습</h2>

      {/* 진행 상태 */}
      {!isEnded && (
        <div className="progress">
          <p>진행: {turnCount}/5 턴</p>
          <div className="progress-bar">
            <div style={{width: `${(turnCount / 5) * 100}%`}} />
          </div>
        </div>
      )}

      {/* 대화 내역 */}
      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            <strong>{msg.role === 'assistant' ? 'AI' : '나'}:</strong>
            <p>{msg.content}</p>
          </div>
        ))}
      </div>

      {/* 결과 화면 */}
      {isEnded && (
        <div className={`result ${result}`}>
          {result === 'success' ? (
            <>
              <div className="icon">🎉</div>
              <h3>축하합니다!</h3>
              <p>판교어를 완벽하게 이해하셨네요!</p>
            </>
          ) : (
            <>
              <div className="icon">😢</div>
              <h3>아쉬워요</h3>
              <p>판교어 학습이 좀 더 필요해요!</p>
            </>
          )}
          <button onClick={() => window.location.reload()}>
            다시 시작
          </button>
        </div>
      )}

      {/* 입력 폼 */}
      {!isEnded && (
        <div className="input-container">
          <input
            type="text"
            value={userInput}
            onChange={(e) => setUserInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSend()}
            placeholder="답변을 입력하세요..."
            disabled={loading}
          />
          <button onClick={handleSend} disabled={loading || !userInput.trim()}>
            {loading ? '전송 중...' : '전송'}
          </button>
        </div>
      )}
    </div>
  );
}

export default PangyoConversation;
```

### 3. Custom Hook

```javascript
import { useState } from 'react';

// API 주소 설정
const API_URL = 'http://192.168.8.204:8000';

function useConversation() {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [isEnded, setIsEnded] = useState(false);
  const [understood, setUnderstood] = useState(null);

  const sendMessage = async (userMessage, scenarioId = 0) => {
    setLoading(true);
    setError(null);

    try {
      const newMessages = userMessage
        ? [...messages, {role: 'user', content: userMessage}]
        : messages;

      const response = await fetch(`${API_URL}/conversation`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          messages: newMessages,
          scenario_id: scenarioId
        })
      });

      if (!response.ok) {
        const err = await response.json();
        throw new Error(err.detail || '대화 실패');
      }

      const data = await response.json();

      // 메시지 업데이트
      const updatedMessages = [
        ...newMessages,
        {role: 'assistant', content: data.message}
      ];
      setMessages(updatedMessages);

      // 상태 업데이트
      if (data.is_ending) {
        setIsEnded(true);
        setUnderstood(data.understood);
      }

      return data;

    } catch (err) {
      setError(err.message);
      return null;
    } finally {
      setLoading(false);
    }
  };

  const reset = () => {
    setMessages([]);
    setLoading(false);
    setError(null);
    setIsEnded(false);
    setUnderstood(null);
  };

  return {
    messages,
    loading,
    error,
    isEnded,
    understood,
    sendMessage,
    reset
  };
}

export default useConversation;
```

---

## 테스트 가이드

### Quick Test (cURL)

**실제 서버 주소 사용**: `http://192.168.8.204:8000`

```bash
# 1. 서버 상태 확인
curl http://192.168.8.204:8000/health

# 2. 일반어 → 판교어
curl -X POST http://192.168.8.204:8000/translate \
  -H "Content-Type: application/json" \
  -d '{"sentence": "내일 회의"}'

# 3. 판교어 → 일반어
curl -X POST http://192.168.8.204:8000/to-normal \
  -H "Content-Type: application/json" \
  -d '{"sentence": "금일 아젠다"}'

# 4. 대화 시작 (scenario_id = 1)
curl -X POST http://192.168.8.204:8000/conversation \
  -H "Content-Type: application/json" \
  -d '{"messages": [], "scenario_id": 1}'

# 5. 대화 시작 - 2단계 (scenario_id = 2)
curl -X POST http://192.168.8.204:8000/conversation \
  -H "Content-Type: application/json" \
  -d '{"messages": [], "scenario_id": 2}'
```

### 브라우저 Console 테스트

```javascript
// F12 키를 눌러 개발자 도구 열기 → Console 탭
const API_URL = 'http://192.168.8.204:8000';

// 1. 일반어 → 판교어
fetch(`${API_URL}/translate`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({sentence: '내일 회의'})
})
.then(r => r.json())
.then(console.log);

// 2. 대화 시작 (scenario_id = 1)
fetch(`${API_URL}/conversation`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({messages: [], scenario_id: 1})
})
.then(r => r.json())
.then(console.log);

// 3. 대화 시작 - 2단계 (scenario_id = 2)
fetch(`${API_URL}/conversation`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({messages: [], scenario_id: 2})
})
.then(r => r.json())
.then(console.log);
```

---

## 응답 시간

| API | 평균 응답 시간 |
|-----|---------------|
| `/translate` | 2-3초 |
| `/to-normal` | 2-3초 |
| `/conversation` | 2-5초 |

**참고:** 첫 요청은 초기화 시간으로 인해 더 오래 걸릴 수 있습니다.

---

## 추가 리소스

- **API 문서 (Swagger UI)**: http://192.168.8.204:8000/docs ⭐
- **빠른 시작 가이드**: `API_QUICK_START.md`
- **대화 API 상세 가이드**: `CONVERSATION_API.md`
- **프론트엔드 통합 가이드**: `FRONTEND_INTEGRATION.md`

---

## 변경 이력

### v2.0.0 (2026-01-15)
- ✨ `conversation` API에 `scenario_id` 기능 추가
- ✨ 실시간 어색함 감지 (`is_awkward`)
- ✨ 조기 종료 기능
- ✨ 속마음 형식으로 평가 결과 표현
- ✨ 2단계 시나리오 (`scenario_id: 2`) 추가
- 🔧 실제 서버 주소 (`http://192.168.8.204:8000`) 명시

### v1.0.0
- 초기 릴리즈
- `/translate`, `/to-normal`, `/conversation` API

---

**문의사항이 있으시면 README.md를 참고해주세요.**
