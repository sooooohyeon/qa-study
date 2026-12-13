import pytest

from toss_client import TossApiError, get_access_token, get_prices


@pytest.fixture(scope="module")
def access_token():
    return get_access_token()["access_token"]


def test_get_prices_returns_samsung_price(access_token):
    result = get_prices(access_token, "005930")
    assert len(result) > 0
    assert result[0]["symbol"]
    assert result[0]["lastPrice"]


def test_get_prices_multiple_symbols(access_token):
    result = get_prices(access_token, ["005930", "000660"])
    returned_symbols = {item["symbol"] for item in result}
    assert "005930" in returned_symbols
    assert "000660" in returned_symbols


@pytest.mark.parametrize("symbol", ["삼성", "@#$", ""])
def test_get_prices_pattern_violation_raises_400(access_token, symbol):
    with pytest.raises(TossApiError) as exc_info:
        get_prices(access_token, symbol)
    assert exc_info.value.status_code == 400


def test_get_prices_wellformed_but_nonexistent_symbol_returns_empty(access_token):
    result = get_prices(access_token, "A" * 100)
    assert result == []
