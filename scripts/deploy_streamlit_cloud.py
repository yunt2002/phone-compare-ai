"""Deploy to Streamlit Community Cloud via API."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

API_BASE = "https://api.streamlit.io/v1"
REPO = "yunt2002/phone-compare-ai"
BRANCH = "main"
MAIN_FILE = "app.py"
APP_NAME = "PhoneCompare AI"


def _request(method: str, path: str, token: str, body: dict | None = None) -> dict:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        f"{API_BASE}{path}",
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def deploy(token: str) -> dict:
    return _request(
        "POST",
        "/apps",
        token,
        {
            "repo": REPO,
            "branch": BRANCH,
            "mainFile": MAIN_FILE,
            "appName": APP_NAME,
        },
    )


def list_apps(token: str) -> list[dict]:
    payload = _request("GET", "/apps", token)
    return payload.get("apps", [])


def find_existing_app(apps: list[dict]) -> dict | None:
    for app in apps:
        if app.get("repo") == REPO and app.get("mainFile") == MAIN_FILE:
            return app
    return None


def main() -> int:
    token = os.getenv("STREAMLIT_API_TOKEN", "").strip()
    if not token:
        print("STREAMLIT_API_TOKEN 환경 변수가 필요합니다.")
        print("발급: https://share.streamlit.io → Settings → API tokens")
        return 1

    try:
        apps = list_apps(token)
        existing = find_existing_app(apps)
        if existing:
            print(f"이미 배포됨: {existing.get('url')}")
            return 0

        app = deploy(token)
        print(f"배포 시작: {app.get('url', app)}")
        return 0
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"배포 실패 ({exc.code}): {body}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
