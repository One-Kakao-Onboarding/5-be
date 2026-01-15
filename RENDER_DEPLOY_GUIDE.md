# Render 배포 가이드

판교어 변환 API를 Render에 배포하는 방법입니다.

## 📋 사전 준비

1. ✅ GitHub 계정
2. ✅ Render 계정 (https://render.com - GitHub 계정으로 가입 가능)
3. ✅ OpenAI API Key (https://platform.openai.com/api-keys)

---

## 🚀 배포 방법

### Step 1: GitHub에 코드 푸시

#### 1-1. Git 초기화 (아직 안 했다면)

```bash
cd /Users/tag.me/Downloads/rag
git init
```

#### 1-2. GitHub에서 새 레포지토리 생성

1. GitHub.com 접속
2. 우측 상단 "+" → "New repository" 클릭
3. Repository name: `pangyo-translator-api` (원하는 이름)
4. Public 또는 Private 선택
5. "Create repository" 클릭

#### 1-3. 코드 푸시

```bash
# 필요한 파일만 추가
git add api.py
git add pangyo_translator.py
git add conversation_tutor.py
git add dictionary.json
git add vectors.pkl
git add requirements.txt
git add render.yaml
git add .gitignore
git add .env.example

# 커밋
git commit -m "Initial commit for Render deployment"

# GitHub 레포지토리와 연결 (YOUR_USERNAME를 본인 GitHub 아이디로 변경)
git remote add origin https://github.com/YOUR_USERNAME/pangyo-translator-api.git

# 푸시
git branch -M main
git push -u origin main
```

**중요**: `.env` 파일은 절대 푸시하지 마세요! (민감한 API 키 포함)

---

### Step 2: Render에서 배포

#### 2-1. Render 대시보드 접속

1. https://render.com 접속
2. GitHub 계정으로 로그인 (또는 회원가입)

#### 2-2. 새 Web Service 생성

1. Dashboard에서 **"New +"** 버튼 클릭
2. **"Web Service"** 선택
3. **"Connect a repository"** - GitHub 계정 연결
4. 본인의 `pangyo-translator-api` 레포지토리 선택
5. **"Connect"** 클릭

#### 2-3. 서비스 설정

다음 정보를 입력합니다:

| 항목 | 값 |
|------|-----|
| **Name** | `pangyo-translator-api` (또는 원하는 이름) |
| **Region** | Oregon (US West) - 가장 가까운 지역 선택 |
| **Branch** | `main` |
| **Root Directory** | (비워두기) |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn api:app --host 0.0.0.0 --port $PORT` |
| **Instance Type** | `Free` |

**중요**: `render.yaml` 파일이 있으면 대부분 자동으로 감지됩니다.

#### 2-4. 환경 변수 설정

**Environment Variables** 섹션에서:

1. **"Add Environment Variable"** 클릭
2. 다음 환경 변수 추가:

| Key | Value |
|-----|-------|
| `OPENAI_API_KEY` | `your_actual_openai_api_key` |
| `PYTHON_VERSION` | `3.9.18` |

**중요**: `OPENAI_API_KEY`에는 실제 OpenAI API 키를 입력하세요!

#### 2-5. 배포 시작

1. **"Create Web Service"** 버튼 클릭
2. 배포가 자동으로 시작됩니다 (5-10분 소요)
3. 로그를 확인하면서 진행 상황을 볼 수 있습니다

---

## ✅ 배포 완료 확인

### 배포 URL 확인

배포가 완료되면 다음과 같은 URL이 생성됩니다:

```
https://pangyo-translator-api.onrender.com
```

### API 테스트

#### 1. Health Check
```bash
curl https://pangyo-translator-api.onrender.com/health
```

**응답:**
```json
{"status":"ok"}
```

#### 2. 선택형 대화 생성 테스트
```bash
curl -X POST https://pangyo-translator-api.onrender.com/generate-choice-conversation \
  -H "Content-Type: application/json" \
  -d '{}'
```

#### 3. 브라우저에서 API 문서 확인
```
https://pangyo-translator-api.onrender.com/docs
```

---

## 🔧 배포 후 관리

### 환경 변수 업데이트

1. Render Dashboard → 해당 서비스 클릭
2. **"Environment"** 탭
3. 환경 변수 수정
4. **"Save Changes"** → 자동으로 재배포됨

### 로그 확인

1. Render Dashboard → 해당 서비스 클릭
2. **"Logs"** 탭에서 실시간 로그 확인

### 재배포

**자동 재배포**: GitHub에 새 커밋을 푸시하면 자동으로 재배포됩니다.

```bash
git add .
git commit -m "Update API"
git push
```

**수동 재배포**: Render Dashboard에서 "Manual Deploy" → "Deploy latest commit" 클릭

---

## ⚠️ 주의사항

### Free Plan 제한사항

Render의 **Free Plan**은 다음 제한이 있습니다:

1. **Sleep Mode**: 15분간 요청이 없으면 서버가 슬립 모드로 전환됩니다.
   - 다음 요청 시 "콜드 스타트"로 30초~1분 소요
   - 해결: Paid Plan으로 업그레이드하거나, 주기적으로 Health Check 요청

2. **월 750시간 제한**: 한 달에 750시간까지만 실행 가능

3. **속도**: Free Plan은 Paid Plan보다 느릴 수 있습니다.

### 대용량 파일 주의

- `vectors.pkl` (7.1MB) 파일이 GitHub에 푸시됩니다.
- GitHub는 100MB 미만 파일만 허용합니다. (현재는 문제없음)

---

## 🎯 프론트엔드에서 사용하기

배포된 API를 프론트엔드에서 사용:

```javascript
// config.js
export const API_BASE_URL = 'https://pangyo-translator-api.onrender.com';

// 사용 예시
async function generateConversation() {
  const response = await fetch(`${API_BASE_URL}/generate-choice-conversation`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({})
  });

  const data = await response.json();
  return data;
}
```

**중요**: 프론트엔드 코드에서 API URL을 업데이트하세요!

```javascript
// 변경 전
const API_URL = 'http://192.168.8.204:8000';

// 변경 후
const API_URL = 'https://pangyo-translator-api.onrender.com';
```

---

## 🐛 문제 해결

### 배포 실패 시

1. **Logs 확인**: Render Dashboard → Logs 탭
2. **Build 로그 확인**: 패키지 설치 오류 확인
3. **환경 변수 확인**: `OPENAI_API_KEY`가 올바르게 설정되었는지 확인

### API가 작동하지 않을 때

1. **Health Check 확인**: `/health` 엔드포인트 테스트
2. **Logs 확인**: 런타임 에러 확인
3. **Sleep Mode**: Free Plan의 경우 15분 후 슬립 모드 (첫 요청은 느림)

### CORS 오류

프론트엔드에서 CORS 오류 발생 시:
- `api.py`의 CORS 설정이 `allow_origins=["*"]`로 되어있는지 확인
- 이미 설정되어 있으므로 문제 없음

---

## 📞 지원

- Render 문서: https://render.com/docs
- GitHub Issues: 레포지토리에서 이슈 생성

---

**배포 완료! 🎉**

이제 `https://pangyo-translator-api.onrender.com`에서 API를 사용할 수 있습니다!
