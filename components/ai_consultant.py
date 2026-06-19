"""AI consultant chat and report display."""

from __future__ import annotations

from datetime import datetime

import streamlit as st

from models import PhoneSpec
from services.ai_service import chat_with_techmate, is_ai_available


def _init_chat() -> None:
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = [
            {
                "sender": "bot",
                "text": (
                    "안녕하세요! 테크메이트 스마트폰 전문 비서입니다.\n"
                    "상단에서 폰을 골라 비교 중이시라면, 폰들의 숨겨진 단점, 특유의 불량 오작동 소문, "
                    "스펙 거품 등 궁금한 사이다 팩트를 언제든지 거침없이 질문해 보세요!"
                ),
                "timestamp": datetime.now().strftime("%H:%M"),
            }
        ]


def render_ai_consultant(selected_phones: list[PhoneSpec], all_phones: list[PhoneSpec]) -> None:
    _init_chat()
    st.subheader("실시간 구매 상담 챗봇 & AI 종합 분석")

    left, right = st.columns(2)

    with left:
        st.markdown("#### Gemini AI 심층 분석 요약")
        if st.session_state.get("is_generating_report"):
            st.info("고성능 Gemini 엔진을 통해 교차 분석 중...")
        elif st.session_state.get("ai_report"):
            report_cols = st.columns([4, 1])
            with report_cols[1]:
                if st.button("리포트 지우기", key="clear_report"):
                    st.session_state.ai_report = None
                    st.rerun()
            st.markdown(st.session_state.ai_report)
            st.caption("위 분석은 AI 참고용 정보이며, 실제 구매 전 공식 스펙을 확인하세요.")
        else:
            st.info("비교 리포트 미생성 — 'AI 종합 분석 리포트 생성' 버튼을 눌러 보세요.")
            if selected_phones and is_ai_available():
                if st.button("리포트 즉시 생성하기", key="inline_report"):
                    from components.comparison import _generate_report

                    _generate_report(all_phones)
                    st.rerun()

    with right:
        st.markdown("#### 테크메이트 실시간 팩트체크 대화")
        if not is_ai_available():
            st.warning("GEMINI_API_KEY가 설정되지 않아 챗봇을 사용할 수 없습니다.")

        for msg in st.session_state.chat_messages:
            role = "user" if msg["sender"] == "user" else "assistant"
            with st.chat_message(role):
                st.markdown(msg["text"])
                st.caption(msg.get("timestamp", ""))

        if selected_phones:
            names = "이랑 ".join(p["name"] for p in selected_phones)
            qcols = st.columns(3)
            suggestions = [
                (f"{names} 중에 실사용 배터리 타임이 진짜 긴 건 뭐야?", "배터리"),
                (f"{names} 각각의 제일 치명적인 결함이나 논란만 시원하게 정리해줘.", "결함"),
                (f"{names} 성능이나 주사율, 발열 이슈 부분만 냉정하게 비교해 줘.", "발열"),
            ]
            for col, (text, label) in zip(qcols, suggestions):
                with col:
                    if st.button(label, key=f"suggest_{label}", use_container_width=True):
                        _send_message(text, selected_phones, all_phones)

        placeholder = (
            f"{', '.join(p['name'] for p in selected_phones)}에 대한 비밀을 물어보세요..."
            if selected_phones
            else "비교할 기기를 선택하고 질문하세요..."
        )
        if prompt := st.chat_input(placeholder, disabled=not is_ai_available()):
            _send_message(prompt, selected_phones, all_phones)


def _send_message(text: str, selected_phones: list[PhoneSpec], all_phones: list[PhoneSpec]) -> None:
    user_message = {
        "sender": "user",
        "text": text,
        "timestamp": datetime.now().strftime("%H:%M"),
    }
    messages = [*st.session_state.chat_messages, user_message]
    st.session_state.chat_messages = messages

    try:
        with st.spinner("테크메이트가 답변 중..."):
            reply = chat_with_techmate(
                messages,
                [p["id"] for p in selected_phones],
                all_phones,
            )
        st.session_state.chat_messages.append(
            {
                "sender": "bot",
                "text": reply,
                "timestamp": datetime.now().strftime("%H:%M"),
            }
        )
    except Exception as exc:
        st.session_state.chat_messages.append(
            {
                "sender": "bot",
                "text": f"인공지능 어시스턴트 호출 오류: {exc}",
                "timestamp": datetime.now().strftime("%H:%M"),
            }
        )
    st.rerun()
