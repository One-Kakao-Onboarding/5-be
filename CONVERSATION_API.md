# 📞 판교어 대화 평가 API

판교어를 사용하면서 사용자가 의미를 이해하는지 평가하는 대화형 AI 시스템입니다.

---

## 🎯 기능

- **판교어 대화 생성**: AI가 자연스럽게 판교어를 사용하며 대화
- **사용자 이해도 평가**: 대화 흐름을 분석하여 사용자가 판교어를 이해했는지 판단
- **자동 마무리**: 최대 5턴까지 대화 후 자동으로 마무리
- **내적 독백**: "(속으로 생각하는 말)" 형식으로 평가 결과 반영

---

## 📋 API 엔드포인트

### POST `/conversation`

대화 히스토리를 받아서 다음 AI 응답을 생성합니다.

**요청 형식:**
```json
{
  "messages": [
    {"role": "assistant", "content": "안녕하세요! 금일 미팅 준비 다 하셨어요?"},
    {"role": "user", "content": "네, 오늘 회의 준비 완료했습니다!"}
  ]
}
```

**응답 형식:**
```json
{
  "message": "좋아요! 아젠다에 대해 간단히 리뷰하고...",
  "is_ending": false,
  "turn_count": 2,
  "used_terms": [
    {
      "용어": "아젠다",
      "정의": "Agenda. 회의 안건을 의미합니다."
    }
  ],
  "understood": null
}
```

**응답 필드:**
- `message`: AI의 다음 응답
- `is_ending`: 대화가 마무리되었는지 여부
- `turn_count`: 현재까지 AI가 말한 턴 수
- `used_terms`: 이번 턴에서 사용한 판교어 목록
- `understood`: 마무리 시 사용자 이해도 (true/false/null)

---

## 🎮 사용 예시

### 예시 1: 일반 대화

```bash
curl -X POST http://localhost:8000/conversation \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "assistant", "content": "안녕하세요! 금일 미팅 준비 다 하셨어요?"},
      {"role": "user", "content": "네, 오늘 회의 준비 완료했습니다!"}
    ]
  }'
```

**응답:**
```json
{
  "message": "좋아요! 아젠다에 대해 간단히 리뷰하고, 컨콜로 팀원들과 확인해보면 좋겠네요.",
  "is_ending": false,
  "turn_count": 2,
  "used_terms": [{"용어": "아젠다", "정의": "Agenda. 회의 안건을 의미합니다."}],
  "understood": null
}
```

### 예시 2: 마무리 대화 (5턴 도달)

**요청:**
```json
{
  "messages": [
    {"role": "assistant", "content": "안녕하세요! 금일 스탠드업 미팅 참석하실 거죠?"},
    {"role": "user", "content": "네, 오늘 회의 참석할게요!"},
    {"role": "assistant", "content": "좋아요! 오늘 아젠다가 어떤 건지 체크해보세요."},
    {"role": "user", "content": "회의 안건도 미리 공유해 주시면 감사하겠습니다."},
    {"role": "assistant", "content": "회의 안건은 오늘 아침에 공유해드릴게요!"},
    {"role": "user", "content": "네, 잘 받았습니다."},
    {"role": "assistant", "content": "회의실에서 뵙겠습니다!"},
    {"role": "user", "content": "알겠습니다!"}
  ]
}
```

**응답:**
```json
{
  "message": "알겠어요! 그럼 금일 회의에서 뵙겠습니다. (아, 이 친구 판교어를 제대로 이해하고 있네! 소통이 정말 편하다~)",
  "is_ending": true,
  "turn_count": 5,
  "used_terms": [],
  "understood": true
}
```

---

## 🔄 대화 흐름

### 1-4턴: 일반 대화
- AI가 자연스럽게 판교어를 포함하여 대화
- RAG를 활용해 적절한 판교어 선택
- 사용된 판교어는 `used_terms`에 포함

### 5턴: 자동 마무리
- 사용자 이해도 평가 실행
- 대화 흐름 분석
- 마무리 메시지 생성

### 마무리 형식
```
일반 대화 + (속으로 생각하는 말)
```

**이해함:**
```
"알겠어요! 금일 회의에서 뵙겠습니다. (아, 이 친구 판교어를 제대로 이해하고 있네! 소통이 정말 편하다~)"
```

**이해 못함:**
```
"알겠습니다. 금일 회의 잘 부탁드려요. (음... 판교어를 잘 이해하지 못한 것 같은데, 다음에는 좀 더 쉽게 설명해야겠다.)"
```

---

## 📊 평가 기준

AI는 다음을 고려하여 사용자 이해도를 평가합니다:

✅ **이해함으로 판단:**
- 사용자 응답이 대화 맥락에 자연스러움
- 판교어의 의미를 파악한 것으로 보이는 답변
- 적절한 후속 질문이나 답변

❌ **이해 못함으로 판단:**
- 대화 흐름이 어색함
- 판교어의 의미를 잘못 이해한 듯한 답변
- 관련 없는 응답

---

## 💡 사용 팁

### 1. 대화 시작
첫 메시지는 AI가 판교어를 포함하여 시작하는 것을 권장:
```json
{"role": "assistant", "content": "안녕하세요! 금일 미팅 준비 다 하셨어요?"}
```

### 2. 메시지 순서
- 마지막 메시지는 항상 `user`여야 함
- AI가 응답을 생성할 차례여야 함

### 3. 턴 카운트 확인
- `turn_count`로 현재 진행 상황 확인
- 5에 가까워지면 곧 마무리됨을 인지

### 4. 마무리 처리
- `is_ending: true`이면 대화 종료
- `understood` 필드로 평가 결과 확인

---

## 🚀 Python 예시

```python
import requests

API_URL = "http://localhost:8000"

messages = [
    {"role": "assistant", "content": "안녕하세요! 금일 미팅 준비 다 하셨어요?"}
]

while True:
    # 사용자 입력
    user_input = input("사용자: ")
    messages.append({"role": "user", "content": user_input})

    # AI 응답 요청
    response = requests.post(
        f"{API_URL}/conversation",
        json={"messages": messages},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"AI: {data['message']}")

        # 메시지 추가
        messages.append({"role": "assistant", "content": data['message']})

        # 마무리 확인
        if data['is_ending']:
            if data['understood']:
                print("\n✅ 판교어를 잘 이해하셨네요!")
            else:
                print("\n❌ 판교어를 좀 더 공부해보세요!")
            break

        # 사용된 판교어 표시
        if data['used_terms']:
            print(f"  💡 판교어: {[t['용어'] for t in data['used_terms']]}")
```

---

## 🧪 테스트

```bash
# 간단한 테스트
python3 simple_conv_test.py

# 전체 대화 테스트
python3 test_conversation.py
```

---

## 🎯 특징

1. **RAG 기반**: 602개 판교어 용어 사전 활용
2. **자연스러운 대화**: 억지로 판교어를 넣지 않음
3. **지능형 평가**: 정확한 의미 언급 없이도 이해도 평가
4. **자동 마무리**: 5턴 또는 적절한 시점에 종료

---

## ⚠️ 주의사항

- 마지막 메시지는 항상 `user`여야 함
- 최대 5턴까지만 진행
- OpenAI API 사용으로 비용 발생
- 응답 시간: 3-5초 소요

---

즐거운 판교어 학습 되세요! 🏢✨
