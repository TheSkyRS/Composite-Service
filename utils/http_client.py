from __future__ import annotations

import os
from typing import Any, Dict, Optional

import httpx

MS1_BASE_URL = os.environ.get("MS1_BASE_URL", "https://donor-registry-service-730071231868.us-central1.run.app").rstrip("/")
MS2_BASE_URL = os.environ.get("MS2_BASE_URL", "https://recipient-waitlist-service-695815011556.us-east1.run.app").rstrip("/")

if not MS1_BASE_URL or not MS2_BASE_URL:
    print("[WARN] MS1_BASE_URL or MS2_BASE_URL not set. Remember to export them!")


async def forward_to_ms1(
    method: str,
    path: str,
    *,
    params: Optional[Dict[str, Any]] = None,
    json: Any = None,
    headers: Optional[Dict[str, str]] = None,
) -> httpx.Response:
    url = f"{MS1_BASE_URL}{path}"
    async with httpx.AsyncClient() as client:
        resp = await client.request(
            method=method,
            url=url,
            params=params,
            json=json,
            headers=headers,
        )
    return resp


async def forward_to_ms2(
    method: str,
    path: str,
    *,
    params: Optional[Dict[str, Any]] = None,
    json: Any = None,
    headers: Optional[Dict[str, str]] = None,
) -> httpx.Response:
    url = f"{MS2_BASE_URL}{path}"
    async with httpx.AsyncClient() as client:
        resp = await client.request(
            method=method,
            url=url,
            params=params,
            json=json,
            headers=headers,
        )
    return resp
