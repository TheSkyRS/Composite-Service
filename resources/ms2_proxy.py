from __future__ import annotations

from typing import Dict

from fastapi import APIRouter, Request, Response
from utils.http_client import forward_to_ms2

router = APIRouter(tags=["ms2"])


def _copy_relevant_headers(source_headers) -> Dict[str, str]:
    excluded = {"content-length", "connection", "keep-alive", "proxy-authenticate",
                "proxy-authorization", "te", "trailers", "transfer-encoding", "upgrade"}
    return {
        k: v
        for k, v in source_headers.items()
        if k.lower() not in excluded
    }


# -----------------------------
# Recipients
# -----------------------------

@router.get("/recipients")
async def list_recipients(request: Request) -> Response:
    resp = await forward_to_ms2(
        "GET",
        "/recipients",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.post("/recipients")
async def create_recipient(request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms2("POST", "/recipients", json=body)
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.get("/recipients/{recipient_id}")
async def get_recipient(recipient_id: str, request: Request) -> Response:
    resp = await forward_to_ms2(
        "GET",
        f"/recipients/{recipient_id}",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.put("/recipients/{recipient_id}")
async def update_recipient(recipient_id: str, request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms2(
        "PUT",
        f"/recipients/{recipient_id}",
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.delete("/recipients/{recipient_id}")
async def delete_recipient(recipient_id: str, request: Request) -> Response:
    resp = await forward_to_ms2(
        "DELETE",
        f"/recipients/{recipient_id}",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)

# --- /recipients/{recipient_id}/needs (subresource) ---

@router.get("/recipients/{recipient_id}/needs")
async def list_needs_for_recipient(recipient_id: str, request: Request) -> Response:
    """
    Proxy for MS2: GET /recipients/{recipient_id}/needs
    Supports same query params as MS2 (organ_type, status, limit).
    """
    resp = await forward_to_ms2(
        "GET",
        f"/recipients/{recipient_id}/needs",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers=headers,
    )


@router.post("/recipients/{recipient_id}/needs")
async def create_need_for_recipient(recipient_id: str, request: Request) -> Response:
    """
    Proxy for MS2: POST /recipients/{recipient_id}/needs
    Body is forwarded verbatim.
    """
    body = await request.json()
    resp = await forward_to_ms2(
        "POST",
        f"/recipients/{recipient_id}/needs",
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers=headers,
    )



# -----------------------------
# Hospitals
# -----------------------------

@router.get("/hospitals")
async def list_hospitals(request: Request) -> Response:
    resp = await forward_to_ms2(
        "GET",
        "/hospitals",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.post("/hospitals")
async def create_hospital(request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms2("POST", "/hospitals", json=body)
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.get("/hospitals/{hospital_id}")
async def get_hospital(hospital_id: str, request: Request) -> Response:
    resp = await forward_to_ms2(
        "GET",
        f"/hospitals/{hospital_id}",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.put("/hospitals/{hospital_id}")
async def update_hospital(hospital_id: str, request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms2(
        "PUT",
        f"/hospitals/{hospital_id}",
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.delete("/hospitals/{hospital_id}")
async def delete_hospital(hospital_id: str, request: Request) -> Response:
    resp = await forward_to_ms2(
        "DELETE",
        f"/hospitals/{hospital_id}",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


# -----------------------------
# Needs
# -----------------------------

@router.get("/needs")
async def list_needs(request: Request) -> Response:
    resp = await forward_to_ms2(
        "GET",
        "/needs",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.post("/needs")
async def create_need(request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms2("POST", "/needs", json=body)
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.get("/needs/{need_id}")
async def get_need(need_id: str, request: Request) -> Response:
    resp = await forward_to_ms2(
        "GET",
        f"/needs/{need_id}",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.put("/needs/{need_id}")
async def update_need(need_id: str, request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms2(
        "PUT",
        f"/needs/{need_id}",
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.delete("/needs/{need_id}")
async def delete_need(need_id: str, request: Request) -> Response:
    resp = await forward_to_ms2(
        "DELETE",
        f"/needs/{need_id}",
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)
