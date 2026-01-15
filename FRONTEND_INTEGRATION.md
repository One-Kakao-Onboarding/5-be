# 판교어 대화 API - 프론트엔드 연동 가이드

## 📋 기본 정보

```
엔드포인트: POST /conversation
URL: http://localhost:8000/conversation
Content-Type: application/json
```

---

## 🔄 응답 구조

```typescript
interface ConversationResponse {
  message: string;              // AI 답변 (속마음 포함)
  is_ending: boolean;           // 대화 종료 여부
  turn_count: number;           // 현재 턴 수
  used_terms: Array<{           // 사용된 판교어 목록
    용어: string;
    정의: string;
  }>;
  understood: boolean | null;   // 이해도 (성공: true, 실패: false, 진행중: null)
  is_awkward: boolean | null;   // 어색한 답변 여부
}
```

---

## 🎯 성공/실패 판단 로직

### ✅ 성공 케이스
```javascript
if (data.is_ending === true && data.understood === true) {
  // 🎉 5턴 완료 + 사용자가 판교어를 잘 이해함
  showSuccessMessage("판교어를 완벽하게 이해하셨네요! 🎉");
}
```

### ❌ 실패 케이스
```javascript
if (data.is_ending === true && data.understood === false) {
  // 😢 조기 종료 또는 5턴 완료했지만 이해도 부족
  showFailureMessage("판교어 학습이 좀 더 필요해요 😢");
}
```

### 🔄 진행 중
```javascript
if (data.is_ending === false) {
  // 대화 계속 진행
  console.log(`진행 중: ${data.turn_count}/5 턴`);

  // 실시간 피드백
  if (data.is_awkward === true) {
    showWarning("방금 답변이 조금 어색했어요! AI가 불편해하는 것 같아요 ⚠️");
  }
}
```

---

## 💻 React 컴포넌트 예시

### 기본 구현

```jsx
import { useState } from 'react';

function PangyoConversation() {
  const [messages, setMessages] = useState([
    {role: "assistant", content: "안녕하세요! 금일 스탠드업 미팅 참석하실 거죠?"}
  ]);
  const [userInput, setUserInput] = useState("");
  const [isEnded, setIsEnded] = useState(false);
  const [result, setResult] = useState(null); // 'success' | 'failure' | null
  const [loading, setLoading] = useState(false);
  const [turnCount, setTurnCount] = useState(1);

  const handleSend = async () => {
    if (!userInput.trim()) return;

    // 사용자 메시지 추가
    const newMessages = [
      ...messages,
      {role: "user", content: userInput}
    ];
    setMessages(newMessages);
    setUserInput("");
    setLoading(true);

    try {
      const response = await fetch('http://localhost:8000/conversation', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({messages: newMessages})
      });

      const data = await response.json();

      // AI 응답 추가
      setMessages([...newMessages, {role: "assistant", content: data.message}]);
      setTurnCount(data.turn_count);

      // 🎯 성공/실패 판단
      if (data.is_ending) {
        setIsEnded(true);

        if (data.understood === true) {
          setResult('success');
        } else if (data.understood === false) {
          setResult('failure');
        }
      }

      // 실시간 피드백
      if (data.is_awkward && !data.is_ending) {
        alert("⚠️ 방금 답변이 조금 어색했어요!");
      }

    } catch (error) {
      console.error('Error:', error);
      alert('오류가 발생했습니다.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>판교어 대화 학습</h2>

      {/* 진행 상황 */}
      <div>
        {!isEnded && <p>진행: {turnCount}/5 턴</p>}
      </div>

      {/* 대화 내역 */}
      <div className="chat-container">
        {messages.map((msg, idx) => (
          <div key={idx} className={msg.role}>
            <strong>{msg.role === 'assistant' ? 'AI' : '나'}:</strong> {msg.content}
          </div>
        ))}
      </div>

      {/* 결과 표시 */}
      {isEnded && (
        <div className="result-container">
          {result === 'success' ? (
            <div className="success">
              <h3>🎉 성공!</h3>
              <p>판교어를 완벽하게 이해하셨네요!</p>
            </div>
          ) : (
            <div className="failure">
              <h3>😢 아쉬워요</h3>
              <p>판교어 학습이 좀 더 필요해요!</p>
            </div>
          )}
        </div>
      )}

      {/* 입력 폼 */}
      {!isEnded && (
        <div>
          <input
            type="text"
            value={userInput}
            onChange={(e) => setUserInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSend()}
            placeholder="답변을 입력하세요..."
            disabled={loading}
          />
          <button onClick={handleSend} disabled={loading}>
            {loading ? '전송 중...' : '전송'}
          </button>
        </div>
      )}
    </div>
  );
}

export default PangyoConversation;
```

