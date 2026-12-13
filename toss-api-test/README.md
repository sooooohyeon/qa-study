# toss-api-test

현재 8 passed / 1 skipped · 토스증권 실제 운영 API 대상

토스증권 Open API를 QA 관점에서 검증하는 파이썬 API 테스트 프로젝트.
기능 구현이 아니라 **API 계약(스펙) 준수 여부, 정상/경계/예외 응답 검증**에 초점을 둔다.

## 테스트 대상 엔드포인트

| 분류 | 엔드포인트 | 설명 |
|---|---|---|
| 인증 | `POST /oauth2/token` | OAuth 2.0 Client Credentials Grant로 access_token 발급 |
| 시세 조회 | `GET /api/v1/prices` | `symbols` 파라미터로 종목 현재가 조회 |

인증/시세 클라이언트 코드는 `src/toss_client.py`에 있다.

## 테스트 목록

### `tests/test_auth.py`
| 테스트 | 검증 내용 |
|---|---|
| `test_get_access_token_returns_non_empty_token` | 토큰 발급 성공 시 `access_token`이 비어있지 않은지 |
| `test_get_access_token_expires_in_is_positive_int` | 응답의 `expires_in`이 존재하고 양의 정수인지 |
| `test_get_access_token_fails_with_invalid_credentials` *(skip)* | 잘못된 키로 인증 시 실패하는지 — 실제 실패 응답 형태 확인 후 활성화 예정 |

### `tests/test_prices.py`
| 테스트 | 검증 내용 |
|---|---|
| `test_get_prices_returns_samsung_price` | 삼성전자(005930) 조회 시 `result`가 비어있지 않고 `symbol`, `lastPrice`가 있는지 |
| `test_get_prices_multiple_symbols` | 삼성전자+SK하이닉스(000660) 복수 종목 동시 조회가 되는지 |
| `test_get_prices_pattern_violation_raises_400` *(parametrize)* | `symbols` 형식 위반(한글/특수문자/빈 문자열) 시 400 에러가 발생하는지 |
| `test_get_prices_wellformed_but_nonexistent_symbol_returns_empty` | 형식은 유효하나 실존하지 않는 심볼 조회 시 빈 배열을 반환하는지 |

## 무효 입력 관찰 결과 (`symbols` 파라미터)

| 입력 유형 | 예시 | 상태코드 | 응답 |
|---|---|---|---|
| 형식 위반 (한글) | `"삼성"` | 400 | `error.code = "invalid-request"`, Pattern 위반 |
| 형식 위반 (특수문자) | `"@#$"` | 400 | 동일 |
| 형식 위반 (빈 문자열) | `""` | 400 | 동일 |
| 형식 유효, 미존재 종목 | `"A"*100` | 200 | `{"result": []}` |

→ API는 **입력 형식 자체가 정규식(`^[A-Za-z0-9.,\-]+$`)을 어기면 400**, **형식은 맞지만 실존하지 않는 종목이면 200 + 빈 배열**로 응답을 명확히 구분한다.

## 실행 방법

```bash
# 1. 가상환경 활성화
source venv/bin/activate

# 2. .env 설정 (최초 1회)
cp .env.example .env
# .env를 열어 TOSS_CLIENT_ID, TOSS_CLIENT_SECRET 값을 채운다

# 3. 테스트 실행
pytest -v
```

## 알려진 경고

- `NotOpenSSLWarning` (urllib3 v2 관련 LibreSSL 경고): macOS 시스템 파이썬 환경에서 발생하는 무해한 경고로, 테스트 결과에는 영향 없음.

## ⚠️ 보안 주의사항

- `.env`는 절대 커밋하지 않는다 (`.gitignore`에 포함되어 있음). 실제 키가 담긴 `.env`를 공유 저장소에 올리지 말 것.
- **주문(매수/매도) API는 실거래 테스트를 하지 않는다.** 본 프로젝트는 조회성 API(인증, 시세)만 대상으로 하며, 실계좌 주문 실행은 범위 밖이다.
