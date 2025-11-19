# utils/http_client.py
from __future__ import annotations

import os
from typing import Any, Dict, Optional

import httpx
from fastapi import Request

MS1_BASE_URL = os.environ.get("MS1_BASE_URL", "https://donor-registry-service-730071231868.us-central1.run.app").rstrip("/")
MS2_BASE_URL = os.environ.get("MS2_BASE_URL", "https://recipient-waitlist-service-695815011556.us-east1.run.app").rstrip("/")

if not MS1_BASE_URL or not MS2_BASE_URL:
    print("[WARN] MS1_BASE_URL or MS2_BASE_URL not set. Remember to export them!")

ALLOWED_FORWARD_HEADERS = {
    "if-none-match",
    "if-match",
    "content-type",
}


def _build_forward_headers(
    request: Optional[Request],
    extra_headers: Optional[Dict[str, str]] = None,
) -> Dict[str, str]:

    headers: Dict[str, str] = {}

    if request is not None:
        for h, v in request.headers.items():
            h_lower = h.lower()
            if h_lower in ALLOWED_FORWARD_HEADERS:
                headers[h] = v

    if extra_headers:
        headers.update(extra_headers)

    return headers


async def forward_to_ms1(
    method: str,
    path: str,
    *,
    request: Optional[Request] = None,
    params: Optional[Dict[str, Any]] = None,
    json: Any = None,
    headers: Optional[Dict[str, str]] = None,
) -> httpx.Response:
    url = f"{MS1_BASE_URL}{path}"
    forward_headers = _build_forward_headers(request, headers)

    async with httpx.AsyncClient() as client:
        resp = await client.request(
            method=method,
            url=url,
            params=params,
            json=json,
            headers=forward_headers or None,
        )
    return resp


async def forward_to_ms2(
    method: str,
    path: str,
    *,
    request: Optional[Request] = None,
    params: Optional[Dict[str, Any]] = None,
    json: Any = None,
    headers: Optional[Dict[str, str]] = None,
) -> httpx.Response:
    url = f"{MS2_BASE_URL}{path}"
    forward_headers = _build_forward_headers(request, headers)

    async with httpx.AsyncClient() as client:
        resp = await client.request(
            method=method,
            url=url,
            params=params,
            json=json,
            headers=forward_headers or None,
        )
    return resp
