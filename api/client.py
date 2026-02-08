"""Base HTTP client for the Supabase Edge Functions API."""

import requests
from config import HEADERS


class APIClient:
    """Thin wrapper around requests that injects auth headers and handles responses."""

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def _url(self, path: str = "") -> str:
        if path:
            return f"{self.base_url}/{path}"
        return self.base_url

    def get(self, path: str = "", params: dict | None = None) -> requests.Response:
        return requests.get(self._url(path), headers=HEADERS, params=params)

    def post(self, path: str = "", json: dict | None = None) -> requests.Response:
        return requests.post(self._url(path), headers=HEADERS, json=json)

    def put(self, path: str = "", json: dict | None = None) -> requests.Response:
        return requests.put(self._url(path), headers=HEADERS, json=json)

    def delete(self, path: str = "") -> requests.Response:
        return requests.delete(self._url(path), headers=HEADERS)
