from typing import Any

import requests


class ReqresClient:
    """Small wrapper around requests for the ReqRes demo API.

    Interview note:
    This keeps API setup in one place. If headers, auth, retries, or logging are
    added later, tests do not need to change.
    """

    def __init__(self, base_url: str, api_key: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "Content-Type": "application/json",
                "x-api-key": api_key,
            }
        )

    def get_users(self, page: int = 2) -> requests.Response:
        return self.session.get(f"{self.base_url}/api/users", params={"page": page}, timeout=10)

    def login(self, payload: dict[str, Any]) -> requests.Response:
        return self.session.post(f"{self.base_url}/api/login", json=payload, timeout=10)
