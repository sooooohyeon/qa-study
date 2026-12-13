# QA 자동화 스터디

QA 엔지니어로 일하면서 테스트 자동화 역량을 쌓기 위해 공부한 내용을 기록하는 저장소입니다.

## 📂 구성

```
qa-study/
├── README.md       # 학습 기록 및 실행 방법
└── test_users.py   # JSONPlaceholder 대상 API 자동화 테스트 (pytest + requests)
```

- `test_users.py` : 공개 연습용 API(JSONPlaceholder)를 대상으로 작성한 API 자동화 테스트입니다.

## 🛠 사용 기술

- Python 3
- pytest
- requests
- 대상 API : [JSONPlaceholder](https://jsonplaceholder.typicode.com) (연습용 공개 API)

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

## 🗺 학습 계획 (예정)

- **Postman 심화 실습** : 환경변수(`base_url`) 분리, POST 생성·404 에러 케이스 추가 (예정)
- **API 테스트 확장** : 요청 Payload·응답 헤더·에러 응답(400/401/500) 검증 케이스 추가
- **UI 자동화** : Selenium·Playwright 등 웹 자동화는 아직 학습 전이며, 이후 단계로 계획 중
