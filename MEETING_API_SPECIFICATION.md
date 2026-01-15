# 판교어 회의 대화 및 회의록 평가 API - 프론트엔드 명세서

**버전**: 1.0.0
**최종 업데이트**: 2026-01-15

**서버 주소**:
- **실제 서버**: `http://192.168.8.204:8000` ⭐
- **로컬 개발**: `http://localhost:8000`

---

## 📋 목차

1. [기본 정보](#기본-정보)
2. [API 1: 회의 대화 생성](#api-1-회의-대화-생성)
3. [API 2: 회의록 평가](#api-2-회의록-평가)
4. [에러 처리](#에러-처리)
5. [React 통합 예제](#react-통합-예제)
6. [전체 플로우 예제](#전체-플로우-예제)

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

fetch(`${API_BASE_URL}/generate-meeting`, {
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

fetch(`${API_CONFIG.BASE_URL}/generate-meeting`, {
  method: 'POST',
  // ...
});
```

### 타임아웃 권장사항

- `/generate-meeting`: 60초 이상 (GPT로 대화 생성 시간 필요)
- `/evaluate-minutes`: 60초 이상 (GPT로 평가 분석 시간 필요)

---

## API 1: 회의 대화 생성

판교어가 **과하게 많이 사용된** 회의 대화를 자동 생성합니다. 유저는 이 회의 대화를 읽고 회의록을 작성합니다.

### 엔드포인트

```
POST /generate-meeting
```

### 요청 형식

#### Headers

```
Content-Type: application/json
```

#### Request Body

```json
{
  "scenario_id": 1,
  "turn_count": 4
}
```

#### 필드 설명

| 필드 | 타입 | 필수 | 설명 | 기본값 |
|------|------|------|------|--------|
| `scenario_id` | `integer` | ❌ | 회의 시나리오 ID (1, 2, 3 중 선택) | 1 |
| `turn_count` | `integer` | ❌ | 대화 턴 수 (3~6 사이) | 4 |

#### 시나리오 종류

| scenario_id | 회의 주제 | 설명 |
|-------------|----------|------|
| 1 | 신규 프로젝트 킥오프 회의 | 신규 모바일 앱 개발 프로젝트 시작을 위한 킥오프 미팅 |
| 2 | 스프린트 리뷰 회의 | 2주 스프린트 완료 후 진행 상황 공유 및 다음 스프린트 계획 |
| 3 | 제품 릴리즈 계획 회의 | 다음 분기 제품 릴리즈를 위한 일정 및 준비사항 논의 |

### 응답 형식

#### 성공 응답 (200 OK)

```json
{
  "scenario": "신규 프로젝트 킥오프 회의",
  "context": "신규 모바일 앱 개발 프로젝트 시작을 위한 킥오프 미팅",
  "dialogue": [
    {
      "speaker": "직원A",
      "message": "신규 모바일 앱 개발 프로젝트 킥오프를 위해 스프린트 계획을 수립해야 할 것 같은데, PO와 함께 백로그를 정리하는 게 좋겠어요."
    },
    {
      "speaker": "직원B",
      "message": "맞아요, 그래서 명일까지 TF 회의를 열어줘야 할 것 같습니다. 각 메이커들이 아이디어를 공유하고 데드라인을 설정해야 해요."
    }
  ],
  "used_terms": [
    {
      "용어": "스프린트",
      "정의": "Sprint. 단기간에 집중해 프로젝트를 완료하는 업무 수행 방식입니다."
    },
    {
      "용어": "PO",
      "정의": "Product Owner. 프로덕트에 오너십을 갖고 있는 관리자를 의미합니다."
    }
  ],
  "key_points": [
    "스프린트 계획 수립 및 백로그 정리 필요",
    "명일 TF 회의를 통해 초기 스쿼드 구성 및 역할 분배",
    "Agile 방식을 통해 빠른 시제품 출시 계획"
  ],
  "turn_count": 4
}
```

#### 필드 설명

| 필드 | 타입 | 설명 |
|------|------|------|
| `scenario` | `string` | 회의 제목 |
| `context` | `string` | 회의 상황 설명 |
| `dialogue` | `array` | 2명의 대화 내용 배열 |
| `dialogue[].speaker` | `string` | 발언자 (직원A 또는 직원B) |
| `dialogue[].message` | `string` | 발언 내용 (판교어 포함) |
| `used_terms` | `array` | 대화에 사용된 판교어 목록 |
| `used_terms[].용어` | `string` | 판교어 용어 |
| `used_terms[].정의` | `string` | 용어 정의 및 설명 |
| `key_points` | `array` | 회의의 핵심 포인트 (회의록 평가용) |
| `turn_count` | `integer` | 실제 대화 턴 수 |

### 사용 예제

#### JavaScript/TypeScript

```javascript
const API_URL = 'http://192.168.8.204:8000';

async function generateMeeting(scenarioId = 1, turnCount = 4) {
  try {
    const response = await fetch(`${API_URL}/generate-meeting`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        scenario_id: scenarioId,
        turn_count: turnCount
      }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error('회의 생성 실패:', error);
    throw error;
  }
}

// 사용
const meeting = await generateMeeting(1, 4);
console.log('회의 제목:', meeting.scenario);
console.log('대화 턴 수:', meeting.turn_count);
console.log('핵심 포인트:', meeting.key_points);
```

#### React 예제

```jsx
import { useState } from 'react';

function MeetingGenerator() {
  const [meeting, setMeeting] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const generateMeeting = async (scenarioId) => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch('http://192.168.8.204:8000/generate-meeting', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          scenario_id: scenarioId,
          turn_count: 4
        })
      });

      if (!response.ok) {
        throw new Error('회의 생성 실패');
      }

      const data = await response.json();
      setMeeting(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>회의 대화 생성</h2>

      <div>
        <button onClick={() => generateMeeting(1)}>
          신규 프로젝트 킥오프
        </button>
        <button onClick={() => generateMeeting(2)}>
          스프린트 리뷰
        </button>
        <button onClick={() => generateMeeting(3)}>
          제품 릴리즈 계획
        </button>
      </div>

      {loading && <p>회의 생성 중...</p>}
      {error && <p className="error">{error}</p>}

      {meeting && (
        <div>
          <h3>{meeting.scenario}</h3>
          <p>{meeting.context}</p>

          <div className="dialogue">
            {meeting.dialogue.map((msg, idx) => (
              <div key={idx} className="message">
                <strong>{msg.speaker}:</strong> {msg.message}
              </div>
            ))}
          </div>

          <div className="key-points">
            <h4>핵심 포인트</h4>
            <ul>
              {meeting.key_points.map((point, idx) => (
                <li key={idx}>{point}</li>
              ))}
            </ul>
          </div>

          <div className="terms">
            <h4>사용된 판교어 ({meeting.used_terms.length}개)</h4>
            <ul>
              {meeting.used_terms.map((term, idx) => (
                <li key={idx}>
                  <strong>{term.용어}:</strong> {term.정의}
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}
    </div>
  );
}
```

---

## API 2: 회의록 평가

유저가 작성한 회의록을 평가하고 구체적인 피드백을 제공합니다.

### 엔드포인트

```
POST /evaluate-minutes
```

### 요청 형식

#### Headers

```
Content-Type: application/json
```

#### Request Body

```json
{
  "dialogue": [
    {
      "speaker": "직원A",
      "message": "회의 대화 내용..."
    },
    {
      "speaker": "직원B",
      "message": "회의 대화 내용..."
    }
  ],
  "key_points": [
    "핵심 포인트 1",
    "핵심 포인트 2",
    "핵심 포인트 3"
  ],
  "user_minutes": "유저가 작성한 회의록 전체 내용...",
  "used_terms": [
    {
      "용어": "스프린트",
      "정의": "Sprint. 단기간에 집중해 프로젝트를 완료하는 업무 수행 방식입니다."
    }
  ]
}
```

#### 필드 설명

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| `dialogue` | `array` | ✅ | 회의 대화 배열 (generate-meeting 응답의 dialogue) |
| `dialogue[].speaker` | `string` | ✅ | 발언자 |
| `dialogue[].message` | `string` | ✅ | 발언 내용 |
| `key_points` | `array[string]` | ✅ | 회의 핵심 포인트 (generate-meeting 응답의 key_points) |
| `user_minutes` | `string` | ✅ | 유저가 작성한 회의록 전체 텍스트 |
| `used_terms` | `array` | ❌ | 사용된 판교어 목록 (generate-meeting 응답의 used_terms) |

**중요**: `dialogue`, `key_points`, `used_terms`는 `/generate-meeting` API 응답을 그대로 전달하면 됩니다.

### 응답 형식

#### 성공 응답 (200 OK)

```json
{
  "is_well_written": true,
  "score": 85,
  "feedback": "회의록이 전반적으로 잘 작성되었습니다. 핵심 포인트를 모두 포함하고 있으며, 판교어를 정확히 이해하고 사용했습니다.",
  "missing_points": [],
  "misunderstood_terms": [],
  "suggestions": [
    "각 항목의 세부사항을 좀 더 구체적으로 작성하여 이해도를 높일 수 있습니다.",
    "액션 아이템의 우선순위를 명시하여 실행의 효율성을 높일 수 있습니다.",
    "회의록의 날짜와 참석자 정보를 상단에 명확히 기재하여 가독성을 향상시킬 수 있습니다."
  ]
}
```

#### FAIL 예시 (점수 70점 미만)

```json
{
  "is_well_written": false,
  "score": 45,
  "feedback": "회의록이 핵심 내용을 충분히 담지 못했습니다. 판교어 용어에 대한 이해가 부족하고, 회의록 형식이 구조화되지 않았습니다.",
  "missing_points": [
    "스프린트 계획 수립 및 백로그 정리 관련 내용이 누락되었습니다.",
    "TF 구성 및 역할 분배에 대한 언급이 없습니다."
  ],
  "misunderstood_terms": [
    "스쿼드: '팀'으로만 표현하여 정확한 의미 전달 안 됨",
    "백로그: '할 일 목록'으로 잘못 이해"
  ],
  "suggestions": [
    "회의의 핵심 포인트를 명확히 정리하여 포함시켜야 합니다.",
    "판교어 용어를 적절히 사용하여 회의의 내용을 보다 정확하게 전달해야 합니다.",
    "회의록의 형식을 구조화하여 각 항목을 명확히 구분하고 정리하는 것이 필요합니다."
  ]
}
```

#### 필드 설명

| 필드 | 타입 | 설명 |
|------|------|------|
| `is_well_written` | `boolean` | 회의록 합격 여부 (70점 이상: true, 미만: false) |
| `score` | `integer` | 점수 (0~100점) |
| `feedback` | `string` | 종합 피드백 (2-3문장) |
| `missing_points` | `array[string]` | 빠진 핵심 포인트 목록 (없으면 빈 배열) |
| `misunderstood_terms` | `array[string]` | 오해한 판교어 목록 (없으면 빈 배열) |
| `suggestions` | `array[string]` | 구체적인 개선 제안 (보통 3개) |

#### 점수 산정 기준

| 항목 | 배점 | 평가 내용 |
|------|------|----------|
| 핵심 포인트 포함 여부 | 40점 | 모든 핵심 포인트를 포함했는가? |
| 판교어 이해도 | 30점 | 판교어를 올바르게 이해하고 회의록에 반영했는가? |
| 회의록 형식과 구조 | 20점 | 회의록 형식이 적절하고 구조화되어 있는가? |
| 명확성과 간결성 | 10점 | 내용이 명확하고 간결한가? |
| **합격 기준** | **70점** | **70점 이상이면 PASS (is_well_written: true)** |

### 사용 예제

#### JavaScript/TypeScript

```javascript
const API_URL = 'http://192.168.8.204:8000';

async function evaluateMinutes(meeting, userMinutes) {
  try {
    const response = await fetch(`${API_URL}/evaluate-minutes`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        dialogue: meeting.dialogue,
        key_points: meeting.key_points,
        user_minutes: userMinutes,
        used_terms: meeting.used_terms
      }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error('평가 실패:', error);
    throw error;
  }
}

// 사용
const result = await evaluateMinutes(meeting, userMinutesText);
console.log('합격 여부:', result.is_well_written ? 'PASS' : 'FAIL');
console.log('점수:', result.score);
console.log('피드백:', result.feedback);
```

#### React 예제

```jsx
import { useState } from 'react';

function MinutesEvaluator({ meeting }) {
  const [userMinutes, setUserMinutes] = useState('');
  const [evaluation, setEvaluation] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      const response = await fetch('http://192.168.8.204:8000/evaluate-minutes', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          dialogue: meeting.dialogue,
          key_points: meeting.key_points,
          user_minutes: userMinutes,
          used_terms: meeting.used_terms
        })
      });

      if (!response.ok) {
        throw new Error('평가 실패');
      }

      const data = await response.json();
      setEvaluation(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>회의록 작성 및 평가</h2>

      <form onSubmit={handleSubmit}>
        <textarea
          value={userMinutes}
          onChange={(e) => setUserMinutes(e.target.value)}
          placeholder="회의록을 작성하세요..."
          rows={15}
          style={{ width: '100%' }}
        />
        <button type="submit" disabled={loading || !userMinutes.trim()}>
          {loading ? '평가 중...' : '제출 및 평가'}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {evaluation && (
        <div className="evaluation-result">
          <h3>평가 결과</h3>

          <div className={`result-badge ${evaluation.is_well_written ? 'pass' : 'fail'}`}>
            {evaluation.is_well_written ? '✅ PASS' : '❌ FAIL'}
          </div>

          <div className="score">
            <h4>점수: {evaluation.score}/100</h4>
          </div>

          <div className="feedback">
            <h4>종합 피드백</h4>
            <p>{evaluation.feedback}</p>
          </div>

          {evaluation.missing_points.length > 0 && (
            <div className="missing-points">
              <h4>⚠️ 빠진 핵심 포인트</h4>
              <ul>
                {evaluation.missing_points.map((point, idx) => (
                  <li key={idx}>{point}</li>
                ))}
              </ul>
            </div>
          )}

          {evaluation.misunderstood_terms.length > 0 && (
            <div className="misunderstood-terms">
              <h4>❌ 오해한 판교어</h4>
              <ul>
                {evaluation.misunderstood_terms.map((term, idx) => (
                  <li key={idx}>{term}</li>
                ))}
              </ul>
            </div>
          )}

          {evaluation.suggestions.length > 0 && (
            <div className="suggestions">
              <h4>💡 개선 제안</h4>
              <ol>
                {evaluation.suggestions.map((suggestion, idx) => (
                  <li key={idx}>{suggestion}</li>
                ))}
              </ol>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
```

---

## 에러 처리

### 공통 에러 응답

모든 API는 에러 발생 시 다음 형식으로 응답합니다:

```json
{
  "detail": "에러 메시지"
}
```

### HTTP 상태 코드

| 코드 | 의미 | 설명 |
|------|------|------|
| 200 | OK | 요청 성공 |
| 400 | Bad Request | 잘못된 요청 (필수 필드 누락, 유효하지 않은 값 등) |
| 500 | Internal Server Error | 서버 내부 오류 |

### 에러 처리 예제

```javascript
async function callAPI(url, data) {
  try {
    const response = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    });

    // HTTP 에러 체크
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || `HTTP ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    // 네트워크 오류 또는 JSON 파싱 오류
    console.error('API 호출 실패:', error.message);

    // 사용자에게 친절한 메시지 표시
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

#### /generate-meeting

```json
// scenario_id가 유효하지 않은 경우
{
  "detail": "scenario_id는 1, 2, 3 중 하나여야 합니다."
}

// turn_count가 범위를 벗어난 경우
{
  "detail": "turn_count는 3~6 사이여야 합니다."
}

// 서버 초기화 안 됨
{
  "detail": "대화 튜터가 초기화되지 않았습니다."
}
```

#### /evaluate-minutes

```json
// dialogue가 비어있는 경우
{
  "detail": "회의 대화를 입력해주세요."
}

// key_points가 비어있는 경우
{
  "detail": "핵심 포인트를 입력해주세요."
}

// user_minutes가 비어있는 경우
{
  "detail": "회의록을 입력해주세요."
}
```

---

## React 통합 예제

### 완전한 React 컴포넌트 예제

```jsx
import { useState } from 'react';

const API_URL = 'http://192.168.8.204:8000';

function MeetingMinutesApp() {
  // 상태 관리
  const [meeting, setMeeting] = useState(null);
  const [userMinutes, setUserMinutes] = useState('');
  const [evaluation, setEvaluation] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // 회의 생성
  const generateMeeting = async (scenarioId) => {
    setLoading(true);
    setError(null);
    setEvaluation(null);

    try {
      const response = await fetch(`${API_URL}/generate-meeting`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          scenario_id: scenarioId,
          turn_count: 4
        })
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail);
      }

      const data = await response.json();
      setMeeting(data);
      setUserMinutes(''); // 회의록 초기화
    } catch (err) {
      setError(`회의 생성 실패: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  // 회의록 평가
  const evaluateMinutes = async () => {
    if (!userMinutes.trim()) {
      setError('회의록을 작성해주세요.');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_URL}/evaluate-minutes`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          dialogue: meeting.dialogue,
          key_points: meeting.key_points,
          user_minutes: userMinutes,
          used_terms: meeting.used_terms
        })
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail);
      }

      const data = await response.json();
      setEvaluation(data);
    } catch (err) {
      setError(`평가 실패: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <h1>판교어 회의록 작성 평가</h1>

      {/* Step 1: 회의 시나리오 선택 */}
      <div className="step">
        <h2>Step 1: 회의 시나리오 선택</h2>
        <div className="scenario-buttons">
          <button onClick={() => generateMeeting(1)} disabled={loading}>
            신규 프로젝트 킥오프
          </button>
          <button onClick={() => generateMeeting(2)} disabled={loading}>
            스프린트 리뷰
          </button>
          <button onClick={() => generateMeeting(3)} disabled={loading}>
            제품 릴리즈 계획
          </button>
        </div>
      </div>

      {/* 로딩 및 에러 표시 */}
      {loading && <div className="loading">처리 중...</div>}
      {error && <div className="error">{error}</div>}

      {/* Step 2: 생성된 회의 표시 */}
      {meeting && (
        <div className="step">
          <h2>Step 2: 회의 내용</h2>
          <div className="meeting-info">
            <h3>{meeting.scenario}</h3>
            <p className="context">{meeting.context}</p>

            <div className="dialogue">
              <h4>💬 회의 대화</h4>
              {meeting.dialogue.map((msg, idx) => (
                <div key={idx} className="message">
                  <strong>{msg.speaker}:</strong> {msg.message}
                </div>
              ))}
            </div>

            <details>
              <summary>📚 사용된 판교어 ({meeting.used_terms.length}개)</summary>
              <ul>
                {meeting.used_terms.map((term, idx) => (
                  <li key={idx}>
                    <strong>{term.용어}:</strong> {term.정의}
                  </li>
                ))}
              </ul>
            </details>
          </div>

          {/* Step 3: 회의록 작성 */}
          <div className="minutes-editor">
            <h4>Step 3: 회의록 작성</h4>
            <textarea
              value={userMinutes}
              onChange={(e) => setUserMinutes(e.target.value)}
              placeholder="위 회의 내용을 보고 회의록을 작성하세요..."
              rows={15}
            />
            <button
              onClick={evaluateMinutes}
              disabled={loading || !userMinutes.trim()}
            >
              제출 및 평가
            </button>
          </div>
        </div>
      )}

      {/* Step 4: 평가 결과 */}
      {evaluation && (
        <div className="step">
          <h2>Step 4: 평가 결과</h2>
          <div className={`result ${evaluation.is_well_written ? 'pass' : 'fail'}`}>
            <div className="result-header">
              <span className="badge">
                {evaluation.is_well_written ? '✅ PASS' : '❌ FAIL'}
              </span>
              <span className="score">{evaluation.score}/100점</span>
            </div>

            <div className="feedback">
              <h4>종합 피드백</h4>
              <p>{evaluation.feedback}</p>
            </div>

            {evaluation.missing_points.length > 0 && (
              <div className="section missing-points">
                <h4>⚠️ 빠진 핵심 포인트</h4>
                <ul>
                  {evaluation.missing_points.map((point, idx) => (
                    <li key={idx}>{point}</li>
                  ))}
                </ul>
              </div>
            )}

            {evaluation.misunderstood_terms.length > 0 && (
              <div className="section misunderstood-terms">
                <h4>❌ 오해한 판교어</h4>
                <ul>
                  {evaluation.misunderstood_terms.map((term, idx) => (
                    <li key={idx}>{term}</li>
                  ))}
                </ul>
              </div>
            )}

            <div className="section suggestions">
              <h4>💡 개선 제안</h4>
              <ol>
                {evaluation.suggestions.map((suggestion, idx) => (
                  <li key={idx}>{suggestion}</li>
                ))}
              </ol>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default MeetingMinutesApp;
```

### CSS 스타일 예제

```css
.app-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.step {
  margin: 30px 0;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
}

.scenario-buttons {
  display: flex;
  gap: 10px;
}

.scenario-buttons button {
  padding: 12px 24px;
  font-size: 16px;
  cursor: pointer;
  border: 1px solid #007bff;
  background: white;
  color: #007bff;
  border-radius: 4px;
}

.scenario-buttons button:hover {
  background: #007bff;
  color: white;
}

.scenario-buttons button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.loading {
  text-align: center;
  padding: 20px;
  color: #007bff;
}

.error {
  padding: 15px;
  background: #fee;
  border: 1px solid #fcc;
  border-radius: 4px;
  color: #c00;
}

.dialogue {
  margin: 20px 0;
}

.message {
  padding: 10px;
  margin: 10px 0;
  background: #f8f9fa;
  border-left: 3px solid #007bff;
}

.minutes-editor textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-family: inherit;
  font-size: 14px;
}

.minutes-editor button {
  margin-top: 10px;
  padding: 12px 24px;
  background: #28a745;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}

.minutes-editor button:hover {
  background: #218838;
}

.minutes-editor button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.result {
  padding: 20px;
  border-radius: 8px;
}

.result.pass {
  background: #d4edda;
  border: 1px solid #c3e6cb;
}

.result.fail {
  background: #f8d7da;
  border: 1px solid #f5c6cb;
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.badge {
  font-size: 24px;
  font-weight: bold;
}

.score {
  font-size: 32px;
  font-weight: bold;
}

.section {
  margin: 20px 0;
  padding: 15px;
  background: white;
  border-radius: 4px;
}
```

---

## 전체 플로우 예제

### 사용자 플로우

1. **회의 시나리오 선택** → 버튼 클릭으로 `/generate-meeting` API 호출
2. **회의 대화 확인** → 생성된 회의 내용 읽기
3. **회의록 작성** → 텍스트 에어리어에 회의록 작성
4. **제출 및 평가** → `/evaluate-minutes` API 호출
5. **평가 결과 확인** → PASS/FAIL, 점수, 피드백, 개선 제안 확인

### 순서도

```
[시작]
   ↓
[시나리오 선택 (1, 2, 3)]
   ↓
[POST /generate-meeting]
   ↓
[회의 대화 표시]
   ↓
[유저가 회의록 작성]
   ↓
[POST /evaluate-minutes]
   ↓
[평가 결과 표시]
   ↓
   ├─ PASS (70점 이상) → 축하 메시지
   └─ FAIL (70점 미만) → 개선사항 제시
```

### TypeScript 타입 정의

```typescript
// types.ts

export interface MeetingDialogue {
  speaker: string;
  message: string;
}

export interface PangyoTerm {
  용어: string;
  정의: string;
}

export interface MeetingResponse {
  scenario: string;
  context: string;
  dialogue: MeetingDialogue[];
  used_terms: PangyoTerm[];
  key_points: string[];
  turn_count: number;
}

export interface EvaluationRequest {
  dialogue: MeetingDialogue[];
  key_points: string[];
  user_minutes: string;
  used_terms?: PangyoTerm[];
}

export interface EvaluationResponse {
  is_well_written: boolean;
  score: number;
  feedback: string;
  missing_points: string[];
  misunderstood_terms: string[];
  suggestions: string[];
}

// API 함수
export async function generateMeeting(
  scenarioId: 1 | 2 | 3,
  turnCount: number = 4
): Promise<MeetingResponse> {
  const response = await fetch('http://192.168.8.204:8000/generate-meeting', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      scenario_id: scenarioId,
      turn_count: turnCount
    })
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail);
  }

  return response.json();
}

export async function evaluateMinutes(
  request: EvaluationRequest
): Promise<EvaluationResponse> {
  const response = await fetch('http://192.168.8.204:8000/evaluate-minutes', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(request)
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail);
  }

  return response.json();
}
```

---

## 문의 및 지원

API 관련 문의사항이 있으시면 개발팀에 연락 주세요.

**서버 주소**: `http://192.168.8.204:8000`

**API 문서 (Swagger)**: `http://192.168.8.204:8000/docs`

---

**© 2026 판교어 변환 API - All Rights Reserved**
