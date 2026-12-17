# QA 자동화 스터디

QA 엔지니어로 일하면서 테스트 자동화 역량을 쌓기 위해 공부한 내용을 기록하는 저장소입니다.

## 📂 구성

```
qa-study/
├── README.md              # 학습 기록 및 실행 방법
├── test_users.py          # JSONPlaceholder 대상 API 자동화 테스트 (pytest + requests)
├── kakao-api-test/        # 카카오 로컬 API 테스트 프로젝트 (pytest, 8 passed)
│   ├── conftest.py        # .env 로딩 + base_url · headers 공통 fixture
│   ├── test_search.py     # 정상 · 경계값 케이스 (TC-001 ~ TC-006)
│   ├── test_edge_cases.py # 예외 · 응답 품질 케이스 (TC-007 ~ TC-010)
│   ├── requirements.txt
│   └── .env.example
└── toss-api-test/         # 토스증권 Open API 테스트 프로젝트 (pytest, 8 passed / 1 skipped)
    ├── conftest.py        # src/ 를 import 경로에 추가
    ├── config.py          # .env 로딩 (TOSS_CLIENT_ID · TOSS_CLIENT_SECRET)
    ├── requirements.txt
    ├── .env.example
    ├── src/toss_client.py # 토큰 발급 · 시세 조회 클라이언트와 TossApiError
    └── tests/
        ├── test_auth.py
        └── test_prices.py
```

- `test_users.py` : 공개 연습용 API(JSONPlaceholder)를 대상으로 작성한 API 자동화 테스트입니다.
- `kakao-api-test/` : 카카오 로컬 API(키워드 장소 검색)를 대상으로 정상 · 경계값 · 예외 · 응답 품질 8개 케이스를 검증하는 테스트 프로젝트입니다. 현재 **8 passed**. REST API 키는 `.env`로 분리합니다.
- `toss-api-test/` : 토스증권 Open API(인증 · 시세 조회)를 대상으로 API 계약 준수 여부와 정상 / 경계 / 예외 응답을 검증하는 테스트 프로젝트입니다. 현재 **8 passed / 1 skipped**.

## 🛠 사용 기술

