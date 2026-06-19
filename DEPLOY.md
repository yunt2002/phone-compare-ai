# GitHub + Streamlit Community Cloud 배포 가이드

> **저장소:** [yunt2002/phone-compare-ai](https://github.com/yunt2002/phone-compare-ai)

---

## 1. GitHub 확인

```powershell
$env:Path = "C:\Program Files\Git\cmd;C:\Program Files\GitHub CLI;" + $env:Path
gh repo view yunt2002/phone-compare-ai --json name,url,visibility
```

- `visibility`: `PUBLIC`
- Main file: `app.py`
- Branch: `main`

---

## 2. Streamlit Cloud 배포 (원클릭 URL)

아래 링크를 열면 저장소·브랜치·진입점이 **미리 채워집**니다:

**https://share.streamlit.io/deploy?repository=yunt2002/phone-compare-ai&branch=main&mainModule=app.py&subdomain=phone-compare-ai**

또는 [share.streamlit.io](https://share.streamlit.io/) → **Create app** → **Yup, I have an app**

### 배포 설정

| 항목 | 값 |
|------|-----|
| Repository | `yunt2002/phone-compare-ai` |
| Branch | `main` |
| Main file path | `app.py` |
| App URL (선택) | `phone-compare-ai` |

### Advanced settings → Secrets

`.streamlit/secrets.toml.example` 내용을 복사 후 **실제 Gemini API 키**로 교체:

```toml
GEMINI_API_KEY = "your_gemini_api_key"

GEMINI_TEXT_MODEL_CHAIN = "gemini-2.5-flash,gemini-2.0-flash,gemini-1.5-flash,gemini-1.5-flash-8b"
GEMINI_SEARCH_MODEL_CHAIN = "gemini-2.5-flash,gemini-2.0-flash,gemini-1.5-flash"
```

**Save** → **Deploy**

배포 URL: **https://phone-compare-ai.streamlit.app**

---

## 3. "Repository does not exist" 오류

저장소가 없는 게 아니라 **Streamlit ↔ GitHub 권한** 문제입니다.

1. https://github.com/settings/installations
2. **Streamlit Community Cloud** → **Configure**
3. **Repository access** → `phone-compare-ai` 포함 (또는 All repositories)
4. **Save** 후 위 [배포 URL](#2-streamlit-cloud-배포-원클릭-url) 다시 열기

또는 **Paste GitHub URL**:

```
https://github.com/yunt2002/phone-compare-ai/blob/main/app.py
```

---

## 4. 배포 후 업데이트

```powershell
git add .
git commit -m "Fix: describe change"
git push origin main
```

푸시하면 Streamlit Cloud가 **자동 재배포**합니다.

---

## 5. 로컬 실행

```powershell
pip install -r requirements.txt
streamlit run app.py
```

---

*마지막 업데이트: 2026-06-19*
