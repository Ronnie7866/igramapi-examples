"""Tiny helper shared by the Python examples. Set IGRAMAPI_KEY in your environment."""

import os
import sys

import requests

BASE_URL = "https://api.igramapi.com"


def _key() -> str:
    key = os.environ.get("IGRAMAPI_KEY")
    if not key:
        sys.exit("Set IGRAMAPI_KEY first. Get a free key (100 credits a month) at https://app.igramapi.com/register")
    return key


def get(path: str, **params) -> dict:
    """GET an endpoint and return the JSON body. Raises on errors. Errors on our side (5xx) and invalid requests (400, 422) are refunded; a 404 or private-account result is a completed lookup and costs its credits."""
    response = requests.get(
        BASE_URL + path,
        params={k: v for k, v in params.items() if v is not None},
        headers={"Authorization": f"Bearer {_key()}"},
        timeout=60,
    )
    if response.status_code >= 400:
        error = response.json().get("error", {})
        raise RuntimeError(f"{response.status_code} {error.get('code')}: {error.get('message')}")
    return response.json()


def post(path: str, body: dict) -> dict:
    response = requests.post(BASE_URL + path, json=body, headers={"Authorization": f"Bearer {_key()}"}, timeout=120)
    if response.status_code >= 400:
        error = response.json().get("error", {})
        raise RuntimeError(f"{response.status_code} {error.get('code')}: {error.get('message')}")
    return response.json()


def all_pages(path: str, max_pages: int = 10, **params):
    """Yield items page by page, following page.end_cursor until has_next_page is false."""
    cursor = None
    for _ in range(max_pages):
        data = get(path, cursor=cursor, **params)
        yield from data.get("items", [])
        page = data.get("page") or {}
        if not page.get("has_next_page"):
            return
        cursor = page.get("end_cursor")
