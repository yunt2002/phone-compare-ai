"""Read config from Streamlit secrets or environment variables."""

from __future__ import annotations

import os


def get_config_value(key: str, default: str | None = None) -> str | None:
    try:
        import streamlit as st

        if key in st.secrets and str(st.secrets[key]).strip():
            return str(st.secrets[key]).strip()
    except Exception:
        pass

    value = os.getenv(key)
    if value and value.strip():
        return value.strip()
    return default
