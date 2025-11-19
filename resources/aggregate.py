from __future__ import annotations

from fastapi import APIRouter
from utils.http_client import forward_to_ms1, forward_to_ms2
import asyncio

router = APIRouter(tags=["aggregate"])


@router.get("/snapshot/inventory")
async def snapshot_inventory():
    """
    Fetch a snapshot of current organs (from MS1) and needs (from MS2) in parallel.

    This endpoint demonstrates:
    - Composite microservice calling multiple atomic services
    - Parallel execution using asyncio.gather
    """

    organs_task = forward_to_ms1("GET", "/organs", params={"limit": 100, "offset": 0})
    needs_task = forward_to_ms2("GET", "/needs", params={"limit": 100, "offset": 0})

    organs_resp, needs_resp = await asyncio.gather(organs_task, needs_task)

    # 简单错误处理：如果有一个不是 200，就直接透传状态
    if organs_resp.status_code != 200 or needs_resp.status_code != 200:
        return {
            "organs_status": organs_resp.status_code,
            "needs_status": needs_resp.status_code,
            "organs": organs_resp.text,
            "needs": needs_resp.text,
        }

    return {
        "organs": organs_resp.json(),
        "needs": needs_resp.json(),
    }
