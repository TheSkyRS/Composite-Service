# resources/aggregate.py
from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Dict, Tuple

import httpx
from fastapi import APIRouter, Query
from utils.http_client import MS1_BASE_URL, MS2_BASE_URL

router = APIRouter(tags=["aggregate"])

logger = logging.getLogger(__name__)

executor = ThreadPoolExecutor(max_workers=4)


def _fetch_organs(limit: int) -> Tuple[int, Any]:
    url = f"{MS1_BASE_URL}/organs"
    params: Dict[str, Any] = {"limit": limit, "offset": 0}

    with httpx.Client() as client:
        resp = client.get(url, params=params)
        status = resp.status_code
        try:
            data = resp.json()
        except Exception:
            data = resp.text
    return status, data


def _fetch_needs(limit: int) -> Tuple[int, Any]:
    url = f"{MS2_BASE_URL}/needs"
    params: Dict[str, Any] = {"limit": limit}

    with httpx.Client() as client:
        resp = client.get(url, params=params)
        status = resp.status_code
        try:
            data = resp.json()
        except Exception:
            data = resp.text
    return status, data


@router.get("/snapshot/inventory")
def snapshot_inventory(
    limit: int = Query(default=50, ge=1, le=200, description="Max organs/needs to fetch from each service"),
):
    """
    Get a snapshot of current organs (from MS1) and needs (from MS2), in parallel.

    This endpoint demonstrates:
    - Composite microservice calling two atomic microservices (MS1 + MS2)
    - Parallel execution using a ThreadPoolExecutor (threads), as required by the spec
    """

    organs_future = executor.submit(_fetch_organs, limit)
    needs_future = executor.submit(_fetch_needs, limit)

    organs_status, organs_data = organs_future.result()
    needs_status, needs_data = needs_future.result()

    return {
        "organs_status": organs_status,
        "needs_status": needs_status,
        "organs": organs_data,
        "needs": needs_data,
    }
