"""Gemini AI service with automatic model fallback."""

from __future__ import annotations

import json
import os
import re
from typing import Any

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

from models import PhoneSpec
from utils.config import get_config_value
from services.gemini_config import (
    get_runtime_status,
    get_search_model_chain,
    get_text_model_chain,
    is_fallback_error,
    record_model_usage,
)

load_dotenv()

_client: genai.Client | None = None
SESSION_API_KEY = "gemini_api_key_override"


def get_api_key() -> str | None:
    try:
        override = st.session_state.get(SESSION_API_KEY)
        if override and str(override).strip():
            return str(override).strip()
    except Exception:
        pass

    key = get_config_value("GEMINI_API_KEY")
    if key and key not in ("MY_GEMINI_API_KEY", ""):
        return key
    return None


def set_api_key_override(key: str | None) -> None:
    if key and key.strip():
        st.session_state[SESSION_API_KEY] = key.strip()
        reset_client()
    elif SESSION_API_KEY in st.session_state:
        del st.session_state[SESSION_API_KEY]
        reset_client()


def is_ai_available() -> bool:
    return get_api_key() is not None


def reset_client() -> None:
    global _client
    _client = None


def _get_client() -> genai.Client:
    global _client
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY가 설정되지 않았습니다.")
    if _client is None:
        _client = genai.Client(api_key=api_key)
    return _client


def get_ai_status():
    return get_runtime_status(is_ai_available())


def _extract_text(response: Any) -> str:
    text = getattr(response, "text", None)
    if text:
        return text
    if hasattr(response, "candidates") and response.candidates:
        parts = response.candidates[0].content.parts
        return "".join(getattr(p, "text", "") or "" for p in parts)
    return ""


def _generate_with_fallback(
    *,
    contents: str,
    models: list[str] | None = None,
    config: types.GenerateContentConfig | None = None,
    use_search: bool = False,
) -> tuple[str, str]:
    client = _get_client()
    chain = models or (get_search_model_chain() if use_search else get_text_model_chain())
    if not chain:
        raise RuntimeError("사용 가능한 Gemini 모델 체인이 비어 있습니다.")

    errors: list[str] = []
    primary_model = chain[0]

    for index, model in enumerate(chain):
        try:
            model_config = config
            if use_search and index > 0 and config and config.tools:
                # 구형 모델은 Google Search 미지원 → 검색 도구 제거 후 재시도
                model_config = types.GenerateContentConfig(
                    system_instruction=getattr(config, "system_instruction", None),
                    response_mime_type=getattr(config, "response_mime_type", None),
                )

            response = client.models.generate_content(
                model=model,
                contents=contents,
                config=model_config,
            )
            text = _extract_text(response)
            if not text:
                raise RuntimeError("모델이 빈 응답을 반환했습니다.")

            fallback_from = primary_model if model != primary_model else None
            record_model_usage(model, fallback_from)
            return text, model
        except Exception as exc:
            errors.append(f"{model}: {exc}")
            if index < len(chain) - 1 and is_fallback_error(exc):
                continue
            if index < len(chain) - 1:
                # 알 수 없는 오류도 다음 구형 모델 시도
                continue
            break

    raise RuntimeError("모든 Gemini 모델 시도 실패:\n" + "\n".join(errors))


def generate_compare_report(phone_ids: list[str], all_phones: list[PhoneSpec]) -> str:
    selected = [p for p in all_phones if p["id"] in phone_ids]
    if not selected:
        raise ValueError("요청한 스마트폰 정보를 찾을 수 없습니다.")

    phones_context = json.dumps(selected, ensure_ascii=False, indent=2)
    prompt = f"""
당신은 최고 권위의 모바일 IT 전문 테크 칼럼니스트이자 평론가입니다.
아래 제공된 비교 대상 스마트폰들의 데이터셋(상세 스펙, 장점, 단점, 실제 논란 사안들)을 면밀히 분석하고 해부하여, 구매를 고민하는 사용자를 위한 '냉철하고 정확한 프리미엄 테크 리서치 비교 요약 리포트'를 작성해 주십시오.

[비교할 스마트폰 데이터]
{phones_context}

[보고서 작성 가이드라인]
1. 단순 스펙 나열은 지양하시고, 실사용자 관점(UX)에서 각 후보 기종들의 명백한 차별성과 상호 작용 편의성을 날카롭게 비교 및 조리 정연하게 대조하십시오.
2. 사용자가 제시한 '장점', '단점', 그리고 특히 '논란 및 이슈(Controversy)' 항목들을 아주 정밀하게 교차 연계하십시오. 예를 들어 성능이 좋으나 발열 제어나 가격 측면 이슈를 부각시키는 방식입니다. (사용자가 직접 등록한 기타 브랜드 커스텀 정보일 경우에도 똑같이 냉철하고 고도화된 평론을 수행해 주세요).
3. 기종별 핵심 대결 구도 테마를 설정하여 작성해 주십시오 (예: "가벼운 휴대성과 완성도 vs 괴물 같은 스펙과 크리에이터 생산성", "폴더블 힌지의 진화와 숙제 vs 탄탄한 바형 플래그십의 완성형 대결" 등).
4. 마지막에는 '이런 유형의 사용자는 이 기기를, 저런 성향의 대중은 저 기기를 선택해야 돈을 낭비하지 않는다' 라는 형태의 초합리적인 개인맞춤형 테크 솔루션을 친절함과 이지적인 카리스마를 섞어 결론지어 주십시오.

형식은 가독성 극대화를 위해 깔끔한 마크다운(Markdown) 문법을 적극 적용해 주시기 바랍니다 (단, 제목 H1 '#'은 피해 주시고 H2 '##' 또는 H3 '###', 굵게, 리스트 등을 적절히 융합해 주세요).
언어는 한국어이며, 전문적이고 신뢰감 높은 존댓말을 가용하십시오.
"""

    text, model = _generate_with_fallback(contents=prompt)
    if model != get_text_model_chain()[0]:
        text += f"\n\n---\n_할당량 절약을 위해 `{model}` 모델로 생성되었습니다._"
    return text or "AI 리포트 생성에 실패했습니다."


