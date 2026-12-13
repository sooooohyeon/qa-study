import pytest

import config
from toss_client import TossApiError, get_access_token


def test_get_access_token_returns_non_empty_token():
    token_data = get_access_token()
    assert token_data["access_token"]


def test_get_access_token_expires_in_is_positive_int():
    token_data = get_access_token()
    assert isinstance(token_data["expires_in"], int)
    assert token_data["expires_in"] > 0


@pytest.mark.skip(reason="잘못된 키 테스트는 실제 실패 응답 형태 확인 후 활성화 예정")
def test_get_access_token_fails_with_invalid_credentials(monkeypatch):
    monkeypatch.setattr(config, "TOSS_CLIENT_ID", "invalid_id")
    monkeypatch.setattr(config, "TOSS_CLIENT_SECRET", "invalid_secret")

    with pytest.raises(TossApiError):
        get_access_token()
