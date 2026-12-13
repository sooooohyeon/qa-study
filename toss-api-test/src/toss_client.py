import requests

import config

BASE_URL = "https://openapi.tossinvest.com"
TOKEN_URL = f"{BASE_URL}/oauth2/token"


class TossApiError(Exception):
    def __init__(self, status_code, message):
        self.status_code = status_code
        self.message = message
        super().__init__(f"토스 API 요청 실패 [{status_code}]: {message}")


def get_access_token():
    response = requests.post(
        TOKEN_URL,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "grant_type": "client_credentials",
            "client_id": config.TOSS_CLIENT_ID,
            "client_secret": config.TOSS_CLIENT_SECRET,
        },
        timeout=10,
    )

    if response.status_code != 200:
        try:
            error_message = response.json()
        except ValueError:
            error_message = response.text
        raise TossApiError(response.status_code, error_message)

    return response.json()


def get_prices(access_token, symbols):
    if isinstance(symbols, (list, tuple)):
        symbols = ",".join(symbols)

    response = requests.get(
        f"{BASE_URL}/api/v1/prices",
        headers={"Authorization": f"Bearer {access_token}"},
        params={"symbols": symbols},
        timeout=10,
    )

    if response.status_code != 200:
        try:
            error_message = response.json()
        except ValueError:
            error_message = response.text
        raise TossApiError(response.status_code, error_message)

    return response.json()["result"]
