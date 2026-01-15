#!/usr/bin/env python3
"""판교어 대화 튜터 시스템"""

import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from pangyo_translator import PangyoTranslator

load_dotenv()
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

class PangyoConversationTutor:
    def __init__(self):
        self.translator = PangyoTranslator()
        self.max_turns = 5

    def count_ai_turns(self, messages):
        """AI가 말한 턴 수 세기"""
        return sum(1 for msg in messages if msg['role'] == 'assistant')

    def extract_pangyo_terms_from_text(self, text):
        """텍스트에서 판교어 추출"""
        found_terms = []
        for entry in self.translator.dictionary:
            term = entry['용어']
            if term and term in text:
                found_terms.append({
                    '용어': term,
                    '정의': entry['정의']
                })
        return found_terms

    def get_conversation_context(self, messages):
        """대화 컨텍스트 분석"""
        # AI가 사용한 판교어들
        ai_pangyo_terms = []
        for msg in messages:
            if msg['role'] == 'assistant':
                terms = self.extract_pangyo_terms_from_text(msg['content'])
                ai_pangyo_terms.extend(terms)

        # 중복 제거
        unique_terms = {}
        for term in ai_pangyo_terms:
            unique_terms[term['용어']] = term['정의']

        return {
            'ai_pangyo_terms': unique_terms,
            'turn_count': self.count_ai_turns(messages)
        }

    def evaluate_user_understanding(self, messages, ai_pangyo_terms):
        """사용자가 판교어를 이해했는지 평가"""
        if not ai_pangyo_terms:
            return True, "판교어가 사용되지 않았습니다."

        # 최근 대화 분석
        recent_conversation = messages[-4:] if len(messages) >= 4 else messages

        conversation_text = "\n".join([
            f"{'AI' if msg['role'] == 'assistant' else '사용자'}: {msg['content']}"
            for msg in recent_conversation
        ])

        # 사용된 판교어 정보
        terms_info = "\n".join([
            f"- {term}: {definition}"
            for term, definition in ai_pangyo_terms.items()
        ])

        prompt = f"""당신은 대화를 분석하여 사용자가 판교어를 이해했는지 평가하는 전문가입니다.

사용된 판교어:
{terms_info}

대화 내용:
{conversation_text}

사용자가 AI의 말에 적절하게 반응했는지, 판교어의 의미를 이해하고 있는 것처럼 보이는지 평가해주세요.
꼭 정확한 의미를 언급할 필요는 없고, 대화의 흐름이 자연스러우면 됩니다.

다음 중 하나를 선택하세요:
1. UNDERSTOOD - 사용자가 판교어를 이해하고 적절하게 반응함
2. NOT_UNDERSTOOD - 사용자가 판교어를 이해하지 못한 것 같음
3. UNCLEAR - 판단하기 어려움

응답 형식:
판정: [UNDERSTOOD/NOT_UNDERSTOOD/UNCLEAR]
이유: [간단한 이유]
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 대화 분석 전문가입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        result = response.choices[0].message.content

        # 파싱
        if "UNDERSTOOD" in result:
            understood = True
        elif "NOT_UNDERSTOOD" in result:
            understood = False
        else:
            understood = True  # 불확실하면 긍정적으로

        return understood, result

    def generate_next_message(self, messages):
        """다음 AI 메시지 생성"""
        context = self.get_conversation_context(messages)
        turn_count = context['turn_count']
        ai_pangyo_terms = context['ai_pangyo_terms']

        # 사용자의 마지막 답변이 어색한지 체크
        is_awkward, should_end_now, awkward_reason = self.check_user_response_awkwardness(messages)

        # 5턴에 도달하거나 대화가 너무 어색하면 마무리
        should_end = turn_count >= self.max_turns - 1 or should_end_now

        if should_end:
            # 사용자 이해도 평가
            understood, eval_reason = self.evaluate_user_understanding(
                messages, ai_pangyo_terms
            )

            # 조기 종료인 경우 무조건 understood = False
            if should_end_now:
                understood = False

            # 마무리 메시지 생성
            return self.generate_ending_message(
                messages, understood, ai_pangyo_terms, early_end=should_end_now
            )
        else:
            # 대화 중간이더라도 어색한 답변이면 understood = False
            understood = None
            if is_awkward:
                # 어색한 답변이면 understood를 False로 설정
                understood = False

            # 일반 대화 생성
            return self.generate_conversation_message(
                messages, turn_count, ai_pangyo_terms, is_awkward=is_awkward, understood=understood
            )

    def generate_ending_message(self, messages, understood, ai_pangyo_terms, early_end=False):
        """마무리 메시지 생성"""
        terms_info = "\n".join([
            f"- {term}: {definition}"
            for term, definition in ai_pangyo_terms.items()
        ])

        conversation_text = "\n".join([
            f"{'AI' if msg['role'] == 'assistant' else '사용자'}: {msg['content']}"
            for msg in messages
        ])

        # 조기 종료인 경우 특별한 지시
        early_end_instruction = ""
        if early_end:
            early_end_instruction = """
