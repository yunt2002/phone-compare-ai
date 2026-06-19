"""Gemini API and model fallback settings sidebar."""

from __future__ import annotations

import streamlit as st

from services.ai_service import get_ai_status, is_ai_available, set_api_key_override


def render_gemini_settings() -> None:
    with st.sidebar:
        st.header("Gemini 설정")
        status = get_ai_status()

        if is_ai_available():
            st.success("API 키 연결됨")
        else:
            st.warning("API 키 미설정")

        api_key = st.text_input(
            "Gemini API 키",
            type="password",
            placeholder="AIza...",
            help="`.env`의 GEMINI_API_KEY 대신 여기에 입력해도 됩니다. (세션에만 저장)",
            key="sidebar_api_key_input",
        )
        if st.button("API 키 적용", use_container_width=True):
            set_api_key_override(api_key)
            st.rerun()

        if is_ai_available():
            if st.button("API 키 초기화", use_container_width=True):
                set_api_key_override(None)
                st.rerun()

        st.divider()
        st.markdown("**모델 fallback 순서**")
        st.caption("할당량/토큰 초과 시 아래 순서대로 구형 모델로 자동 전환됩니다.")

        st.markdown("_텍스트/챗/리포트_")
        for index, model in enumerate(status.text_model_chain, start=1):
            st.text(f"{index}. {model}")

        st.markdown("_스펙 검색 (Google Search)_")
        for index, model in enumerate(status.search_model_chain, start=1):
            st.text(f"{index}. {model}")

        if status.last_model_used:
            st.divider()
            st.info(f"마지막 사용 모델: `{status.last_model_used}`")
            if status.last_fallback_from:
                st.caption(f"(원래 `{status.last_fallback_from}` → fallback)")

        st.caption("모델 순서 변경: `.env`의 GEMINI_TEXT_MODEL_CHAIN, GEMINI_SEARCH_MODEL_CHAIN")
