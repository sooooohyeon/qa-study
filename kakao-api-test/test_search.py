import requests


def test_tc001_keyword_search(base_url, headers):
    res = requests.get(base_url, headers=headers, params={"query": "강남역 맛집"})
    assert res.status_code == 200
    data = res.json()
    assert len(data["documents"]) > 0
    assert "place_name" in data["documents"][0]


def test_tc002_004_category_and_radius(base_url, headers):
    params = {
        "query": "카페",
        "category_group_code": "CE7",
        "x": "127.0276",
        "y": "37.4979",
        "radius": 1000,
    }
    res = requests.get(base_url, headers=headers, params=params)
    assert res.status_code == 200
    docs = res.json()["documents"]
    assert len(docs) > 0
    for doc in docs:
        assert doc["category_group_code"] == "CE7"
        assert int(doc["distance"]) <= 1000


def test_tc005_pagination_size(base_url, headers):
    res = requests.get(base_url, headers=headers, params={"query": "스타벅스", "page": 1, "size": 5})
    assert res.status_code == 200
    data = res.json()
    assert len(data["documents"]) <= 5
    assert "is_end" in data["meta"]


def test_tc006_empty_result(base_url, headers):
    res = requests.get(base_url, headers=headers, params={"query": "ㅁㄴㅇㄹㅋㅌㅊㅍ99999없는장소"})
    assert res.status_code == 200
    data = res.json()
    assert data["documents"] == []
    assert data["meta"]["total_count"] == 0
