"""Custom phone registration form."""

from __future__ import annotations

import time

import streamlit as st

from models import PhoneSpec
from services.ai_service import is_ai_available, search_phone_specs
from utils.storage import save_custom_phones

BRANDS = ["Apple", "Samsung", "Google", "Other"]


def render_custom_phone_form() -> None:
    with st.expander("직접 폰 정보 등록", expanded=False):
        st.caption("커스텀 기기를 등록하면 비교 목록에 추가됩니다. AI 스펙 검색으로 장단점을 자동 채울 수 있습니다.")

        with st.form("custom_phone_form"):
            defaults = st.session_state.get("ai_form_defaults", {})
            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("기기명 *", placeholder="예: Xiaomi 15 Ultra")
                brand = st.selectbox("브랜드", BRANDS, index=3)
                price = st.text_input("가격", placeholder="예: 120만원~")
                release_date = st.text_input("출시일", placeholder="예: 2025년 3월")
            with col2:
                processor = st.text_input("프로세서 (AP)")
                display = st.text_input("디스플레이")
                ram_storage = st.text_input("메모리 / 저장공간")
                battery = st.text_input("배터리 / 충전")
                camera = st.text_input("카메라")
                weight = st.text_input("무게")
                thickness = st.text_input("두께")
                os_name = st.text_input("운영체제 (OS)")

            st.markdown("**장점 / 단점 / 논란** (AI 검색 또는 직접 입력)")
            pros_text = st.text_area(
                "장점 (제목|설명 형식, 줄바꿈으로 구분)",
                value=defaults.get("pros_text", ""),
                height=80,
            )
            cons_text = st.text_area(
                "단점 (제목|설명 형식, 줄바꿈으로 구분)",
                value=defaults.get("cons_text", ""),
                height=80,
            )
            controversies_text = st.text_area(
                "논란 (제목|설명|severity 형식, severity=high/medium/low)",
                value=defaults.get("controversies_text", ""),
                height=80,
            )

            form_cols = st.columns(2)
            submitted = form_cols[0].form_submit_button("등록하기", type="primary", use_container_width=True)
            ai_search = form_cols[1].form_submit_button(
                "AI 스펙 자동 검색",
                use_container_width=True,
                disabled=not is_ai_available(),
            )

        if ai_search:
            if not name.strip():
                st.error("AI 검색을 위해 기기명을 먼저 입력해 주세요.")
            else:
                _run_ai_search(
                    {
                        "name": name.strip(),
                        "brand": brand,
                        "processor": processor,
                        "display": display,
                        "ramStorage": ram_storage,
                        "battery": battery,
                        "camera": camera,
                        "releaseDate": release_date,
                        "price": price,
                    }
                )

        if submitted:
            if not name.strip():
                st.error("스마트폰 기기명을 정확히 적어주세요.")
            else:
                phone = _build_phone(
                    name=name.strip(),
                    brand=brand,
                    price=price,
                    release_date=release_date,
                    processor=processor,
                    display=display,
                    ram_storage=ram_storage,
                    battery=battery,
                    camera=camera,
                    weight=weight,
                    thickness=thickness,
                    os_name=os_name,
                    pros_text=pros_text,
                    cons_text=cons_text,
                    controversies_text=controversies_text,
                )
                _add_phone(phone)
                st.session_state.ai_form_defaults = {}
                st.success(f"'{phone['name']}'이(가) 등록되었습니다.")
                st.rerun()


def _parse_items(text: str, with_severity: bool = False) -> list[dict]:
    items: list[dict] = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        parts = [p.strip() for p in line.split("|")]
        if with_severity and len(parts) >= 3:
            severity = parts[2] if parts[2] in ("high", "medium", "low") else "medium"
            items.append({"title": parts[0], "desc": parts[1], "severity": severity})
        elif len(parts) >= 2:
            items.append({"title": parts[0], "desc": parts[1]})
        elif len(parts) == 1:
            items.append({"title": parts[0], "desc": ""})
    return items


def _build_phone(
    *,
    name: str,
    brand: str,
    price: str,
    release_date: str,
    processor: str,
    display: str,
    ram_storage: str,
    battery: str,
    camera: str,
    weight: str,
    thickness: str,
    os_name: str,
    pros_text: str,
    cons_text: str,
    controversies_text: str,
) -> PhoneSpec:
    pros = _parse_items(pros_text) or [{"title": "사용자 등록 장점", "desc": "직접 등록된 커스텀 기기입니다."}]
    cons = _parse_items(cons_text)
    controversies = _parse_items(controversies_text, with_severity=True)

    return PhoneSpec(
        id=f"custom-{int(time.time() * 1000)}",
        name=name,
        brand=brand,  # type: ignore[typeddict-item]
        releaseDate=release_date or "원하는 시점",
        price=price or "소비자가 미책정",
        image="https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?auto=format&fit=crop&q=80&w=400",
        specs={
            "processor": processor or "자체 설계 고성능 AP",
            "display": display or "OLED 고주사율 프리미엄 디스플레이",
            "ramStorage": ram_storage or "8GB RAM / 256GB Storage",
            "battery": battery or "4,500 mAh",
            "camera": camera or "초고화소 프리미엄 트리플 렌즈",
            "weight": weight or "185g",
            "thickness": thickness or "8.0mm",
            "os": os_name or "Android / iOS",
        },
        pros=pros,
        cons=cons,
        controversies=controversies,
    )


def _add_phone(phone: PhoneSpec) -> None:
    st.session_state.custom_phones = [*st.session_state.custom_phones, phone]
    save_custom_phones(st.session_state.custom_phones)

    selected = st.session_state.selected_ids
    if phone["id"] not in selected:
        if len(selected) >= 3:
            st.session_state.selected_ids = [*selected[1:], phone["id"]]
        else:
            st.session_state.selected_ids = [*selected, phone["id"]]


def _run_ai_search(form_data: dict[str, str]) -> None:
    try:
        with st.spinner("인터넷 리뷰와 스펙을 AI가 검색 중..."):
            data = search_phone_specs(form_data)
        st.session_state.ai_search_result = data
        st.success("AI 스펙 검색 완료! 아래 결과를 확인하고 폼에 반영하세요.")
    except Exception as exc:
        st.error(str(exc))

    result = st.session_state.get("ai_search_result")
    if result:
        if result.get("pros"):
            st.markdown("**검색된 장점**")
            for item in result["pros"]:
                st.markdown(f"- **{item['title']}**: {item['desc']}")
        if result.get("cons"):
            st.markdown("**검색된 단점**")
            for item in result["cons"]:
                st.markdown(f"- **{item['title']}**: {item['desc']}")
        if result.get("controversies"):
            st.markdown("**검색된 논란**")
            for item in result["controversies"]:
                st.markdown(f"- **{item['title']}** ({item.get('severity', 'medium')}): {item['desc']}")

        if st.button("검색 결과를 폼 기본값으로 적용", key="apply_ai_result"):
            st.session_state.ai_form_defaults = {
                "pros_text": "\n".join(f"{p['title']}|{p['desc']}" for p in result.get("pros", [])),
                "cons_text": "\n".join(f"{c['title']}|{c['desc']}" for c in result.get("cons", [])),
                "controversies_text": "\n".join(
                    f"{c['title']}|{c['desc']}|{c.get('severity', 'medium')}" for c in result.get("controversies", [])
                ),
            }
            st.rerun()
