# kakao-api-test

현재 **8 passed** · 카카오 로컬 API 실제 운영 API 대상 (2026-12-17 기준)

카카오 로컬 API(키워드 장소 검색)를 QA 관점에서 검증하는 파이썬 API 테스트 프로젝트.
기능 구현이 아니라 **API 계약(스펙) 준수 여부, 정상 / 경계값 / 예외 응답 검증**에 초점을 둔다.
Postman으로 먼저 응답을 확인해 기대값을 확정한 뒤, 같은 케이스를 pytest 코드로 옮겼다.

## 테스트 대상 엔드포인트

| 분류 | 엔드포인트 | 설명 |
|---|---|---|
| 장소 검색 | `GET https://dapi.kakao.com/v2/local/search/keyword.json` | `query` 키워드로 장소 검색 (카테고리 · 좌표 · 반경 · 페이지네이션 파라미터 지원) |

인증은 REST API 키를 `Authorization: KakaoAK {REST_API_KEY}` 헤더로 전달한다.

## 프로젝트 구조

```
kakao-api-test/
├── conftest.py         # .env 로딩 + base_url · headers 공통 fixture
├── test_search.py      # 정상 · 경계값 케이스 (TC-001 ~ TC-006)
├── test_edge_cases.py  # 예외 · 응답 품질 케이스 (TC-007 ~ TC-010)
├── requirements.txt
├── .env.example        # 필요한 환경변수 이름만 (실제 키는 .env, 커밋 제외)
└── .gitignore          # .env / __pycache__ / .pytest_cache / *.pyc
```

- `conftest.py`의 `base_url` · `headers`는 `scope="session"` fixture로 두어, 테스트 파일마다 URL·헤더·`.env` 로드 코드를 반복하지 않는다.
- `headers` fixture는 `KAKAO_REST_API_KEY`가 없으면 assert로 먼저 알려, 키 누락을 테스트 실패 원인과 분리해 보여준다.

## 테스트 케이스

| 케이스 | 테스트 함수 | 검증 내용 | 기대 상태 코드 |
|---|---|---|---|
| TC-001 | `test_tc001_keyword_search` | 유효한 키워드(`강남역 맛집`) 검색 시 응답에 `documents`가 비어있지 않고, 첫 항목에 `place_name` 필드 존재 | 200 |
| TC-002 · 004 | `test_tc002_004_category_and_radius` | 카페 카테고리(`CE7`) + 좌표 + 반경 `1000m` 조건 검색 시, 반환된 모든 장소의 `category_group_code`가 `CE7`이고 `distance`가 `1000` 이하 | 200 |
| TC-005 | `test_tc005_pagination_size` | `page=1` · `size=5` 요청 시 결과가 5건 이하이고, `meta`에 `is_end` 존재 | 200 |
| TC-006 | `test_tc006_empty_result` | 결과가 없는 키워드 검색 시 에러가 아닌 `200`, `documents`가 빈 배열, `meta.total_count == 0` | 200 |
| TC-007 | `test_tc007_missing_query_returns_400` | 필수 파라미터 `query`를 아예 넣지 않은 요청(`params={}`) | 400 |
| TC-008 | `test_tc008_invalid_coordinates_returns_400` | 좌표에 숫자가 아닌 값(`x="invalid"`, `y="invalid"`)을 넣은 요청 | 400 |
| TC-009 | `test_tc009_invalid_api_key_returns_401` | 잘못된 REST API 키(`KakaoAK invalid_key_12345`)로 요청 | 401 |
| TC-010 | `test_tc010_content_type_is_json` | 정상 응답의 `Content-Type` 헤더에 `application/json` 포함 | 200 |

## 실행 방법

```bash
cd kakao-api-test
pip install -r requirements.txt

# 최초 1회: .env 파일에 본인 REST API 키 설정
cp .env.example .env
# .env → KAKAO_REST_API_KEY=발급받은_키

python3 -m pytest -v
```

- 특정 케이스만 실행: `python3 -m pytest -v -k "tc007"`
- 실행 결과(2026-12-17, macOS · Python 3.9.6 · pytest 8.4.2): **8 passed, 1 warning in 1.00s**
  - warning은 `NotOpenSSLWarning`(macOS 시스템 파이썬의 LibreSSL 관련)으로 테스트 결과에는 영향 없음.

## 주요 QA 인사이트

**1. 설계한 기대값과 실제 응답이 달라 케이스를 다시 나눈 지점 (TC-007)**
- 설계 단계에서는 `query=""`(빈 문자열)이면 `400`이 올 것으로 예상했다.
- 실제로 실행해보니 카카오 로컬 API는 `query=""`를 `200 OK`(빈 결과)로 처리하고, **`query` 파라미터 자체가 빠진 요청(`params={}`)에서 `400`** 을 반환했다.
- 그래서 TC-007을 "빈 검색어"가 아니라 **"필수 파라미터 누락"** 케이스로 정의를 고쳐 검증했다. 테스트가 실패했을 때 코드를 고치는 대신, 먼저 **스펙에 대한 내 가정이 틀렸는지** 확인하는 순서가 필요하다는 것을 배웠다.

**2. "결과 없음"과 "잘못된 요청"의 구분**
- 결과가 없는 검색은 실패가 아니라 `200` + 빈 배열(`documents: []`, `total_count: 0`), 필수 파라미터 누락과 잘못된 좌표는 `400`, 인증 실패는 `401`로 응답이 명확히 갈린다.
- 상태 코드만 보고 "안 됨"으로 판단하지 않고, `documents` · `meta` · 에러 응답 본문까지 함께 확인해야 원인을 좁힐 수 있다.

**3. 성공 응답의 내용까지 검증**
- TC-002·004는 상태 코드만 보지 않고, 요청한 조건(카테고리 `CE7`, 반경 `1000m`)이 **응답 데이터에 실제로 반영됐는지** 항목 단위로 확인한다. 요청은 200으로 성공했지만 조건이 무시되는 경우를 잡기 위한 검증이다.

**4. API 키 분리**
- REST API 키는 코드에 하드코딩하지 않고 `.env`(`python-dotenv`)로 분리했고, 저장소에는 키 이름만 담은 `.env.example`만 올린다. `.env`는 `.gitignore`로 커밋에서 제외한다.

## ⚠️ 보안 주의사항

- `.env`는 절대 커밋하지 않는다 (`.gitignore`에 포함).
- 테스트 코드 · README · 실행 로그 어디에도 실제 REST API 키 값을 남기지 않는다.
- 노출된 키가 있다면 카카오 디벨로퍼스에서 즉시 재발급한다.