def chat_with_techmate(
    messages: list[dict[str, str]],
    selected_ids: list[str],
    all_phones: list[PhoneSpec],
) -> str:
    context_phones = [p for p in all_phones if p["id"] in selected_ids]
    if context_phones:
        active_context = (
            "사용자가 현재 화면에서 유심히 비교하고 살펴보는 기기 리스트:\n"
            + json.dumps(context_phones, ensure_ascii=False, indent=2)
        )
    else:
        active_context = (
            "시중에 나와 있는 전체 휴대폰 목록 데이터베이스 (사용자가 직접 등록한 기타 브랜드 커스텀 모델 포함):\n"
            + json.dumps(all_phones, ensure_ascii=False, indent=2)
        )

    last_user_message = messages[-1]["text"] if messages else ""
    system_instruction = f"""
당신은 사용자가 구매를 고민하는 최신 핸드폰들의 스펙, 장단점, 논란에 대해 명징하고 거침없이 설명해 줄 수 있는 유능하고 위트 있는 스마트폰 구매 전담 어시스턴트 '테크메이트'입니다.

[상세 참고할 스마트폰 DB 컨텍스트]
{active_context}

[답변 태도 규칙]
1. 사용자가 비교 중인 스마트폰을 칭할 때 (예: "얘네 둘 중에", "전작보다") 현재 비교 중인 스마트폰들의 내부 정보와 대조하여 완벽한 인공지능 매칭 답변을 수행하세요.
2. 데이터베이스에 있는 "장점, 단점, 논란" 내용을 고스란히 반영하여 가감 없이 솔직하게 말하세요. 절대 가전사 직원의 홍보용 멘트처럼 좋게 포장만 하지 말고, 단점과 크리티컬한 논란거리(한지 현상, 도색 벗겨짐, 내구성 파손, 60Hz 제한 등)를 예리하고 정곡을 찌르는 팩트로 시원하게 까발려 주는 것이 핵심입니다.
3. 사용자가 직접 브랜드 사양을 등록해서 컨텍스트로 넘겨준 경우에도 마치 세상에 진짜 출시된 기기처럼 진지하게 비교 분석에 반영하고 사용하십시오.
4. 너무 딱딱하지 않게, 친근한 대화체를 사용하십시오. 하지만 예의를 갖추고 한국어를 정교하게 구사하세요.
5. 사용자 질문이 스펙이나 장단점에 어긋나는 시시콜콜한 잡담일 때도 가볍게 받아치며 휴대폰 구매 관점으로 부드럽게 유도하십시오.
6. 마크다운 형식을 가용해 주요 수치나 폰 기종은 굵게 표기하거나 단가 등 가독성 요소에 알맞은 배치를 해주면 아주 감탄스럽습니다.
"""

    history = "\n".join(
        f"{'사용자' if m['sender'] == 'user' else 'AI 비서'}: {m['text']}"
        for m in messages[:-1]
    )
    ai_prompt = f"""
[대화의 이전 흐름들]
{history}

[사용자의 최신 질문]
사용자: "{last_user_message}"

위의 이전 흐름들과 최신 질문에 대해, 참고 가이드에 부합하는 사이다 같은 답변을 즉시 던져 주십시오.
"""

    text, model = _generate_with_fallback(
        contents=ai_prompt,
        config=types.GenerateContentConfig(system_instruction=system_instruction),
    )
    if model != get_text_model_chain()[0]:
        text += f"\n\n_(`{model}` 모델로 응답)_"
    return text or "죄송합니다. 질문에 답변할 적합한 텍스트를 찾지 못했습니다."