⚠️ 중요: 이것은 조기 종료입니다. 사용자가 판교어를 전혀 이해하지 못해서 대화가 매우 어색했습니다.

**대화 문장은 완전히 자연스럽고 친근하게 끝내세요.** 마치 아무 문제 없는 것처럼 행동하세요.
대화 자체에서 불편함이나 이상함을 드러내지 마세요.

**속마음(괄호 안)에서만** 진짜 생각을 표현하세요.
- 불편함, 답답함, 소통 안 되는 느낌을 솔직하게
"""

        prompt = f"""당신은 판교 IT 업계에서 일하는 친근한 동료입니다.
지금까지 대화에서 판교어를 사용했고, 이제 대화를 마무리할 시간입니다.

사용했던 판교어:
{terms_info}

지금까지의 대화:
{conversation_text}

사용자 이해도: {'이해함' if understood else '이해하지 못함'}
{early_end_instruction}

자연스럽게 대화를 마무리하되, 마지막에 "(속으로 생각하는말)" 형식으로 내적 독백을 추가하세요.

**중요 규칙:**
1. 대화 문장 자체는 친근하고 자연스럽게 (아무 문제 없는 것처럼)
2. 속마음에서만 진짜 생각을 표현
3. 대화와 속마음은 완전히 다른 느낌이어야 함

예시:
긍정적: "알겠어요! 그럼 회의에서 뵙겠습니다~ (아, 이 친구 판교어를 완전히 이해하고 있네! 소통 너무 편하다~)"
부정적: "알겠습니다! 그럼 다음에 또 이야기해요~ (음... 판교어를 전혀 이해 못 하는 것 같은데, 대화하기 진짜 힘들겠다...)"
부정적2: "네, 좋은 하루 되세요! (아... 소통이 전혀 안 되네... 이 사람이랑 일하면 답답할 듯...)"

