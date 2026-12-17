import os
import pytest
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture(scope="session")
def base_url():
    return "https://dapi.kakao.com/v2/local/search/keyword.json"

@pytest.fixture(scope="session")
def headers():
    api_key = os.getenv("KAKAO_REST_API_KEY")
    assert api_key, "KAKAO_REST_API_KEY가 .env에 설정되어 있지 않습니다."
    return {"Authorization": f"KakaoAK {api_key}"}
