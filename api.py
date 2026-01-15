#!/usr/bin/env python3
"""판교어 변환 웹 API"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from pangyo_translator import PangyoTranslator
from conversation_tutor import PangyoConversationTutor
import uvicorn

app = FastAPI(title="판교어 변환 API", description="일반 문장을 판교어로 변환하는 API")

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 전역 인스턴스
translator = None
tutor = None

class TranslateRequest(BaseModel):
    sentence: str
    top_k: int = 10

class TranslateResponse(BaseModel):
    original: str
    translated: str
    changes: str
    similar_terms: list

class ToNormalRequest(BaseModel):
    sentence: str

class ToNormalResponse(BaseModel):
    original: str
    translated: str
    changes: str
    found_terms: list
    message: str

class Message(BaseModel):
    role: str  # "user" or "assistant"
    content: str

class ConversationRequest(BaseModel):
    messages: list[Message]
    scenario_id: Optional[int] = 0

class ConversationResponse(BaseModel):
    message: str
    is_ending: bool
    turn_count: int
    used_terms: list = []
    understood: Optional[bool] = None
    is_awkward: Optional[bool] = None

class MeetingDialogueMessage(BaseModel):
    speaker: str
    message: str

class GenerateMeetingRequest(BaseModel):
    scenario_id: int = 1
    turn_count: int = 4

class GenerateMeetingResponse(BaseModel):
    scenario: str
    context: str
    dialogue: list[MeetingDialogueMessage]
    used_terms: list
    key_points: list
    turn_count: int

class EvaluateMinutesRequest(BaseModel):
    dialogue: list[dict]  # [{speaker: str, message: str}]
    key_points: list[str]
    user_minutes: str
    used_terms: list = []

class EvaluateMinutesResponse(BaseModel):
    is_well_written: bool
    score: int
    feedback: str
    missing_points: list[str]
    misunderstood_terms: list[str]
    suggestions: list[str]

class DialogueMessage(BaseModel):
    speaker: str
    message: str

class GenerateChoiceConversationResponse(BaseModel):
    context: str
    dialogue_before: list[DialogueMessage]
    choices: list[str]
    correct_choice_index: int
    explanation: str
    dialogue_after: list[DialogueMessage]
    used_terms: list

@app.on_event("startup")
async def startup_event():
    """앱 시작 시 번역기 초기화"""
    global translator, tutor
    print("번역기 초기화 중...")
    translator = PangyoTranslator()
    print("번역기 초기화 완료!")
    print("대화 튜터 초기화 중...")
    tutor = PangyoConversationTutor()
    print("대화 튜터 초기화 완료!")

@app.get("/")
async def root():
    """API 루트"""
    return {
        "message": "판교어 변환 API",
        "endpoints": {
            "/translate": "POST - 일반어를 판교어로 변환",
            "/to-normal": "POST - 판교어를 일반어로 변환",
            "/conversation": "POST - 판교어 대화 평가 (최대 5턴)",
            "/generate-meeting": "POST - 판교어가 많이 사용된 회의 대화 생성 (회의록 작성 평가용)",
            "/evaluate-minutes": "POST - 유저가 작성한 회의록 평가 및 피드백 제공",
            "/generate-choice-conversation": "POST - 판교어 선택형 대화 생성 (3개 선택지 제공)",
            "/health": "GET - 헬스 체크"
        }
    }

@app.get("/health")
async def health():
    """헬스 체크"""
    return {"status": "ok"}

@app.post("/translate", response_model=TranslateResponse)
async def translate(request: TranslateRequest):
    """문장을 판교어로 변환"""
    try:
        if not translator:
            raise HTTPException(status_code=500, detail="번역기가 초기화되지 않았습니다.")

        if not request.sentence or not request.sentence.strip():
            raise HTTPException(status_code=400, detail="문장을 입력해주세요.")

        # 유사 용어 검색
        similar_terms = translator.search_similar_terms(request.sentence, top_k=request.top_k)

        # 판교어로 변환
        result = translator.translate_to_pangyo(request.sentence)

        return TranslateResponse(
            original=result['original'],
            translated=result['translated'],
            changes=result['changes'],
            similar_terms=similar_terms
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/to-normal", response_model=ToNormalResponse)
async def to_normal(request: ToNormalRequest):
    """판교어를 일반어로 변환"""
    try:
        if not translator:
            raise HTTPException(status_code=500, detail="번역기가 초기화되지 않았습니다.")

        if not request.sentence or not request.sentence.strip():
            raise HTTPException(status_code=400, detail="문장을 입력해주세요.")

        # 판교어를 일반어로 변환
        result = translator.translate_to_normal(request.sentence)

        return ToNormalResponse(
            original=result['original'],
            translated=result['translated'],
            changes=result['changes'],
            found_terms=result['found_terms'],
            message=result['message']
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/conversation", response_model=ConversationResponse)
async def conversation(request: ConversationRequest):
    """판교어 대화 평가 및 다음 응답 생성"""
    try:
        if not tutor:
            raise HTTPException(status_code=500, detail="대화 튜터가 초기화되지 않았습니다.")

        # scenario_id가 1 또는 2이면 빈 배열 허용 (첫 메시지로 사용 가능)
        if not request.messages and request.scenario_id not in [1, 2]:
            raise HTTPException(status_code=400, detail="대화 내역을 입력해주세요.")

        # 메시지를 딕셔너리 리스트로 변환
        messages_dict = [
            {"role": msg.role, "content": msg.content}
            for msg in request.messages
        ]

        # 시나리오 기반 정해진 응답
        if request.scenario_id == 1:
            predefined_message = "저기 혹시 카카오 아지트가 어느 쪽인지 아시나요?"
            turn_count = tutor.count_ai_turns(messages_dict) + 1
            is_ending = turn_count >= tutor.max_turns
            used_terms = tutor.extract_pangyo_terms_from_text(predefined_message)

            # understood는 is_ending이고 messages가 있을 때만 평가
            understood = None
            if is_ending and len(messages_dict) > 0:
                try:
                    understood = tutor.evaluate_user_understanding(messages_dict, {})[0]
                except:
                    understood = None

            return ConversationResponse(
                message=predefined_message,
                is_ending=is_ending,
                turn_count=turn_count,
                used_terms=used_terms,
                understood=understood,
                is_awkward=None
            )

        elif request.scenario_id == 2:
            predefined_message = "다음주 아젠다 정리해서 미팅 전에 공유 가능할까요?"
            turn_count = tutor.count_ai_turns(messages_dict) + 1
            is_ending = turn_count >= tutor.max_turns
            used_terms = tutor.extract_pangyo_terms_from_text(predefined_message)

            # understood는 is_ending이고 messages가 있을 때만 평가
            understood = None
            if is_ending and len(messages_dict) > 0:
                try:
                    understood = tutor.evaluate_user_understanding(messages_dict, {})[0]
                except:
                    understood = None

            return ConversationResponse(
                message=predefined_message,
                is_ending=is_ending,
                turn_count=turn_count,
                used_terms=used_terms,
                understood=understood,
                is_awkward=None
            )

        # 다음 메시지 생성 (기존 로직)
        result = tutor.generate_next_message(messages_dict)

        return ConversationResponse(
            message=result['message'],
            is_ending=result['is_ending'],
            turn_count=result['turn_count'],
            used_terms=result.get('used_terms', []),
            understood=result.get('understood'),
            is_awkward=result.get('is_awkward')
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-meeting", response_model=GenerateMeetingResponse)
async def generate_meeting(request: GenerateMeetingRequest):
    """판교어가 많이 사용된 회의 대화 생성 (회의록 작성 평가용)"""
    try:
        if not tutor:
            raise HTTPException(status_code=500, detail="대화 튜터가 초기화되지 않았습니다.")

        if request.scenario_id not in [1, 2, 3]:
            raise HTTPException(status_code=400, detail="scenario_id는 1, 2, 3 중 하나여야 합니다.")

        if request.turn_count < 3 or request.turn_count > 6:
            raise HTTPException(status_code=400, detail="turn_count는 3~6 사이여야 합니다.")

        # 회의 대화 생성
        result = tutor.generate_meeting_dialogue(
            scenario_id=request.scenario_id,
            turn_count=request.turn_count
        )

        return GenerateMeetingResponse(
            scenario=result['scenario'],
            context=result['context'],
            dialogue=[
                MeetingDialogueMessage(speaker=msg['speaker'], message=msg['message'])
                for msg in result['dialogue']
            ],
            used_terms=result['used_terms'],
            key_points=result['key_points'],
            turn_count=result['turn_count']
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/evaluate-minutes", response_model=EvaluateMinutesResponse)
async def evaluate_minutes(request: EvaluateMinutesRequest):
    """유저가 작성한 회의록을 평가"""
    try:
        if not tutor:
            raise HTTPException(status_code=500, detail="대화 튜터가 초기화되지 않았습니다.")

        if not request.dialogue or len(request.dialogue) == 0:
            raise HTTPException(status_code=400, detail="회의 대화를 입력해주세요.")

        if not request.key_points or len(request.key_points) == 0:
            raise HTTPException(status_code=400, detail="핵심 포인트를 입력해주세요.")

        if not request.user_minutes or not request.user_minutes.strip():
            raise HTTPException(status_code=400, detail="회의록을 입력해주세요.")

        # 회의록 평가
        result = tutor.evaluate_meeting_minutes(
            dialogue=request.dialogue,
            key_points=request.key_points,
            user_minutes=request.user_minutes,
            used_terms=request.used_terms if request.used_terms else None
        )

        return EvaluateMinutesResponse(
            is_well_written=result['is_well_written'],
            score=result['score'],
            feedback=result['feedback'],
            missing_points=result['missing_points'],
            misunderstood_terms=result['misunderstood_terms'],
            suggestions=result['suggestions']
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-choice-conversation", response_model=GenerateChoiceConversationResponse)
async def generate_choice_conversation():
    """판교어를 활용한 선택형 대화 생성 (중간에 3개 선택지 제공)"""
    try:
        if not tutor:
            raise HTTPException(status_code=500, detail="대화 튜터가 초기화되지 않았습니다.")

        # 선택형 대화 생성 (시나리오는 랜덤 선택)
        result = tutor.generate_choice_conversation()

        return GenerateChoiceConversationResponse(
            context=result['context'],
            dialogue_before=[
                DialogueMessage(speaker=msg['speaker'], message=msg['message'])
                for msg in result['dialogue_before']
            ],
            choices=result['choices'],
            correct_choice_index=result['correct_choice_index'],
            explanation=result['explanation'],
            dialogue_after=[
                DialogueMessage(speaker=msg['speaker'], message=msg['message'])
                for msg in result['dialogue_after']
            ],
            used_terms=result['used_terms']
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    print("=" * 60)
    print("판교어 변환 API 서버 시작")
    print("=" * 60)
    print("URL: http://localhost:8000")
    print("문서: http://localhost:8000/docs")
    print("=" * 60)

    uvicorn.run(app, host="0.0.0.0", port=8000)