대화 문장은 1-2문장으로 짧고 자연스럽게!
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 판교 IT 업계의 친근한 동료입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        return {
            'message': response.choices[0].message.content,
            'is_ending': True,
            'turn_count': self.count_ai_turns(messages) + 1,
            'understood': understood
        }

    def check_user_response_awkwardness(self, messages):
        """사용자의 마지막 답변이 어색한지 평가"""
        if len(messages) < 2:
            return False, False, ""

        # 최근 2-3턴 분석
        recent_messages = messages[-4:] if len(messages) >= 4 else messages

        conversation_text = "\n".join([
            f"{'AI' if msg['role'] == 'assistant' else '사용자'}: {msg['content']}"
            for msg in recent_messages
        ])

        prompt = f"""다음 대화를 분석해주세요:

{conversation_text}

사용자의 마지막 답변이 대화 흐름에 자연스러운지 평가해주세요.
판교어를 이해하지 못해서 어색한 답변을 했는지 판단하세요.

다음 중 하나를 선택:
1. NATURAL - 자연스러운 답변
2. AWKWARD - 약간 어색한 답변 (판교어를 이해 못한 것 같음)
3. VERY_AWKWARD - 매우 어색한 답변 (전혀 이해 못하고 있음, 대화를 중단해야 할 수준)

응답 형식:
판정: [NATURAL/AWKWARD/VERY_AWKWARD]
이유: [간단한 이유]
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 대화 분석 전문가입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        result = response.choices[0].message.content

        is_awkward = "AWKWARD" in result
        should_end = "VERY_AWKWARD" in result

        return is_awkward, should_end, result

    def count_consecutive_awkward(self, messages):
        """연속된 어색한 답변 횟수 세기"""
        # 최근 메시지들에서 사용자 메시지만 확인
        awkward_count = 0

        # 최근 4개 메시지 확인
        recent = messages[-4:] if len(messages) >= 4 else messages

        for i in range(len(recent) - 1, -1, -1):
            if recent[i]['role'] == 'user':
                # 간단히 어색한지 체크 (이미 분석된 결과를 재사용하면 좋지만, 여기서는 마지막만 체크)
                # 실제로는 매 턴마다 어색함 체크 결과를 저장해두면 좋음
                awkward_count += 1
                if awkward_count >= 2:
                    return True

        return False

    def generate_conversation_message(self, messages, turn_count, existing_terms, is_awkward=False, understood=None):
        """일반 대화 메시지 생성"""
        # 아직 사용하지 않은 판교어 선택
        last_user_message = messages[-1]['content'] if messages else ""

        # 사용자 메시지와 관련된 판교어 검색
        similar_terms = self.translator.search_similar_terms(last_user_message, top_k=10)

        # 아직 사용하지 않은 용어 필터링
        new_terms = [
            term for term in similar_terms
            if term['용어'] not in existing_terms
        ][:3]

        conversation_text = "\n".join([
            f"{'AI' if msg['role'] == 'assistant' else '사용자'}: {msg['content']}"
            for msg in messages
        ])

        new_terms_info = "\n".join([
            f"- {term['용어']}: {term['정의']}"
            for term in new_terms
        ]) if new_terms else "(새로운 판교어 없음)"

        # 어색함 정도에 따라 프롬프트 조정
        awkwardness_instruction = ""
        if is_awkward:
            awkwardness_instruction = """
⚠️ 주의: 사용자의 마지막 답변이 대화 흐름에 어색합니다.
판교어를 이해하지 못한 것 같으니, 살짝 불편한 내색을 내면서도 대화를 이어가세요.
예: "음... 무슨 말인지 잘 이해하신 건가요?", "아, 혹시 제가 말씀드린 게 헷갈리셨나요?" 같은 반응을 포함하세요.
"""

        prompt = f"""당신은 판교 IT 업계에서 일하는 친근한 동료입니다.
지금까지 {turn_count}번 대화했고, 최대 5번까지 대화할 수 있습니다.

지금까지의 대화:
{conversation_text}

다음 대화에서 자연스럽게 사용할 수 있는 판교어:
{new_terms_info}

{awkwardness_instruction}

**중요한 규칙:**
1. 사용자의 마지막 메시지에 간단히 반응한 후, **반드시 질문으로 이어가세요**.
2. 질문은 사용자가 쉽게 답변할 수 있는 형태여야 합니다.
3. 판교어를 1-2개 자연스럽게 포함하되, 억지로 넣지 마세요.
4. 질문 형태 예시:
   - "혹시 [판교어] 관련해서 진행 상황 어떠세요?"
   - "[판교어] 준비는 다 하셨나요?"
   - "그럼 [판교어]는 언제까지 가능할까요?"
   - "[판교어]에 대해 어떻게 생각하세요?"

응답 형식: [간단한 반응 1문장] + [판교어를 포함한 질문 1문장]

예시:
- "좋아요! 그럼 아젠다는 언제까지 정리 가능할까요?"
- "네, 알겠습니다. 혹시 컨콜 일정도 잡으셨나요?"
- "잘 받았습니다! 타운홀미팅 준비는 어떻게 진행되고 있나요?"

