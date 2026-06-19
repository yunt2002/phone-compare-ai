"""Custom phone persistence."""

from __future__ import annotations

import json
from pathlib import Path

from models import PhoneSpec

CUSTOM_PHONES_PATH = Path(__file__).resolve().parent.parent / "custom_phones.json"


def load_custom_phones() -> list[PhoneSpec]:
    if not CUSTOM_PHONES_PATH.exists():
        return []
    try:
        data = json.loads(CUSTOM_PHONES_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_custom_phones(phones: list[PhoneSpec]) -> None:
    CUSTOM_PHONES_PATH.write_text(
        json.dumps(phones, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
