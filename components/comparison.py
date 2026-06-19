"""Comparison table and AI report trigger."""

from __future__ import annotations

import streamlit as st

from models import PhoneSpec
from services.ai_service import generate_compare_report, is_ai_available

SPEC_LABELS = {
    "processor": "프로세서 (AP)",
    "display": "디스플레이",
    "ramStorage": "메모리 / 저장공간",
    "battery": "배터리 / 충전속도",
    "camera": "카메라 시스템",
    "weight": "기기 무게",
    "thickness": "두께",
    "os": "운영체제 (OS)",
}

SEVERITY_LABELS = {
    "high": "심각 (High)",
    "medium": "중간 (Medium)",
    "low": "경미 (Low)",
}


def render_comparison(selected_phones: list[PhoneSpec], all_phones: list[PhoneSpec]) -> None:
    st.subheader("기기 교차 분석 테이블")

    if not selected_phones:
        st.info("상세 비교할 기기를 선택해 주세요. (최대 3대 권장)")
        return

    header_cols = st.columns([2, 1, 1])
    with header_cols[0]:
        st.caption(f"{len(selected_phones)}대 선택됨")
    with header_cols[1]:
        if st.button("전체 비우기", use_container_width=True):
            st.session_state.selected_ids = []
            st.session_state.ai_report = None
            st.rerun()
    with header_cols[2]:
        ai_disabled = not is_ai_available() or st.session_state.get("is_generating_report", False)
        if st.button(
            "AI 종합 분석 리포트 생성" if not st.session_state.get("is_generating_report") else "분석 중...",
            type="primary",
            disabled=ai_disabled,
            use_container_width=True,
            key="btn_generate_report",
        ):
            _generate_report(all_phones)

    if not is_ai_available():
        st.warning("GEMINI_API_KEY가 설정되지 않아 AI 리포트 기능을 사용할 수 없습니다.")

    cols = st.columns(len(selected_phones))
    for col, phone in zip(cols, selected_phones):
        with col:
            _render_phone_column(phone)


def _generate_report(all_phones: list[PhoneSpec]) -> None:
    if not st.session_state.selected_ids:
        st.warning("AI 리포트를 생성하려면 하나 이상의 기기를 선택해 주세요.")
        return
    st.session_state.is_generating_report = True
    try:
        with st.spinner("Gemini AI가 교차 분석 중..."):
            st.session_state.ai_report = generate_compare_report(st.session_state.selected_ids, all_phones)
    except Exception as exc:
        st.session_state.ai_report = f"### AI 리포트 생성 실패\n\n{exc}"
    finally:
        st.session_state.is_generating_report = False


def _render_phone_column(phone: PhoneSpec) -> None:
    with st.container(border=True):
        top = st.columns([4, 1])
        with top[0]:
            st.markdown(f"**{phone['brand']}**")
            st.markdown(f"### {phone['name']}")
            st.markdown(f"**{phone['price']}**")
            st.caption(f"출시일: {phone['releaseDate']}")
        with top[1]:
            if st.button("제외", key=f"remove_{phone['id']}"):
                st.session_state.selected_ids = [pid for pid in st.session_state.selected_ids if pid != phone["id"]]
                st.rerun()

        with st.expander("하드웨어 제원", expanded=True):
            for key, label in SPEC_LABELS.items():
                st.markdown(f"**{label}**")
                st.caption(phone["specs"].get(key, "-"))

        with st.expander("핵심 장점 (Pros)", expanded=False):
            for pro in phone["pros"]:
                st.markdown(f"**{pro['title']}**")
                st.caption(pro["desc"])

        with st.expander("고질 단점 (Cons)", expanded=False):
            if phone["cons"]:
                for con in phone["cons"]:
                    st.markdown(f"**{con['title']}**")
                    st.caption(con["desc"])
            else:
                st.caption("등록된 단점 정보가 없습니다.")

        with st.expander("논란 및 이슈", expanded=False):
            if phone["controversies"]:
                for item in phone["controversies"]:
                    severity = SEVERITY_LABELS.get(item["severity"], item["severity"])
                    st.markdown(f"**{item['title']}** `{severity}`")
                    st.caption(item["desc"])
            else:
                st.caption("현재 보고된 크리티컬한 논란사안이 없습니다.")