- Python 3
- pytest
- requests
- 대상 API : [JSONPlaceholder](https://jsonplaceholder.typicode.com) (연습용 공개 API), 카카오 로컬 API (`kakao-api-test/` — 키워드 장소 검색), 토스증권 Open API (`toss-api-test/` — 인증 · 시세 조회)

## 🧪 테스트 항목 (`test_users.py`)

| # | 테스트 | 검증 내용 | 기대 상태 코드 |
|---|--------|-----------|----------------|
| 1 | `test_get_user_success` | 유저 단건 조회 시 `id`·`name` 값 일치 | 200 |
| 2 | `test_get_user_not_found` | 존재하지 않는 유저(9999) 조회 | 404 |
| 3 | `test_create_user` | 유저 생성 후 요청한 `name`·`email`이 그대로 반환되는지 | 201 |
| 4 | `test_update_user` | 유저 정보 수정(PUT) 후 수정 값 반영 여부 | 200 |
| 5 | `test_delete_user` | 유저 삭제(DELETE) | 200 |
| 6 | `test_create_user_with_empty_body` | 빈 JSON(`{}`)으로 생성 요청 (엣지케이스) | 201 |
| 7 | `test_response_header_is_json` | 응답 `Content-Type`에 `application/json` 포함 여부 | 200 |
| 8 | `test_get_multiple_users` | `@pytest.mark.parametrize`로 유저 ID 1~5를 한 번에 조회·검증 | 200 |

- 8개 테스트 함수 중 `test_get_multiple_users`는 파라미터 5건으로 실행되어, 총 **12건**이 수집·실행됩니다.
- 6번은 JSONPlaceholder가 빈 값에도 201을 반환하는 연습용 서버 특성 때문이며, 실제 서비스라면 400 Bad Request가 기대값입니다. (코드 주석에 동일하게 기록)

## ▶️ 실행 방법

```
pip3 install requests pytest
python3 -m pytest test_users.py -v
```

- 특정 테스트만 실행할 때 : `python3 -m pytest test_users.py -v -k "create"`
- 실행 결과(2026-12-11 기준) : `12 passed`

`kakao-api-test/` 는 API 키가 필요합니다.

```
cd kakao-api-test
pip install -r requirements.txt
cp .env.example .env      # KAKAO_REST_API_KEY 값 채우기
python3 -m pytest -v
```

- 실행 결과(2026-12-17) : `8 passed`

`toss-api-test/` 는 별도 가상환경과 API 키가 필요합니다.

```
cd toss-api-test
pip install -r requirements.txt
cp .env.example .env      # TOSS_CLIENT_ID, TOSS_CLIENT_SECRET 값 채우기
pytest -v
```

- `.env` 는 `.gitignore` 에 포함되어 커밋되지 않습니다. 실제 키를 저장소에 올리지 않습니다.

## 📝 학습 기록

### 2026-12-11 DevTools Network & 예외 처리 실습
- **대상**: 네이버 지도 웹 (`map.naver.com`)
- **확인 내용**:
  - `Network` → `Fetch/XHR` 필터로 검색 API(`search`) 요청의 `Headers(Status 200)` 및 `Preview(JSON 응답)` 대조 확인
  - `Throttling(Offline)` 전환 시 네트워크 끊김 상태에서의 화면 예외 처리 동작 확인

### 2026-12-13 Postman API 검증 & Collection Runner 실습
- **대상**: JSONPlaceholder (`https://jsonplaceholder.typicode.com/posts`)
- **확인 내용**:
  - Postman에서 `QA API Practice` Collection을 만들고 `GET /posts` 요청 실행
  - URL 끝에 공백이 포함되어 `404 Not Found`가 발생한 원인을 파악하고, 공백 제거 후 `200 OK` 응답 확인
  - `Tests` 탭에서 `pm.test`로 상태 코드(`200`)와 응답 시간(`1000ms` 미만) 검증 스크립트 작성 → `Test Results (2/2)` 통과
  - Collection Runner(`Start run`)로 일괄 실행하여 전체 통과 리포트 확인

### 2026-12-13 (2차) 카카오 로컬 API 키워드 장소 검색 검증 실습 (Postman)
- **대상**: 카카오 로컬 API — 키워드 장소 검색 (`GET https://dapi.kakao.com/v2/local/search/keyword.json`)
- **사전 설정 및 트러블슈팅**:
  - 카카오 디벨로퍼스에서 앱(`QA-study`) 생성 후 REST API 키 발급 (키 값은 저장소에 기록하지 않음)
  - 인증 헤더 `Authorization: KakaoAK {REST API 키}` 로 요청
  - 첫 요청 시 `403 NotAuthorizedError (disabled OPEN_MAP_AND_LOCAL service)` 발생 → 디벨로퍼스 `제품 설정`에서 카카오맵/로컬 서비스 사용 설정을 켜서 해결
  - `Params` 키를 대문자 `Query`로 넣어 인식되지 않던 것을 소문자 `query`로 교정
- **검증한 케이스 (Postman `pm.test` 스크립트, 본문 없는 GET이라 `Post-response` 사용)**:

| 케이스 | 요청 | 검증 내용 | 결과 |
|--------|------|-----------|------|
| TC-001 (정상) | `query=스타벅스` | 상태 코드 `200` | `Test Results 3/3` PASS |
| TC-002 (스펙) | `query=스타벅스` | `meta`·`documents` 배열 존재, 각 항목에 `place_name` 필드 존재 | 위와 동일 실행에서 PASS |
| TC-009 (응답 품질) | `query=스타벅스` | 응답 시간 `3000ms` 미만 | 위와 동일 실행에서 PASS |
| TC-003 (경계값) | `query=xzxzxzxzxz존재하지않는장소` | 에러가 아닌 `200 OK`, `documents`가 빈 배열(`[]`), `meta.total_count == 0` | `Test Results 2/2` PASS |
| TC-006 (예외) | `Authorization` 헤더 미포함 | `401 Unauthorized`, 에러 메시지(`AccessDeniedError`) 존재 | `Test Results 2/2` PASS |

- **배운 점**: 결과가 없는 검색은 실패가 아니라 `200` + 빈 배열로 정상 응답하고, 인증 헤더 누락은 `401`로 구분된다는 것을 직접 응답으로 확인했습니다. 403과 401은 화면상 "안 됨"으로 똑같이 보이지만 원인이 각각 서비스 비활성화와 인증 실패로 다르기 때문에, 상태 코드와 에러 메시지를 함께 봐야 원인을 좁힐 수 있었습니다.

### 2026-12-13 (3차) 토스증권 Open API 테스트 프로젝트 (`toss-api-test/`)
- **대상**: 토스증권 Open API — `POST /oauth2/token`(OAuth 2.0 Client Credentials Grant), `GET /api/v1/prices`
- **구조**: `src/toss_client.py` 에 토큰 발급 · 시세 조회 함수와 `TossApiError` 를 두고, `tests/test_auth.py` · `tests/test_prices.py` 에서 검증
- **결과**: **8 passed / 1 skipped** (잘못된 키 실패 케이스는 실제 실패 응답 형태를 확인한 뒤 활성화 예정으로 `skip`)

| 테스트 파일 | 검증 내용 |
|---|---|
| `test_auth.py` | `access_token` 비어있지 않음 · `expires_in` 양의 정수 · (skip) 잘못된 키로 인증 실패 |
| `test_prices.py` | 삼성전자(005930) 단건 조회 · 삼성전자 + SK하이닉스(000660) 복수 조회 · `symbols` 형식 위반(`삼성` · `@#$` · 빈 문자열) 400 · 형식 유효 · 미존재 심볼(`"A"*100`)은 `200` + 빈 배열 |

- **경계값 관찰**: 이 API는 입력 형식이 정규식(`^[A-Za-z0-9.,\-]+$`)을 어기면 `400 (invalid-request)`, 형식은 맞지만 실존하지 않는 종목이면 `200` + `{"result": []}` 로 "잘못된 요청"과 "결과 없음"을 명확히 구분합니다.
- **범위 제외**: 주문(매수 · 매도) API는 실거래로 이어질 수 있어 테스트 범위에서 의도적으로 제외했습니다. 조회성 API(인증 · 시세)만 대상입니다.
- **보안**: API 키는 코드에 하드코딩하지 않고 `.env` 로 분리하고 `.env.example` 만 저장소에 두었습니다.

### 2026-12-17 카카오 로컬 API pytest 자동화 (`kakao-api-test/`)
- **대상**: 카카오 로컬 API — 키워드 장소 검색 (`GET https://dapi.kakao.com/v2/local/search/keyword.json`)
- **구조**: `conftest.py` 에 `base_url` · `headers` 공통 fixture(`scope="session"`)와 `.env` 로드를 두고, `test_search.py`(TC-001 ~ 006) · `test_edge_cases.py`(TC-007 ~ 010) 에서 검증
- **결과**: **8 passed, 1 warning in 1.00s** (macOS · Python 3.9.6 · pytest 8.4.2, warning은 macOS LibreSSL 관련 `NotOpenSSLWarning`)

| 케이스 | 검증 내용 | 기대 상태 코드 |
|---|---|---|
| TC-001 | 유효 키워드(`강남역 맛집`) 검색 시 `documents` 비어있지 않고 `place_name` 필드 존재 | 200 |
| TC-002 · 004 | 카페 카테고리(`CE7`) + 반경 `1000m` 조건 검색 시 모든 항목의 `category_group_code`가 `CE7`, `distance` 1000 이하 | 200 |
| TC-005 | `page=1` · `size=5` 요청 시 결과 5건 이하, `meta`에 `is_end` 존재 | 200 |
| TC-006 | 결과 없는 키워드 검색 시 `documents: []`, `meta.total_count == 0` | 200 |
| TC-007 | 필수 파라미터 `query` 누락(`params={}`) | 400 |
| TC-008 | 좌표에 숫자가 아닌 값(`x="invalid"`, `y="invalid"`) | 400 |
| TC-009 | 잘못된 REST API 키(`KakaoAK invalid_key_12345`) | 401 |
| TC-010 | 정상 응답 `Content-Type` 에 `application/json` 포함 | 200 |

- **배운 점**: 설계 단계에서는 `query=""`(빈 문자열)이면 `400`이 올 것으로 예상했지만, 실제로는 `query=""`가 `200 OK`(빈 결과)로 처리되고 `query` 파라미터 자체가 빠진 요청(`params={}`)에서 `400`이 반환됐습니다. 테스트가 실패했을 때 코드를 고치기 전에 **스펙에 대한 가정이 틀렸는지 먼저 확인**하고, TC-007을 "필수 파라미터 누락" 케이스로 다시 정의해 검증했습니다. 카테고리·반경 조건은 한 번의 요청으로 함께 검증(TC-002 · 004)하고, 성공 응답도 상태 코드만이 아니라 응답 데이터에 조건이 실제 반영됐는지 항목 단위로 확인했습니다.
- **보안**: REST API 키는 코드에 하드코딩하지 않고 `.env` 로 분리했으며, 저장소에는 키 이름만 담은 `.env.example` 만 두고 `.env` 는 `.gitignore` 로 제외했습니다.

## 🗺 학습 계획 (예정)

- **카카오 로컬 API 확장** : `kakao-api-test/` 8개 케이스 자동화 완료(2026-12-17, 8 passed). 이후 반경 최대값(20000m) 경계값, 응답 시간 측정, 실패 응답 본문 필드 검증 케이스 추가 예정
- **Postman 심화 실습** : 환경변수(`base_url`) 분리, POST 생성·404 에러 케이스 추가 (예정)
- **`toss-api-test/` 확장** : `skip` 상태인 잘못된 키 인증 실패 테스트 활성화, 호가 · 캔들 조회 테스트 추가 예정
- **API 테스트 확장** : 요청 Payload·응답 헤더·에러 응답(400/401/500) 검증 케이스 추가
- **UI 자동화** : Selenium·Playwright 등 웹 자동화는 아직 학습 전이며, 이후 단계로 계획 중