---

## 🎨 UI/UX 권장사항

### 1. 실시간 피드백 표시

```jsx
// 어색한 답변 시 즉시 알림
{data.is_awkward && !data.is_ending && (
  <div className="warning-banner">
    ⚠️ AI가 조금 불편해하는 것 같아요. 판교어를 이해하지 못한 것 같아요!
  </div>
)}
```

### 2. 진행 바

```jsx
<div className="progress-bar">
  <div style={{width: `${(turnCount / 5) * 100}%`}} />
</div>
<p>{turnCount}/5 턴</p>
```

### 3. 판교어 힌트

```jsx
{data.used_terms && data.used_terms.length > 0 && (
  <div className="terms-hint">
    <h4>📚 방금 사용된 판교어:</h4>
    <ul>
      {data.used_terms.map((term, idx) => (
        <li key={idx}>
          <strong>{term.용어}</strong>: {term.정의}
        </li>
      ))}
    </ul>
  </div>
)}
```

### 4. 최종 결과 화면

```jsx
{isEnded && (
  <div className={`result ${result}`}>
    {result === 'success' ? (
      <>
        <div className="icon">🎉</div>
        <h2>축하합니다!</h2>
        <p>판교어를 {turnCount}턴 만에 완벽하게 이해하셨네요!</p>
        <button onClick={restart}>다시 시작</button>
      </>
    ) : (
      <>
        <div className="icon">😢</div>
        <h2>아쉬워요</h2>
        <p>판교어 이해에 어려움이 있었어요.</p>
        <p>다시 도전해보시겠어요?</p>
        <button onClick={restart}>다시 시작</button>
      </>
    )}
  </div>
)}
```

---

## 📊 상태 관리 (Redux/Zustand 예시)

```typescript
interface ConversationState {
  messages: Message[];
  isEnded: boolean;
  result: 'success' | 'failure' | null;
  turnCount: number;
  loading: boolean;
}

const useConversationStore = create<ConversationState>((set) => ({
  messages: [{role: "assistant", content: "안녕하세요!"}],
  isEnded: false,
  result: null,
  turnCount: 1,
  loading: false,

  sendMessage: async (userMessage: string) => {
    // 구현...
  },

  checkResult: (data: ConversationResponse) => {
    if (data.is_ending) {
      set({
        isEnded: true,
        result: data.understood === true ? 'success' : 'failure'
      });
    }
  }
}));
```

---

## 🔍 디버깅 팁

### 콘솔에서 상태 확인

```javascript
console.log('📊 대화 상태:', {
  isEnding: data.is_ending,
  understood: data.understood,
  isAwkward: data.is_awkward,
  turnCount: data.turn_count,
  result: data.is_ending
    ? (data.understood ? '✅ 성공' : '❌ 실패')
    : '🔄 진행 중'
});
```

---

## ⚠️ 주의사항

1. **messages 배열 유지**: 전체 대화 내역을 계속 유지해야 함
2. **AI 응답 추가**: API 응답 받은 후 반드시 messages에 추가
3. **is_ending 체크**: 종료 시 입력 폼 비활성화
4. **타임아웃**: 최소 30초 이상 설정 권장

```javascript
const response = await fetch(url, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({messages}),
  signal: AbortSignal.timeout(30000) // 30초
});
```

---

## 🎯 완전한 흐름도

```
시작
  ↓
AI 첫 메시지 (턴 1)
  ↓
사용자 입력
  ↓
API 호출
  ↓
is_ending === false?
  ├─ Yes → is_awkward 체크 → 다음 턴 계속
  └─ No → understood 체크
           ├─ true → 🎉 성공 화면
           └─ false → 😢 실패 화면
```

---

## 📞 예제 프로젝트

전체 예제 코드는 다음 파일을 참고하세요:
- `test_successful_conversation.py` - 성공 케이스
- `test_early_termination.py` - 실패 케이스 (조기 종료)
- `test_awkward_response.py` - 실시간 피드백

---

**버전**: 1.0.0
**최종 업데이트**: 2026-01-15
