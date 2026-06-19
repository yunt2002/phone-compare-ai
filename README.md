# PhoneCompare AI (Streamlit)

스마트폰 스펙, 장단점, 논란 이슈를 교차 비교하고 Gemini AI로 분석 리포트와 챗봇 상담을 제공하는 Streamlit 앱입니다.

## 사전 요구사항

- Python 3.10 이상
- [Google Gemini API 키](https://aistudio.google.com/apikey)

## 설치 및 실행

```bash
pip install -r requirements.txt
```

`.env.example`을 참고해 `.env` 파일을 만들고 API 키를 설정합니다.

```
GEMINI_API_KEY=your_api_key_here

# 선택: 모델 fallback 순서 (할당량/토큰 초과 시 자동으로 다음 모델 사용)
GEMINI_TEXT_MODEL_CHAIN=gemini-2.5-flash,gemini-2.0-flash,gemini-1.5-flash,gemini-1.5-flash-8b
GEMINI_SEARCH_MODEL_CHAIN=gemini-2.5-flash,gemini-2.0-flash,gemini-1.5-flash
```

사이드바에서 API 키를 직접 입력해도 됩니다 (세션에만 저장).

앱 실행:

```bash
streamlit run app.py
```

브라우저에서 `http://localhost:8501` 로 접속합니다.

## 주요 기능

- 22개 기본 스마트폰 DB (Apple / Samsung 플래그십 및 클래식)
- 브랜드·시리즈·검색 필터, 최대 3대 동시 비교
- 스펙 / 장점 / 단점 / 논란 교차 분석 테이블
- Gemini AI 종합 비교 리포트
- 테크메이트 AI 챗봇 (선택 기기 컨텍스트 기반)
- 커스텀 폰 등록 + AI 스펙 자동 검색
- 커스텀 폰 `custom_phones.json` 영구 저장

## 프로젝트 구조

```
app.py                 # Streamlit 진입점
models.py              # 데이터 타입 정의
data/phones.py         # 기본 폰 DB
services/ai_service.py # Gemini API 연동
components/            # UI 컴포넌트
utils/storage.py       # 커스텀 폰 JSON 저장
```

## Streamlit Cloud 배포

1. [share.streamlit.io](https://share.streamlit.io) 접속 → GitHub 로그인
2. **Create app** → Repository: `yunt2002/phone-compare-ai`, Branch: `main`, Main file: `app.py`
3. **Advanced settings → Secrets**에 [`.streamlit/secrets.toml.example`](.streamlit/secrets.toml.example) 내용 붙여넣기 (`GEMINI_API_KEY` 수정)
4. **Deploy** 클릭

배포 URL 예시: `https://phonecompare-ai.streamlit.app` (커스텀 서브도메인 설정 가능)

### API로 자동 배포 (선택)

```bash
set STREAMLIT_API_TOKEN=your_token
python scripts/deploy_streamlit_cloud.py
```


API 키 없이도 폰 목록 조회, 필터링, 비교 테이블 기능은 사용할 수 있습니다. AI 리포트·챗봇·스펙 검색만 비활성화됩니다.