def _parse_json_response(text: str) -> dict[str, Any]:
    cleaned = text.strip()
    cleaned = re.sub(r"^```json\s*", "", cleaned)
    cleaned = re.sub(r"^```\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return json.loads(cleaned)


def search_phone_specs(form_data: dict[str, str]) -> dict[str, Any]:
    name = form_data.get("name", "").strip()
    if not name:
        raise ValueError("기기명을 명확히 입력해 주십시오.")

    brand = form_data.get("brand", "Other")
    processor = form_data.get("processor", "")
    display = form_data.get("display", "")
    ram_storage = form_data.get("ramStorage", "")
    battery = form_data.get("battery", "")
    camera = form_data.get("camera", "")
    release_date = form_data.get("releaseDate", "")
    price = form_data.get("price", "")

    prompt = f"""
당신은 최고 권위의 모바일 테크 아키텍트이자 하드웨어 전문 칼럼니스트입니다.
제공된 스마트폰 사양 정보를 바탕으로, 인터넷 검색(Google Search)을 실행하여 이 기기의 '실제 장점', '실제 단점', 그리고 '실제 유저들 사이의 크고 작은 공론화 또는 설계적 논란 이슈'를 취합하십시오.

[검색 타겟 스마트폰 정보]
- 기기명: {name}
- 제조사 분류: {brand}
- 프로세서 (AP): {processor or "지정 안 됨"}
- 디스플레이: {display or "지정 안 됨"}
- 메모리/용량: {ram_storage or "지정 안 됨"}
- 배터리 및 전력: {battery or "지정 안 됨"}
- 카메라 구성: {camera or "지정 안 됨"}
- 출시정보: {release_date or "미정"} / 예상 가격: {price or "미정"}

[상세 작성 가이드라인 및 예외 처리]
1. 실제 실존하는 기기일 경우:
   - 전반적인 전문 해외/국내 IT 매체(GSMArena, 언더케이지, 기즈모도, 클리앙, 에펨코리아, 더쿠, 디시 등)의 리뷰와 실제 유저 불만 보고서를 면밀히 대조 검색하십시오.
   - 장점(pros): 2~3가지를 엄선하여 핵심 기술 특징 및 실사용 유저 피드백 제목과 2~3줄 내외의 명료한 설명으로 작성하십시오.
   - 단점(cons): 2~3가지를 엄선하여 스펙 대비 아쉬운 발열, 충전 제한, 물리적 그립감, 마감 이슈 등을 사실적으로 지적하십시오.
   - 논란(controversies): 1~2가지 주요 논란 사항(예: 특정 소프트웨어 업데이트 후 액정 녹조 발색 한지 현상, 고주사율 프레임 드랍, OIS 찌걱임, 내구성 도색 크랙 등 유저 공론화 사안)을 기재하십시오.

2. 가상 또는 미정/완전 맞춤형 출시 미정의 기기(검색 결과가 부실하거나 매칭 불완전한 기기)일 경우:
   - 기재해주신 장착 하드웨어 부품(예: 탑재된 AP의 공정 발열 한계, 디스플레이 해상도 대비 배터리 크기 균형, 고해상도 이미지 프로세싱 지연 오류 등)을 기반으로 전문 엔지니어링 관점에서 고도로 개연성 있는 가상의 장점 2개, 단점 2개, 그리고 예상 가능한 논란 1개를 매우 세련되고 탄탄하게 추론하여 "실제처럼" 재미있게 작성해 주십시오.

[출력 형식]
반드시 아래 JSON 스키마를 문자 그대로 충족하는 완전무결하고 순수한 JSON 데이터 객체로만 출력하십시오. JSON 스키마 구조 외의 어떤 추가 주석이나 문장, 마크다운 ```json 표시도 삽입해서는 안 됩니다.

{{
  "pros": [
    {{ "title": "장점 핵심 요약 요약 제목", "desc": "실사용 혹은 스펙상의 융합 이점 기술 분석 설명" }}
  ],
  "cons": [
    {{ "title": "현실적인 한계 단점 제목", "desc": "아쉬운 점에 대한 정교한 하드웨어적 보완 필요성 설명" }}
  ],
  "controversies": [
    {{ "title": "제기된 결함 또는 공론화 이슈 제목", "desc": "구체적인 커뮤니티 제보 실태 및 잠재 위험 서술", "severity": "high" 또는 "medium" 또는 "low" }}
  ]
}}
"""

    search_config = types.GenerateContentConfig(
        tools=[types.Tool(google_search=types.GoogleSearch())],
        response_mime_type="application/json",
    )
    text, _model = _generate_with_fallback(
        contents=prompt,
        config=search_config,
        use_search=True,
    )
    return _parse_json_response(text)