친근하고 자연스러운 말투로 짧게(2문장 이내) 작성해주세요.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 판교 IT 업계의 친근한 동료입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        message = response.choices[0].message.content

        # 사용된 판교어 추출
        used_terms = self.extract_pangyo_terms_from_text(message)

        return {
            'message': message,
            'is_ending': False,
            'turn_count': turn_count + 1,
            'used_terms': used_terms,
            'is_awkward': is_awkward,  # 어색함 여부 추가
            'understood': understood  # 이해도 추가
        }

    def generate_meeting_dialogue(self, scenario_id=1, turn_count=4):
        """판교어가 많이 사용된 회의 대화 생성 (회의록 작성 평가용)"""

        # 시나리오별 회의 주제 정의
        scenarios = {
            1: {
                "title": "신규 프로젝트 킥오프 회의",
                "context": "신규 모바일 앱 개발 프로젝트 시작을 위한 킥오프 미팅",
                "keywords": ["프로젝트", "개발", "일정", "팀", "목표", "계획", "출시"]
            },
            2: {
                "title": "스프린트 리뷰 회의",
                "context": "2주 스프린트 완료 후 진행 상황 공유 및 다음 스프린트 계획",
                "keywords": ["스프린트", "개발", "배포", "이슈", "일정", "테스트", "리뷰"]
            },
            3: {
                "title": "제품 릴리즈 계획 회의",
                "context": "다음 분기 제품 릴리즈를 위한 일정 및 준비사항 논의",
                "keywords": ["릴리즈", "배포", "일정", "준비", "테스트", "마케팅", "출시"]
            }
        }

        scenario = scenarios.get(scenario_id, scenarios[1])

        # 시나리오 관련 판교어 검색 (많이 검색해서 과하게 사용)
        relevant_terms = []
        for keyword in scenario["keywords"]:
            terms = self.translator.search_similar_terms(keyword, top_k=5)
            relevant_terms.extend(terms)

        # 중복 제거 및 상위 15개 선택 (과하게 사용하기 위해)
        unique_terms = {}
        for term in relevant_terms:
            if term['용어'] not in unique_terms:
                unique_terms[term['용어']] = term

        top_terms = list(unique_terms.values())[:15]

        terms_info = "\n".join([
            f"- {term['용어']}: {term['정의']}"
            for term in top_terms
        ])

        prompt = f"""당신은 판교어를 **과하게 많이** 사용하는 회의 대화를 생성하는 AI입니다.

**회의 정보:**
- 제목: {scenario['title']}
- 상황: {scenario['context']}
- 참가자: 직원A, 직원B (2명)
- 대화 턴 수: {turn_count}번

**사용 가능한 판교어 목록 (반드시 많이 사용):**
{terms_info}

**중요한 규칙:**
1. **판교어를 과하게 많이 사용하세요.** 한 문장에 2-3개 이상의 판교어를 포함하세요.
2. 대화는 {turn_count}번 왔다갔다 해야 합니다. (직원A → 직원B → 직원A → 직원B ...)
3. 회의의 핵심 내용이 명확히 드러나야 합니다 (일정, 담당자, 액션아이템 등).
4. 자연스러운 회의 흐름을 유지하되, 판교어를 최대한 많이 넣으세요.
5. 각 발언은 2-3문장 정도로 적당한 길이를 유지하세요.

**출력 형식 (반드시 이 형식을 따르세요):**

===대화시작===
직원A: [판교어를 과하게 사용한 첫 발언]
직원B: [판교어를 과하게 사용한 응답]
직원A: [판교어를 과하게 사용한 발언]
직원B: [판교어를 과하게 사용한 발언]
===대화종료===

===핵심포인트===
1. [회의의 핵심 내용 1]
2. [회의의 핵심 내용 2]
3. [회의의 핵심 내용 3]
===포인트종료===

예시 (참고용):
직원A: 이번 프로젝트 킥오프 아젠다 인폼 받으셨나요? 타임라인이랑 스쿼드 구성도 싱크 맞춰야 할 것 같아요.
직원B: 네, 컨콜로 공유 받았어요. 금일 EOD까지 액션아이템 정리해서 슬랙으로 드롭하겠습니다.

지금 {scenario['title']}에 대한 회의 대화를 생성해주세요.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 판교어를 과하게 사용하는 회의 대화 생성 전문가입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8
        )

        result_text = response.choices[0].message.content

        # 대화 파싱
        dialogue = []
        key_points = []

        try:
            # 대화 추출
            if "===대화시작===" in result_text and "===대화종료===" in result_text:
                dialogue_text = result_text.split("===대화시작===")[1].split("===대화종료===")[0].strip()

                for line in dialogue_text.split('\n'):
                    line = line.strip()
                    if line and ':' in line:
                        speaker, message = line.split(':', 1)
                        speaker = speaker.strip()
                        message = message.strip()
                        if speaker and message:
                            dialogue.append({
                                "speaker": speaker,
                                "message": message
                            })

            # 핵심 포인트 추출
            if "===핵심포인트===" in result_text and "===포인트종료===" in result_text:
                points_text = result_text.split("===핵심포인트===")[1].split("===포인트종료===")[0].strip()

                for line in points_text.split('\n'):
                    line = line.strip()
                    if line and (line[0].isdigit() or line.startswith('-')):
                        # 번호나 기호 제거
                        point = line.lstrip('0123456789.-) ').strip()
                        if point:
                            key_points.append(point)

        except Exception as e:
            print(f"대화 파싱 오류: {e}")
            # 파싱 실패 시 기본 구조 반환
            dialogue = [{"speaker": "직원A", "message": result_text}]
            key_points = ["회의 내용 파싱 실패"]

        # 사용된 판교어 추출
        full_dialogue_text = " ".join([msg["message"] for msg in dialogue])
        used_terms = self.extract_pangyo_terms_from_text(full_dialogue_text)

        return {
            "scenario": scenario['title'],
            "context": scenario['context'],
            "dialogue": dialogue,
            "used_terms": used_terms,
            "key_points": key_points,
            "turn_count": len(dialogue)
        }

    def evaluate_meeting_minutes(self, dialogue, key_points, user_minutes, used_terms=None):
        """유저가 작성한 회의록을 평가"""

        # 원본 회의 대화 텍스트로 변환
        dialogue_text = "\n".join([
            f"{msg['speaker']}: {msg['message']}"
            for msg in dialogue
        ])

        # 핵심 포인트를 텍스트로 변환
        key_points_text = "\n".join([
            f"{i+1}. {point}"
            for i, point in enumerate(key_points)
        ])

        # 사용된 판교어 정보
        terms_info = ""
        if used_terms and len(used_terms) > 0:
            terms_info = "\n사용된 판교어:\n" + "\n".join([
                f"- {term['용어']}: {term['정의']}"
                for term in used_terms[:10]  # 상위 10개만
            ])

        prompt = f"""당신은 회의록 평가 전문가입니다.
