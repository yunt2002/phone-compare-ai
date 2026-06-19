"""Gemini model chain and fallback configuration."""

from __future__ import annotations

import os
from dataclasses import dataclass

from utils.config import get_config_value

# 최신 → 구형 순서. 할당량/토큰 초과 시 다음 모델로 자동 전환
DEFAULT_TEXT_MODEL_CHAIN = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-1.5-flash",
    "gemini-1.5-flash-8b",
]

# Google Search grounding 지원 모델 (구형으로 내려갈수록 검색 도구 제거)
DEFAULT_SEARCH_MODEL_CHAIN = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-1.5-flash",
]

FALLBACK_ERROR_KEYWORDS = (
    "quota",
    "rate limit",
    "rate_limit",
    "429",
    "resource exhausted",
    "resource_exhausted",
    "too many requests",
    "billing",
    "limit exceeded",
    "token",
    "capacity",
    "overloaded",
    "503",
    "503 unavailable",
    "exceeded",
    "spending limit",
    "permission denied",
)

MODEL_ERROR_KEYWORDS = (
    "not found",
    "404",
    "unsupported",
    "does not exist",
    "invalid model",
    "model is not",
)


@dataclass
class GeminiRuntimeStatus:
    api_configured: bool
    text_model_chain: list[str]
    search_model_chain: list[str]
    last_model_used: str | None
    last_fallback_from: str | None


_last_model_used: str | None = None
_last_fallback_from: str | None = None


def _parse_chain(env_value: str | None, default: list[str]) -> list[str]:
    if not env_value or not env_value.strip():
        return default
    models = [m.strip() for m in env_value.split(",") if m.strip()]
    return models or default


def get_text_model_chain() -> list[str]:
    return _parse_chain(get_config_value("GEMINI_TEXT_MODEL_CHAIN"), DEFAULT_TEXT_MODEL_CHAIN)


def get_search_model_chain() -> list[str]:
    return _parse_chain(get_config_value("GEMINI_SEARCH_MODEL_CHAIN"), DEFAULT_SEARCH_MODEL_CHAIN)


def is_fallback_error(exc: Exception) -> bool:
    message = str(exc).lower()
    if any(keyword in message for keyword in FALLBACK_ERROR_KEYWORDS):
        return True
    if any(keyword in message for keyword in MODEL_ERROR_KEYWORDS):
        return True
    status_code = getattr(exc, "status_code", None)
    if status_code in (429, 503, 404):
        return True
    return False


def record_model_usage(model: str, fallback_from: str | None = None) -> None:
    global _last_model_used, _last_fallback_from
    _last_model_used = model
    _last_fallback_from = fallback_from


def get_runtime_status(api_configured: bool) -> GeminiRuntimeStatus:
    return GeminiRuntimeStatus(
        api_configured=api_configured,
        text_model_chain=get_text_model_chain(),
        search_model_chain=get_search_model_chain(),
        last_model_used=_last_model_used,
        last_fallback_from=_last_fallback_from,
    )
