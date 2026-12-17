import requests


def test_tc007_missing_query_returns_400(base_url, headers):
    res = requests.get(base_url, headers=headers, params={})
    assert res.status_code == 400


def test_tc008_invalid_coordinates_returns_400(base_url, headers):
    params = {"query": "카페", "x": "invalid", "y": "invalid", "radius": 1000}
    res = requests.get(base_url, headers=headers, params=params)
    assert res.status_code == 400


def test_tc009_invalid_api_key_returns_401(base_url):
    bad_headers = {"Authorization": "KakaoAK invalid_key_12345"}
    res = requests.get(base_url, headers=bad_headers, params={"query": "강남역"})
    assert res.status_code == 401


def test_tc010_content_type_is_json(base_url, headers):
    res = requests.get(base_url, headers=headers, params={"query": "강남역"})
    assert res.status_code == 200
    assert "application/json" in res.headers.get("Content-Type", "")