유저가 판교어가 많이 사용된 회의 대화를 읽고 작성한 회의록을 평가해주세요.

**원본 회의 대화:**
{dialogue_text}

**회의 핵심 포인트 (정답):**
{key_points_text}
{terms_info}

**유저가 작성한 회의록:**
{user_minutes}

**평가 기준:**
1. 핵심 포인트 포함 여부 (40점): 모든 핵심 포인트를 포함했는가?
2. 판교어 이해도 (30점): 판교어를 올바르게 이해하고 회의록에 반영했는가?
3. 회의록 형식과 구조 (20점): 회의록 형식이 적절하고 구조화되어 있는가?
4. 명확성과 간결성 (10점): 내용이 명확하고 간결한가?

**출력 형식 (반드시 이 형식을 따르세요):**

===점수===
[0-100 사이의 숫자만 작성]
===점수끝===

===평가===
[PASS 또는 FAIL - 70점 이상이면 PASS, 미만이면 FAIL]
===평가끝===

===종합피드백===
[2-3문장으로 전체적인 평가]
===피드백끝===

===빠진포인트===
[빠진 핵심 포인트가 있다면 나열, 없으면 "없음"]
===포인트끝===

===오해한용어===
[잘못 이해한 판교어가 있다면 나열 (용어: 오해 내용), 없으면 "없음"]
===용어끝===

