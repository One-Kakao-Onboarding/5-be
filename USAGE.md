# 판교어 변환기 사용 가이드 🚀

## 현재 서버 상태 ✅

**API 서버**: `http://localhost:8000` - 실행 중
**웹 UI**: 브라우저에서 `index.html` 열림

---

## 웹 UI 사용 방법

### 1. 웹 브라우저에서 사용하기

현재 브라우저에 웹 UI가 열려있습니다. 사용 방법:

1. **입력창에 문장 입력**
   - 예: "저희 13층에서 점심 먹을까요?"
   - 예: "내일 회의실에서 미팅이 있습니다"

2. **"판교어로 변환하기" 버튼 클릭**

3. **결과 확인**
   - 변환된 판교어 문장
   - 관련 판교어 용어 10개 (유사도 포함)

### 2. 단축키
- `Enter`: 변환 실행
- `Shift + Enter`: 줄바꿈

---

## 테스트 결과 🎉

### 테스트 1
```
입력: "내일 회의실에서 미팅이 있습니다"
출력: "명일 회의실에서 아젠다가 있는 미팅이 있습니다."
```

### 테스트 2
```
입력: "나 휴게실에서 좀 쉬다 올게"
출력: "나 티클리닉에서 좀 쉬다 올게"
```

### 테스트 3
```
입력: "다음 주에 회사 전체 회의가 있어요"
출력: "금주에 타운홀미팅이 있어요"
```

---

## API 엔드포인트

### 헬스 체크
```bash
curl http://localhost:8000/health
```

### 문장 변환
```bash
curl -X POST http://localhost:8000/translate \
  -H "Content-Type: application/json" \
  -d '{"sentence": "저희 13층에서 점심 먹을까요?", "top_k": 10}'
```

### API 문서
브라우저에서: http://localhost:8000/docs

---

## 서버 관리

### 서버 로그 확인
```bash
tail -f api_server.log
```

### 서버 중지
```bash
# PID 확인
ps aux | grep "python3 api.py" | grep -v grep

# 중지
kill <PID>
```

### 서버 재시작
```bash
python3 api.py > api_server.log 2>&1 &
```

---

## 다른 사용 방법

### CLI 모드
```bash
python3 translate_cli.py
```
대화형으로 문장을 입력하면서 변환할 수 있습니다.

### Python 코드에서 사용
```python
from pangyo_translator import PangyoTranslator

translator = PangyoTranslator()
result = translator.translate_to_pangyo("내일 회의가 있어요")
print(result)
```

---

## 문제 해결

### 웹 UI에서 "API 서버에 연결할 수 없습니다" 오류
1. API 서버가 실행 중인지 확인: `curl http://localhost:8000/health`
2. 서버 재시작: `python3 api.py`

### 변환 속도가 느림
- 처음 실행 시 번역기 초기화로 약 3-5초 소요 (정상)
- 이후 요청은 2-3초 정도 소요

### 벡터 재생성
```bash
rm vectors.pkl
python3 pangyo_translator.py
```

---

## 성능 지표

- **용어 수**: 602개
- **벡터 크기**: 약 2.4MB
- **초기화 시간**: 1-2초 (벡터 로드)
- **변환 시간**: 2-3초 (검색 + GPT 호출)
- **정확도**: OpenAI Embeddings + GPT-4 기반

---

즐거운 판교어 변환 되세요! 🏢✨
