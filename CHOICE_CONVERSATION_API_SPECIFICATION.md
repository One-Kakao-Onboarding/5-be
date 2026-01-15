# 판교어 선택형 대화 학습 API - 프론트엔드 명세서

**버전**: 1.0.0
**최종 업데이트**: 2026-01-15

**서버 주소**:
- **실제 서버**: `http://192.168.8.204:8000` ⭐
- **로컬 개발**: `http://localhost:8000`

---

## 📋 목차

1. [기본 정보](#기본-정보)
2. [API: 선택형 대화 생성](#api-선택형-대화-생성)
3. [에러 처리](#에러-처리)
4. [React 통합 예제](#react-통합-예제)
5. [전체 플로우 예제](#전체-플로우-예제)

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

fetch(`${API_BASE_URL}/generate-choice-conversation`, {
  method: 'POST',
  // ...
});
```

#### TypeScript

```typescript
// config.ts
export const API_CONFIG = {
  BASE_URL: 'http://192.168.8.204:8000',
  TIMEOUT: 60000,
} as const;

// 사용
import { API_CONFIG } from './config';

fetch(`${API_CONFIG.BASE_URL}/generate-choice-conversation`, {
  method: 'POST',
  // ...
});
```

### 타임아웃 권장사항

- `/generate-choice-conversation`: 60초 이상 (GPT로 대화 생성 시간 필요)

---

## API: 선택형 대화 생성

판교어를 활용한 **인터랙티브 학습용 대화**를 자동 생성합니다. 대화 중간에 3개의 선택지가 제공되며, 유저는 적절한 응답을 선택해야 합니다.

### 엔드포인트

```
POST /generate-choice-conversation
```

### 요청 형식

#### Headers

```
Content-Type: application/json
```

#### Request Body

```json
{}
```

**중요**: 이 API는 **파라미터를 받지 않습니다**. 빈 객체 `{}`만 전송하면 됩니다.

- 시나리오는 서버에서 자동으로 랜덤 선택됩니다 (3가지 상황 중 1개)
- 매번 호출할 때마다 다른 대화가 생성될 수 있습니다

### 응답 형식

#### 성공 응답 (200 OK)

```json
{
  "context": "상사가 판교어로 프로젝트 진행 상황을 물어보는 상황",
  "dialogue_before": [
    {
      "speaker": "상대방",
      "message": "이번 스프린트 진행 상황 어때요? 백로그 부분은 어떻게 처리되고 있나요?"
    },
    {
      "speaker": "나",
      "message": "현재 스프린트는 순조롭게 진행되고 있습니다! 백로그도 함께 점검 중입니다."
    },
    {
      "speaker": "상대방",
      "message": "그렇다면 이번 스쿼드의 운완수도 확인해볼 수 있을까요?"
    }
  ],
  "choices": [
    "네, 스쿼드의 운완수는 현재 70%입니다. 추가적으로 필요한 부분도 피드백 주시면 반영하겠습니다.",
    "스쿼드의 운완수는 10%입니다. 모두 마무리되면 좋겠어요.",
    "저는 스쿼드의 가방 목록을 확인해보겠습니다."
  ],
  "correct_choice_index": 0,
  "explanation": "운완수는 프로젝트의 진척도를 나타내는 지표로, 선택지1은 스쿼드의 운완수를 정확히 언급하며 추가 피드백을 요청하는 적절한 응답입니다.",
  "dialogue_after": [
    {
      "speaker": "상대방",
      "message": "좋습니다! 그러면 나머지 작업도 계속 확인해보겠습니다. 수고하세요!"
    }
  ],
  "used_terms": [
    {
      "용어": "운완수",
      "정의": "운행 완료 수의 줄임말로, 카모 여러 버티컬에서 통용되는 지표입니다."
    },
    {
      "용어": "스쿼드",
      "정의": "팀 내에 목적을 가진 서브 조직으로, 프로젝트와 미션을 성취하기 위해 직군에 상관없이 구성된 팀입니다."
    },
    {
      "용어": "백로그",
      "정의": "이번 프로젝트에서 완결되지 않은 추후 과제를 의미합니다."
    },
    {
      "용어": "스프린트",
      "정의": "Sprint. 단기간에 집중해 프로젝트를 완료하는 업무 수행 방식입니다."
    }
  ]
}
```

#### 필드 설명

| 필드 | 타입 | 설명 |
|------|------|------|
| `context` | `string` | 대화 상황 설명 (업무 요청, 프로젝트 진행, 팀 협업 중 하나) |
| `dialogue_before` | `array` | 선택 지점 이전의 대화 (보통 3개 메시지) |
| `dialogue_before[].speaker` | `string` | 발언자 ("상대방" 또는 "나") |
| `dialogue_before[].message` | `string` | 발언 내용 (판교어 포함) |
| `choices` | `array[string]` | 3개의 선택지 (정답 1개 + 오답 2개) |
| `correct_choice_index` | `integer` | 정답의 인덱스 (0, 1, 2 중 하나) |
| `explanation` | `string` | 왜 그것이 정답인지 설명 (판교어 의미와 맥락 포함) |
| `dialogue_after` | `array` | 정답 선택 후 이어지는 대화 (보통 1개 메시지) |
| `dialogue_after[].speaker` | `string` | 발언자 |
| `dialogue_after[].message` | `string` | 발언 내용 |
| `used_terms` | `array` | 대화에 사용된 판교어 목록 |
| `used_terms[].용어` | `string` | 판교어 용어 |
| `used_terms[].정의` | `string` | 용어 정의 및 설명 |

### 시나리오 종류

서버는 다음 3가지 상황 중 랜덤하게 선택합니다:

1. **업무 요청 상황**: 동료가 판교어를 사용해서 업무 요청을 하는 상황
2. **프로젝트 진행 상황**: 상사가 판교어로 프로젝트 진행 상황을 물어보는 상황
3. **팀 협업 대화**: 팀원과 판교어로 협업 관련 대화를 나누는 상황

### 사용 예제

#### JavaScript/TypeScript

```javascript
const API_URL = 'http://192.168.8.204:8000';

async function generateChoiceConversation() {
  try {
    const response = await fetch(`${API_URL}/generate-choice-conversation`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({}), // 빈 객체
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error('선택형 대화 생성 실패:', error);
    throw error;
  }
}

// 사용
const conversation = await generateChoiceConversation();
console.log('상황:', conversation.context);
console.log('선택지 개수:', conversation.choices.length);
console.log('정답 인덱스:', conversation.correct_choice_index);
```

#### Python 예제

```python
import requests

API_URL = 'http://192.168.8.204:8000'

def generate_choice_conversation():
    response = requests.post(
        f'{API_URL}/generate-choice-conversation',
        json={},
        timeout=60
    )

    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f'API 오류: {response.status_code}')

# 사용
data = generate_choice_conversation()
print(f"상황: {data['context']}")
print(f"정답: 선택지 {data['correct_choice_index'] + 1}")
```

#### React Hook 예제

```jsx
import { useState } from 'react';

function useChoiceConversation() {
  const [conversation, setConversation] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const generate = async () => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch('http://192.168.8.204:8000/generate-choice-conversation', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({})
      });

      if (!response.ok) {
        throw new Error('선택형 대화 생성 실패');
      }

      const data = await response.json();
      setConversation(data);
      return data;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  return { conversation, loading, error, generate };
}

// 사용
function MyComponent() {
  const { conversation, loading, error, generate } = useChoiceConversation();

  return (
    <div>
      <button onClick={generate} disabled={loading}>
        {loading ? '생성 중...' : '새 대화 생성'}
      </button>

      {error && <p className="error">{error}</p>}

      {conversation && (
        <div>
          <h3>{conversation.context}</h3>
          {/* 대화 및 선택지 렌더링 */}
        </div>
      )}
    </div>
  );
}
```

---

## 에러 처리

### 공통 에러 응답

에러 발생 시 다음 형식으로 응답합니다:

```json
{
  "detail": "에러 메시지"
}
```

### HTTP 상태 코드

| 코드 | 의미 | 설명 |
|------|------|------|
| 200 | OK | 요청 성공 |
| 500 | Internal Server Error | 서버 내부 오류 (대화 생성 실패 등) |

### 에러 처리 예제

```javascript
async function generateWithErrorHandling() {
  try {
    const response = await fetch('http://192.168.8.204:8000/generate-choice-conversation', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({})
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || `HTTP ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('API 호출 실패:', error.message);

    if (error.message.includes('Failed to fetch')) {
      alert('서버에 연결할 수 없습니다. 네트워크를 확인해주세요.');
    } else {
      alert(`오류: ${error.message}`);
    }

    throw error;
  }
}
```

### 주요 에러 케이스

```json
// 서버 초기화 안 됨
{
  "detail": "대화 튜터가 초기화되지 않았습니다."
}

// 대화 생성 실패 (내부 오류)
{
  "detail": "대화 생성 중 오류가 발생했습니다."
}
```

---

## React 통합 예제

### 완전한 React 컴포넌트 예제

```jsx
import { useState } from 'react';

const API_URL = 'http://192.168.8.204:8000';

function ChoiceConversationQuiz() {
  const [conversation, setConversation] = useState(null);
  const [selectedChoice, setSelectedChoice] = useState(null);
  const [showResult, setShowResult] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // 새로운 대화 생성
  const generateConversation = async () => {
    setLoading(true);
    setError(null);
    setSelectedChoice(null);
    setShowResult(false);

    try {
      const response = await fetch(`${API_URL}/generate-choice-conversation`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({})
      });

      if (!response.ok) {
        throw new Error('대화 생성 실패');
      }

      const data = await response.json();
      setConversation(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  // 선택지 선택
  const handleChoiceSelect = (index) => {
    setSelectedChoice(index);
  };

  // 답안 제출
  const handleSubmit = () => {
    if (selectedChoice === null) {
      alert('선택지를 선택해주세요.');
      return;
    }
    setShowResult(true);
  };

  // 다음 문제
  const handleNext = () => {
    generateConversation();
  };

  const isCorrect = selectedChoice === conversation?.correct_choice_index;

  return (
    <div className="quiz-container">
      <h1>판교어 선택형 대화 학습</h1>

      <button onClick={generateConversation} disabled={loading}>
        {loading ? '생성 중...' : conversation ? '다음 문제' : '시작하기'}
      </button>

      {error && <div className="error">{error}</div>}

      {conversation && (
        <div className="conversation">
          {/* 상황 설명 */}
          <div className="context">
            <h3>📝 상황</h3>
            <p>{conversation.context}</p>
          </div>

          {/* 선택 전 대화 */}
          <div className="dialogue-section">
            <h3>💬 대화</h3>
            {conversation.dialogue_before.map((msg, idx) => (
              <div key={idx} className={`message ${msg.speaker === '나' ? 'me' : 'other'}`}>
                <strong>{msg.speaker}:</strong> {msg.message}
              </div>
            ))}
          </div>

          {/* 선택지 */}
          {!showResult && (
            <div className="choices-section">
              <h3>❓ 어떻게 응답하시겠습니까?</h3>
              {conversation.choices.map((choice, idx) => (
                <div
                  key={idx}
                  className={`choice ${selectedChoice === idx ? 'selected' : ''}`}
                  onClick={() => handleChoiceSelect(idx)}
                >
                  <input
                    type="radio"
                    name="choice"
                    checked={selectedChoice === idx}
                    onChange={() => handleChoiceSelect(idx)}
                  />
                  <label>{choice}</label>
                </div>
              ))}
              <button onClick={handleSubmit} disabled={selectedChoice === null}>
                제출
              </button>
            </div>
          )}

          {/* 결과 */}
          {showResult && (
            <div className={`result ${isCorrect ? 'correct' : 'incorrect'}`}>
              <h3>{isCorrect ? '✅ 정답입니다!' : '❌ 오답입니다'}</h3>

              <div className="explanation">
                <h4>💡 정답 설명</h4>
                <p>{conversation.explanation}</p>
              </div>

              <div className="correct-answer">
                <h4>✅ 정답</h4>
                <p>{conversation.choices[conversation.correct_choice_index]}</p>
              </div>

              {/* 선택 후 대화 */}
              {isCorrect && (
                <div className="dialogue-after">
                  <h4>💬 대화 계속</h4>
                  {conversation.dialogue_after.map((msg, idx) => (
                    <div key={idx} className="message">
                      <strong>{msg.speaker}:</strong> {msg.message}
                    </div>
                  ))}
                </div>
              )}

              {/* 사용된 판교어 */}
              <details className="terms">
                <summary>📚 사용된 판교어 ({conversation.used_terms.length}개)</summary>
                <ul>
                  {conversation.used_terms.map((term, idx) => (
                    <li key={idx}>
                      <strong>{term.용어}:</strong> {term.정의}
                    </li>
                  ))}
                </ul>
              </details>

              <button onClick={handleNext}>다음 문제</button>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default ChoiceConversationQuiz;
```

### CSS 스타일 예제

```css
.quiz-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.context {
  padding: 20px;
  background: #f8f9fa;
  border-radius: 8px;
  margin: 20px 0;
}

.dialogue-section {
  margin: 20px 0;
}

.message {
  padding: 15px;
  margin: 10px 0;
  border-radius: 8px;
}

.message.me {
  background: #e3f2fd;
  margin-left: 40px;
}

.message.other {
  background: #f5f5f5;
  margin-right: 40px;
}

.choices-section {
  margin: 30px 0;
}

.choice {
  padding: 15px;
  margin: 10px 0;
  border: 2px solid #ddd;
  border-radius: 8px;
  cursor: pointer;
  display: flex;
  align-items: start;
  gap: 10px;
}

.choice:hover {
  border-color: #007bff;
  background: #f8f9fa;
}

.choice.selected {
  border-color: #007bff;
  background: #e3f2fd;
}

.choice label {
  cursor: pointer;
  flex: 1;
}

.result {
  padding: 20px;
  border-radius: 8px;
  margin: 20px 0;
}

.result.correct {
  background: #d4edda;
  border: 2px solid #c3e6cb;
}

.result.incorrect {
  background: #f8d7da;
  border: 2px solid #f5c6cb;
}

.explanation {
  margin: 20px 0;
  padding: 15px;
  background: white;
  border-radius: 4px;
}

.correct-answer {
  margin: 20px 0;
  padding: 15px;
  background: white;
  border-radius: 4px;
  border-left: 4px solid #28a745;
}

.dialogue-after {
  margin: 20px 0;
  padding: 15px;
  background: white;
  border-radius: 4px;
}

.terms {
  margin: 20px 0;
  padding: 15px;
  background: white;
  border-radius: 4px;
}

.terms ul {
  list-style: none;
  padding: 0;
}

.terms li {
  padding: 8px 0;
  border-bottom: 1px solid #eee;
}

.terms li:last-child {
  border-bottom: none;
}

button {
  padding: 12px 24px;
  background: #007bff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
  margin: 10px 5px;
}

button:hover {
  background: #0056b3;
}

button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.error {
  padding: 15px;
  background: #fee;
  border: 1px solid #fcc;
  border-radius: 4px;
  color: #c00;
  margin: 10px 0;
}
```

---

## 전체 플로우 예제

### 사용자 플로우

1. **대화 생성 요청** → "시작하기" 버튼 클릭
2. **대화 표시** → 상황 설명 + 대화 내용 읽기
3. **선택지 선택** → 3개 중 1개 선택
4. **제출** → "제출" 버튼 클릭
5. **결과 확인** → 정답/오답 + 설명 + 판교어 목록 확인
6. **다음 문제** → "다음 문제" 버튼으로 새로운 대화 생성

### 순서도

```
[시작]
   ↓
[POST /generate-choice-conversation (빈 객체)]
   ↓
[대화 표시: 상황 + 대화 + 3개 선택지]
   ↓
[유저가 선택지 선택]
   ↓
[제출 버튼 클릭]
   ↓
   ├─ 정답 → ✅ 축하 + 설명 + 선택 후 대화
   └─ 오답 → ❌ 오답 + 설명 + 정답 표시
   ↓
[다음 문제 버튼]
   ↓
[처음으로]
```

### TypeScript 타입 정의

```typescript
// types.ts

export interface DialogueMessage {
  speaker: string;
  message: string;
}

export interface PangyoTerm {
  용어: string;
  정의: string;
}

export interface ChoiceConversationResponse {
  context: string;
  dialogue_before: DialogueMessage[];
  choices: string[];
  correct_choice_index: number;
  explanation: string;
  dialogue_after: DialogueMessage[];
  used_terms: PangyoTerm[];
}

// API 함수
export async function generateChoiceConversation(): Promise<ChoiceConversationResponse> {
  const response = await fetch('http://192.168.8.204:8000/generate-choice-conversation', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({})
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'API 오류');
  }

  return response.json();
}
```

### AI 연동 예제 (프론트엔드에서 AI 사용 시)

프론트엔드에서 AI를 사용해 사용자 응답을 분석하거나 힌트를 제공하는 경우:

```javascript
// AI를 활용한 힌트 제공 예제
async function getHintForUser(conversation, userThinking) {
  // 사용자가 어려워하는 경우 힌트 제공
  const usedTermsText = conversation.used_terms
    .map(t => `${t.용어}: ${t.정의}`)
    .join('\n');

  const prompt = `
다음은 판교어를 사용한 대화입니다:

${conversation.dialogue_before.map(m => `${m.speaker}: ${m.message}`).join('\n')}

사용된 판교어:
${usedTermsText}

사용자의 생각: "${userThinking}"

사용자에게 판교어의 의미를 이해하도록 힌트를 제공해주세요. (답을 직접 알려주지 말고 방향만 제시)
  `;

  // AI API 호출 (예: OpenAI, Claude 등)
  const hint = await callAI(prompt);
  return hint;
}
```

---

## 실제 응답 예시

### 예시 1: 업무 요청 상황

**요청:**
```bash
POST /generate-choice-conversation
Body: {}
```

**응답:**
```json
{
  "context": "동료가 판교어를 사용해서 업무 요청을 하는 상황",
  "dialogue_before": [
    {
      "speaker": "상대방",
      "message": "다음주에 있을 컨퍼런스의 아젠다를 작일까지 제출해야 하니, 리포트 작성해줄 수 있어?"
    },
    {
      "speaker": "나",
      "message": "네, 알겠습니다. 리포트를 준비하겠습니다."
    },
    {
      "speaker": "상대방",
      "message": "그리고 영업일 기준으로 다음 주 수요일까지 최종본을 제출해줄 수 있을까?"
    }
  ],
  "choices": [
    "네, 다음 주 수요일까지 최종본을 준비해드리겠습니다.",
    "수요일이요? 그럼 금일 저녁에 작성해서 보내드릴게요.",
    "영업일이 뭐죠? 요즘은 매일 출근하니까 상관없지 않나요?"
  ],
  "correct_choice_index": 0,
  "explanation": "상대방이 영업일 기준으로 다음 주 수요일까지 최종본 제출을 요청했기 때문에, 선택지1은 그 요청을 제대로 이해하고 응답한 것입니다.",
  "dialogue_after": [
    {
      "speaker": "상대방",
      "message": "좋아, 그럼 수요일에 확인할게! 고마워!"
    }
  ],
  "used_terms": [
    {
      "용어": "금일",
      "정의": "오늘을 의미합니다."
    },
    {
      "용어": "아젠다",
      "정의": "Agenda. 회의 안건을 의미합니다."
    },
    {
      "용어": "영업일",
      "정의": "업체가 실제로 문을 열고 영업하는 날입니다."
    },
    {
      "용어": "작일",
      "정의": "어제'와 같은 말입니다. (작일 - 금일 - 명일)"
    },
    {
      "용어": "컨퍼런스",
      "정의": "Conference. 특정 주제에 관해 사람들이 모여 토론하는 대규모 회의나 모임입니다."
    }
  ]
}
```

### 예시 2: 프로젝트 진행 상황

**요청:**
```bash
POST /generate-choice-conversation
Body: {}
```

**응답:**
```json
{
  "context": "상사가 판교어로 프로젝트 진행 상황을 물어보는 상황",
  "dialogue_before": [
    {
      "speaker": "상대방",
      "message": "이번 스프린트 진행 상황 어때요? 백로그 부분은 어떻게 처리되고 있나요?"
    },
    {
      "speaker": "나",
      "message": "현재 스프린트는 순조롭게 진행되고 있습니다! 백로그도 함께 점검 중입니다."
    },
    {
      "speaker": "상대방",
      "message": "그렇다면 이번 스쿼드의 운완수도 확인해볼 수 있을까요?"
    }
  ],
  "choices": [
    "네, 스쿼드의 운완수는 현재 70%입니다. 추가적으로 필요한 부분도 피드백 주시면 반영하겠습니다.",
    "스쿼드의 운완수는 10%입니다. 모두 마무리되면 좋겠어요.",
    "저는 스쿼드의 가방 목록을 확인해보겠습니다."
  ],
  "correct_choice_index": 0,
  "explanation": "운완수는 프로젝트의 진척도를 나타내는 지표로, 선택지1은 스쿼드의 운완수를 정확히 언급하며 추가 피드백을 요청하는 적절한 응답입니다.",
  "dialogue_after": [
    {
      "speaker": "상대방",
      "message": "좋습니다! 그러면 나머지 작업도 계속 확인해보겠습니다. 수고하세요!"
    }
  ],
  "used_terms": [
    {
      "용어": "운완수",
      "정의": "운행 완료 수의 줄임말로, 카모 여러 버티컬에서 통용되는 지표입니다."
    },
    {
      "용어": "스쿼드",
      "정의": "팀 내에 목적을 가진 서브 조직으로, 프로젝트와 미션을 성취하기 위해 직군에 상관없이 구성된 팀입니다."
    },
    {
      "용어": "백로그",
      "정의": "이번 프로젝트에서 완결되지 않은 추후 과제를 의미합니다."
    },
    {
      "용어": "스프린트",
      "정의": "Sprint. 단기간에 집중해 프로젝트를 완료하는 업무 수행 방식입니다."
    },
    {
      "용어": "피드백",
      "정의": "F/B, Feedback. 작업한 일의 결과에 대해 평가나 의견, 조언을 주는 것입니다."
    }
  ]
}
```

---

## 학습 시나리오 설계 팁

### 게이미피케이션 요소

1. **점수 시스템**: 연속 정답 횟수 추적
2. **타이머**: 제한 시간 내 선택 (선택사항)
3. **힌트 기능**: 판교어 정의 미리보기 (패널티 적용 가능)
4. **진행률**: 학습한 판교어 개수 추적

### UI/UX 권장사항

1. **대화 형식**: 메신저 UI 스타일로 친근하게
2. **시각적 피드백**: 정답/오답 시 애니메이션 효과
3. **판교어 강조**: 대화 중 판교어에 하이라이트 또는 밑줄
4. **설명 표시**: 선택 후 판교어 정의를 팝업 또는 툴팁으로 제공
5. **모바일 최적화**: 터치 인터랙션 고려

### 학습 효과 측정

```javascript
// 학습 진행 상황 추적 예제
const learningProgress = {
  totalQuestions: 0,
  correctAnswers: 0,
  learnedTerms: new Set(),
  weakTerms: [],
};

function updateProgress(conversation, isCorrect) {
  learningProgress.totalQuestions++;

  if (isCorrect) {
    learningProgress.correctAnswers++;
  }

  // 사용된 판교어 추가
  conversation.used_terms.forEach(term => {
    learningProgress.learnedTerms.add(term.용어);
  });

  // 틀린 경우 약한 용어로 표시
  if (!isCorrect) {
    const mainTerm = conversation.used_terms[0]?.용어;
    if (mainTerm && !learningProgress.weakTerms.includes(mainTerm)) {
      learningProgress.weakTerms.push(mainTerm);
    }
  }

  // 정확도 계산
  const accuracy = (learningProgress.correctAnswers / learningProgress.totalQuestions * 100).toFixed(1);
  console.log(`정확도: ${accuracy}%, 학습한 용어: ${learningProgress.learnedTerms.size}개`);
}
```

---

## 문의 및 지원

API 관련 문의사항이 있으시면 개발팀에 연락 주세요.

**서버 주소**: `http://192.168.8.204:8000`

**API 문서 (Swagger)**: `http://192.168.8.204:8000/docs`

---

**© 2026 판교어 변환 API - All Rights Reserved**