===개선제안===
1. [구체적인 개선 제안 1]
2. [구체적인 개선 제안 2]
3. [구체적인 개선 제안 3]
===제안끝===

지금 평가를 시작해주세요.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 엄격하고 정확한 회의록 평가 전문가입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        result_text = response.choices[0].message.content

        # 결과 파싱
        score = 0
        is_pass = False
        feedback = ""
        missing_points = []
        misunderstood_terms = []
        suggestions = []

        try:
            # 점수 추출
            if "===점수===" in result_text and "===점수끝===" in result_text:
                score_text = result_text.split("===점수===")[1].split("===점수끝===")[0].strip()
                score = int(score_text)

            # 평가 추출
            if "===평가===" in result_text and "===평가끝===" in result_text:
                eval_text = result_text.split("===평가===")[1].split("===평가끝===")[0].strip()
                is_pass = "PASS" in eval_text.upper()

            # 종합 피드백 추출
            if "===종합피드백===" in result_text and "===피드백끝===" in result_text:
                feedback = result_text.split("===종합피드백===")[1].split("===피드백끝===")[0].strip()

            # 빠진 포인트 추출
            if "===빠진포인트===" in result_text and "===포인트끝===" in result_text:
                points_text = result_text.split("===빠진포인트===")[1].split("===포인트끝===")[0].strip()
                if points_text and points_text != "없음":
                    for line in points_text.split('\n'):
                        line = line.strip()
                        if line and line != "없음":
                            # 번호나 기호 제거
                            point = line.lstrip('0123456789.-•* ').strip()
                            if point:
                                missing_points.append(point)

            # 오해한 용어 추출
            if "===오해한용어===" in result_text and "===용어끝===" in result_text:
                terms_text = result_text.split("===오해한용어===")[1].split("===용어끝===")[0].strip()
                if terms_text and terms_text != "없음":
                    for line in terms_text.split('\n'):
                        line = line.strip()
                        if line and line != "없음":
                            # 번호나 기호 제거
                            term = line.lstrip('0123456789.-•* ').strip()
                            if term:
                                misunderstood_terms.append(term)

            # 개선 제안 추출
            if "===개선제안===" in result_text and "===제안끝===" in result_text:
                suggestions_text = result_text.split("===개선제안===")[1].split("===제안끝===")[0].strip()
                for line in suggestions_text.split('\n'):
                    line = line.strip()
                    if line:
                        # 번호나 기호 제거
                        suggestion = line.lstrip('0123456789.-•* ').strip()
                        if suggestion:
                            suggestions.append(suggestion)

        except Exception as e:
            print(f"회의록 평가 결과 파싱 오류: {e}")
            feedback = "평가 결과 파싱에 실패했습니다."

        return {
            "is_well_written": is_pass,
            "score": score,
            "feedback": feedback,
            "missing_points": missing_points,
            "misunderstood_terms": misunderstood_terms,
            "suggestions": suggestions
        }

    def generate_choice_conversation(self):
        """판교어를 활용한 선택형 대화 생성 (중간에 3개 선택지 제공)"""

        import random

        # 시나리오를 랜덤하게 선택
        scenario_id = random.choice([1, 2, 3])

        # 시나리오별 대화 상황 정의
        scenarios = {
            1: {
                "context": "동료가 판교어를 사용해서 업무 요청을 하는 상황",
                "keywords": ["업무", "일정", "회의", "공유", "준비"]
            },
            2: {
                "context": "상사가 판교어로 프로젝트 진행 상황을 물어보는 상황",
                "keywords": ["프로젝트", "진행", "개발", "일정", "완료"]
            },
            3: {
                "context": "팀원과 판교어로 협업 관련 대화를 나누는 상황",
                "keywords": ["협업", "팀", "공유", "피드백", "미팅"]
            }
        }

        scenario = scenarios.get(scenario_id, scenarios[1])

        # 시나리오 관련 판교어 검색
        relevant_terms = []
        for keyword in scenario["keywords"]:
            terms = self.translator.search_similar_terms(keyword, top_k=4)
            relevant_terms.extend(terms)

        # 중복 제거 및 상위 10개 선택
        unique_terms = {}
        for term in relevant_terms:
            if term['용어'] not in unique_terms:
                unique_terms[term['용어']] = term

        top_terms = list(unique_terms.values())[:10]

        terms_info = "\n".join([
            f"- {term['용어']}: {term['정의']}"
            for term in top_terms
        ])

        prompt = f"""당신은 판교어를 자연스럽게 사용하는 대화 생성 전문가입니다.

**상황**: {scenario['context']}

**사용 가능한 판교어:**
{terms_info}

**대화 구조:**
1. 상대방이 판교어를 사용해서 말을 걸거나 요청함 (1-2문장)
2. 내가 응답함 (1문장)
3. **[선택 지점]** 상대방이 판교어를 사용해서 추가 질문이나 요청을 함
4. → 이 시점에서 사용자가 3가지 선택지 중 하나를 선택해야 함
5. 선택 후 상대방의 마무리 멘트 (1-2문장)

**출력 형식 (반드시 이 형식을 따르세요):**

===선택전대화===
상대방: [판교어를 포함한 첫 발언]
나: [자연스러운 응답]
상대방: [판교어를 포함한 추가 질문/요청]
===선택전종료===

===선택지1===
[정답: 판교어를 정확히 이해하고 적절히 응답]
===선택지1종료===

===선택지2===
[오답: 판교어를 잘못 이해하여 어색한 응답]
===선택지2종료===

===선택지3===
[오답: 판교어 의미를 무시하거나 관련 없는 응답]
===선택지3종료===

===정답===
1
===정답종료===

===정답설명===
[왜 선택지1이 정답인지 2-3문장으로 설명. 판교어의 의미와 맥락을 언급]
===설명종료===

===선택후대화===
상대방: [사용자가 정답을 선택했다고 가정하고 자연스럽게 마무리하는 멘트]
===선택후종료===

**중요한 규칙:**
1. 판교어를 자연스럽게 2-3개 사용하세요
2. 선택지1은 항상 정답, 선택지2와 3은 오답
3. 오답은 명백히 틀렸거나 어색해야 함
4. 대화는 자연스럽고 현실적이어야 함
5. 모든 구분자(===)를 정확히 사용하세요

예시:
===선택전대화===
상대방: 다음주 타운홀미팅 아젠다 정리해서 금일 EOD까지 슬랙으로 드롭해주실 수 있나요?
나: 네, 알겠습니다!
상대방: 그리고 혹시 이번 스프린트 백로그도 같이 업데이트 가능할까요?
===선택전종료===

===선택지1===
네, 백로그도 함께 정리해서 공유드리겠습니다.
===선택지1종료===

===선택지2===
잠깐만요, 백 로그가 뭐죠? 가방 목록인가요?
===선택지2종료===

===선택지3===
네, 오늘 저녁에 집에 가서 해볼게요.
===선택지3종료===

===정답===
1
===정답종료===

===정답설명===
'백로그'는 프로젝트에서 완결되지 않은 추후 과제를 의미합니다. 선택지1은 백로그의 의미를 정확히 이해하고 업무를 정리해서 공유하겠다는 적절한 응답입니다. '금일 EOD'(오늘 업무 종료 시간)까지 처리해야 하므로 선택지3처럼 저녁에 집에서 한다는 답변은 부적절합니다.
===설명종료===

===선택후대화===
상대방: 완벽해요! 그럼 오늘 중으로 확인하겠습니다. 감사합니다!
===선택후종료===

지금 {scenario['context']}에 대한 선택형 대화를 생성해주세요.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 판교어를 활용한 교육용 대화 생성 전문가입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8
        )

        result_text = response.choices[0].message.content

        # 결과 파싱
        dialogue_before = []
        choices = []
        correct_choice = 0
        explanation = ""
        dialogue_after = []

        try:
            # 선택 전 대화 추출
            if "===선택전대화===" in result_text and "===선택전종료===" in result_text:
                dialogue_text = result_text.split("===선택전대화===")[1].split("===선택전종료===")[0].strip()
                for line in dialogue_text.split('\n'):
                    line = line.strip()
                    if ':' in line:
                        speaker, message = line.split(':', 1)
                        speaker = speaker.strip()
                        message = message.strip()
                        if speaker and message:
                            dialogue_before.append({
                                "speaker": speaker,
                                "message": message
                            })

            # 선택지 추출
            for i in range(1, 4):
                start_tag = f"===선택지{i}==="
                end_tag = f"===선택지{i}종료==="
                if start_tag in result_text and end_tag in result_text:
                    choice_text = result_text.split(start_tag)[1].split(end_tag)[0].strip()
                    if choice_text:
                        choices.append(choice_text)

            # 정답 추출
            if "===정답===" in result_text and "===정답종료===" in result_text:
                correct_text = result_text.split("===정답===")[1].split("===정답종료===")[0].strip()
                try:
                    correct_choice = int(correct_text) - 1  # 1-based to 0-based
                    if correct_choice < 0 or correct_choice > 2:
                        correct_choice = 0
                except:
                    correct_choice = 0

            # 정답 설명 추출
            if "===정답설명===" in result_text and "===설명종료===" in result_text:
                explanation = result_text.split("===정답설명===")[1].split("===설명종료===")[0].strip()

            # 선택 후 대화 추출
            if "===선택후대화===" in result_text and "===선택후종료===" in result_text:
                after_text = result_text.split("===선택후대화===")[1].split("===선택후종료===")[0].strip()
                for line in after_text.split('\n'):
                    line = line.strip()
                    if ':' in line:
                        speaker, message = line.split(':', 1)
                        speaker = speaker.strip()
                        message = message.strip()
                        if speaker and message:
                            dialogue_after.append({
                                "speaker": speaker,
                                "message": message
                            })

        except Exception as e:
            print(f"선택형 대화 파싱 오류: {e}")
            # 파싱 실패 시 기본값
            if not dialogue_before:
                dialogue_before = [{"speaker": "상대방", "message": "파싱 실패"}]
            if not choices:
                choices = ["선택지 1", "선택지 2", "선택지 3"]
            if not explanation:
                explanation = "정답 설명 파싱 실패"

        # 전체 대화에서 사용된 판교어 추출
        all_text = " ".join([
            msg["message"] for msg in dialogue_before
        ] + choices + [
            msg["message"] for msg in dialogue_after
        ])
        used_terms = self.extract_pangyo_terms_from_text(all_text)

        return {
            "context": scenario['context'],
            "dialogue_before": dialogue_before,
            "choices": choices,
            "correct_choice_index": correct_choice,
            "explanation": explanation,
            "dialogue_after": dialogue_after,
            "used_terms": used_terms
        }

def main():
    """테스트"""
    tutor = PangyoConversationTutor()

    # 테스트 대화
    messages = [
        {"role": "assistant", "content": "안녕하세요! 금일 미팅 준비 다 하셨어요?"},
        {"role": "user", "content": "네, 오늘 회의 준비 완료했습니다!"},
        {"role": "assistant", "content": "좋아요! 그럼 아젠다도 공유해주실 수 있나요?"},
        {"role": "user", "content": "네, 회의 안건 지금 보내드릴게요."},
    ]

    print("="*70)
    print("판교어 대화 튜터 테스트")
    print("="*70)

    result = tutor.generate_next_message(messages)

    print(f"\nAI 턴: {result['turn_count']}")
    print(f"마무리 여부: {result['is_ending']}")
    print(f"\nAI 메시지:")
    print(result['message'])
    print("\n" + "="*70)

if __name__ == "__main__":
    main()
