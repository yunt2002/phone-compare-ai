"""PhoneCompare AI - Streamlit app entry point."""

from __future__ import annotations

import os

import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def _apply_streamlit_secrets() -> None:
    """Cloud Secrets → os.environ (로컬 .env와 동일 키 이름 사용)."""
    try:
        for key in (
            "GEMINI_API_KEY",
            "GEMINI_TEXT_MODEL_CHAIN",
            "GEMINI_SEARCH_MODEL_CHAIN",
        ):
            if key in st.secrets and st.secrets[key]:
                os.environ.setdefault(key, str(st.secrets[key]))
    except (FileNotFoundError, AttributeError, RuntimeError, KeyError):
        pass


_apply_streamlit_secrets()

from components.gemini_settings import render_gemini_settings
from components.ai_consultant import render_ai_consultant
from components.catalog import render_catalog
from components.comparison import render_comparison
from components.custom_phone import render_custom_phone_form
from data.phones import PHONES
from services.ai_service import is_ai_available
from utils.storage import load_custom_phones


def init_session_state() -> None:
    defaults = {
        "selected_ids": ["iphone-16-pro-max", "galaxy-s24-ultra"],
        "custom_phones": load_custom_phones(),
        "ai_report": None,
        "is_generating_report": False,
        "brand_filter": "All",
        "series_filter": "All",
        "search_query": "",
        "selection_warning": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def get_all_phones():
    return [*PHONES, *st.session_state.custom_phones]


def get_selected_phones(all_phones):
    return [p for p in all_phones if p["id"] in st.session_state.selected_ids]


def render_header(all_phones) -> None:
    controversy_total = sum(len(p["controversies"]) for p in all_phones)
    st.title("PhoneCompare AI")
    st.markdown("**스마트폰 상세·논란·스펙 비교 벤치마크**")
    st.caption("실제 유저 리뷰와 논란 이슈를 교차 대조하는 AI 기반 스마트폰 비교기")

    c1, c2 = st.columns(2)
    c1.metric("등록 기종 수", f"{len(all_phones)}대")
    c2.metric("누적 논란 이슈", f"{controversy_total}건")

    if not is_ai_available():
        st.warning("Gemini API 키가 설정되지 않았습니다. 왼쪽 사이드바에서 키를 입력하거나 `.env`에 `GEMINI_API_KEY`를 추가하세요.")


def main() -> None:
    st.set_page_config(
        page_title="PhoneCompare AI",
        page_icon="📱",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    init_session_state()
    render_gemini_settings()

    all_phones = get_all_phones()
    selected_phones = get_selected_phones(all_phones)

    render_header(all_phones)
    st.divider()

    render_custom_phone_form()
    render_catalog(all_phones)
    st.divider()

    render_comparison(selected_phones, all_phones)
    st.divider()

    render_ai_consultant(selected_phones, all_phones)

    st.divider()
    st.caption("본 서비스는 커뮤니티 리뷰와 공개 스펙 정보를 바탕으로 AI가 분석한 참고용 도구입니다.")


if __name__ == "__main__":
    main()
