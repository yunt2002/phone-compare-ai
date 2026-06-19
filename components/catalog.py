"""Phone catalog filtering and selection."""

from __future__ import annotations

import streamlit as st

from models import PhoneSpec

BRAND_OPTIONS = ["All", "Apple", "Samsung", "Google", "Other"]
BRAND_LABELS = {
    "All": "전체",
    "Apple": "Apple",
    "Samsung": "Samsung",
    "Google": "Google",
    "Other": "기타/커스텀",
}

SERIES_OPTIONS = [
    ("All", "전체 라인업"),
    ("iphone17", "iPhone 17 시리즈 전체"),
    ("iphone16", "iPhone 16 시리즈 전체"),
    ("iphoneOther", "iPhone 15 및 구형 클래식(역사적 명기) 전체"),
    ("galaxyS26", "Galaxy S26 시리즈 전체"),
    ("galaxyS25S24", "Galaxy S25/S24 플래그십 전체"),
    ("galaxyOther", "Note / S23 등 기타 삼성 라인 전체"),
]


def _matches_series(phone: PhoneSpec, series: str) -> bool:
    if series == "All":
        return True
    phone_id = phone["id"]
    if series == "iphone17":
        return phone_id.startswith("iphone-17")
    if series == "iphone16":
        return phone_id.startswith("iphone-16")
    if series == "iphoneOther":
        return phone["brand"] == "Apple" and not phone_id.startswith("iphone-17") and not phone_id.startswith("iphone-16")
    if series == "galaxyS26":
        return phone_id.startswith("galaxy-s26")
    if series == "galaxyS25S24":
        return phone_id.startswith("galaxy-s25") or phone_id.startswith("galaxy-s24")
    if series == "galaxyOther":
        return (
            phone["brand"] == "Samsung"
            and not phone_id.startswith("galaxy-s26")
            and not phone_id.startswith("galaxy-s25")
            and not phone_id.startswith("galaxy-s24")
        )
    return True


def filter_phones(all_phones: list[PhoneSpec]) -> list[PhoneSpec]:
    brand = st.session_state.get("brand_filter", "All")
    series = st.session_state.get("series_filter", "All")
    search = st.session_state.get("search_query", "").lower()

    result: list[PhoneSpec] = []
    for phone in all_phones:
        if brand != "All" and phone["brand"] != brand:
            continue
        if not _matches_series(phone, series):
            continue
        if search:
            haystack = " ".join(
                [
                    phone["name"],
                    phone["brand"],
                    phone["specs"]["processor"],
                ]
            ).lower()
            if search not in haystack:
                continue
        result.append(phone)
    return result


def _toggle_phone(phone_id: str) -> None:
    selected: list[str] = st.session_state.selected_ids
    if phone_id in selected:
        st.session_state.selected_ids = [pid for pid in selected if pid != phone_id]
        return
    if len(selected) >= 3:
        st.session_state.selection_warning = "한 번에 비교할 수 있는 기기는 최대 3대까지입니다."
        return
    st.session_state.selected_ids = [*selected, phone_id]
    st.session_state.selection_warning = None


def _delete_custom_phone(phone_id: str) -> None:
    from utils.storage import save_custom_phones

    st.session_state.custom_phones = [p for p in st.session_state.custom_phones if p["id"] != phone_id]
    st.session_state.selected_ids = [pid for pid in st.session_state.selected_ids if pid != phone_id]
    save_custom_phones(st.session_state.custom_phones)


def render_catalog(all_phones: list[PhoneSpec]) -> None:
    st.subheader("분석 후보 기기 선택")
    st.caption("원하는 기기를 클릭해 선택하세요. (파란 테두리 = 선택됨, 최대 3대)")

    if st.session_state.get("selection_warning"):
        st.warning(st.session_state.selection_warning)

    col_search, col_brand = st.columns([2, 3])
    with col_search:
        st.text_input("검색", placeholder="기종, 프로세서 등 검색...", key="search_query")
    with col_brand:
        prev_brand = st.session_state.get("_prev_brand_filter", "All")
        st.radio(
            "브랜드",
            BRAND_OPTIONS,
            format_func=lambda x: BRAND_LABELS[x],
            horizontal=True,
            key="brand_filter",
        )
        if st.session_state.brand_filter != prev_brand:
            st.session_state.series_filter = "All"
            st.session_state._prev_brand_filter = st.session_state.brand_filter

    brand = st.session_state.get("brand_filter", "All")
    visible_series = [opt for opt in SERIES_OPTIONS if opt[0] == "All" or brand in ("All", "Apple", "Samsung")]
    if brand == "Google" or brand == "Other":
        visible_series = [opt for opt in SERIES_OPTIONS if opt[0] == "All"]

    series_labels = [label for _, label in visible_series]
    series_keys = [key for key, _ in visible_series]
    current_series = st.session_state.get("series_filter", "All")
    if current_series not in series_keys:
        st.session_state.series_filter = "All"
        current_series = "All"

    selected_label = SERIES_OPTIONS[series_keys.index(current_series)][1] if current_series in series_keys else "전체 라인업"
    picked = st.selectbox("세부 시리즈 필터", series_labels, index=series_labels.index(selected_label) if selected_label in series_labels else 0)
    st.session_state.series_filter = series_keys[series_labels.index(picked)]

    filtered = filter_phones(all_phones)
    if not filtered:
        st.info("입력하신 조건과 일치하는 스마트폰이 없습니다.")
        if st.button("필터 조건 초기화"):
            st.session_state.search_query = ""
            st.session_state.brand_filter = "All"
            st.session_state.series_filter = "All"
            st.rerun()
        return

    cols_per_row = 4
    for row_start in range(0, len(filtered), cols_per_row):
        cols = st.columns(cols_per_row)
        for col_idx, phone in enumerate(filtered[row_start : row_start + cols_per_row]):
            with cols[col_idx]:
                _render_phone_card(phone)


def _render_phone_card(phone: PhoneSpec) -> None:
    selected = phone["id"] in st.session_state.selected_ids
    controversy_count = len(phone["controversies"])
    high_count = sum(1 for c in phone["controversies"] if c["severity"] == "high")

    with st.container(border=True):
        header_cols = st.columns([3, 1])
        with header_cols[0]:
            st.markdown(f"**{phone['brand']}** · {phone['releaseDate']}")
        with header_cols[1]:
            if phone["id"].startswith("custom-"):
                if st.button("삭제", key=f"del_{phone['id']}", use_container_width=True):
                    _delete_custom_phone(phone["id"])
                    st.rerun()

        st.markdown(f"### {phone['name']}")
        st.markdown(f"**{phone['price']}**")
        st.caption(phone["specs"]["processor"][:60] + ("..." if len(phone["specs"]["processor"]) > 60 else ""))

        if controversy_count:
            st.caption(f"논란 {controversy_count}건 (심각 {high_count})")

        label = "선택 해제" if selected else "비교에 추가"
        btn_type = "primary" if selected else "secondary"
        if st.button(label, key=f"select_{phone['id']}", type=btn_type, use_container_width=True):
            _toggle_phone(phone["id"])
            st.rerun()
