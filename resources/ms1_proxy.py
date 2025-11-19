# resources/ms1_proxy.py
from __future__ import annotations

from typing import Dict

from fastapi import APIRouter, Request, Response
from utils.http_client import forward_to_ms1

router = APIRouter(tags=["ms1"])


def _copy_relevant_headers(source_headers) -> Dict[str, str]:
    excluded = {
        "content-length",
        "connection",
        "keep-alive",
        "proxy-authenticate",
        "proxy-authorization",
        "te",
        "trailers",
        "transfer-encoding",
        "upgrade",
    }
    return {
        k: v
        for k, v in source_headers.items()
        if k.lower() not in excluded
    }


# -----------------------------
# Donors
# -----------------------------

@router.get("/donors")
async def list_donors(request: Request) -> Response:
    resp = await forward_to_ms1(
        "GET",
        "/donors",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.post("/donors")
async def create_donor(request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms1(
        "POST",
        "/donors",
        request=request,
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.get("/donors/{donor_id}")
async def get_donor(donor_id: str, request: Request) -> Response:
    # If-None-Match
    resp = await forward_to_ms1(
        "GET",
        f"/donors/{donor_id}",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.put("/donors/{donor_id}")
async def update_donor(donor_id: str, request: Request) -> Response:
    body = await request.json()
    # If-Match
    resp = await forward_to_ms1(
        "PUT",
        f"/donors/{donor_id}",
        request=request,
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.delete("/donors/{donor_id}")
async def delete_donor(donor_id: str, request: Request) -> Response:
    resp = await forward_to_ms1(
        "DELETE",
        f"/donors/{donor_id}",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


# -----------------------------
# Donor subresources: organs / consents
# -----------------------------

@router.get("/donors/{donor_id}/organs")
async def list_organs_for_donor(donor_id: str, request: Request) -> Response:
    resp = await forward_to_ms1(
        "GET",
        f"/donors/{donor_id}/organs",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.post("/donors/{donor_id}/organs")
async def create_organ_for_donor(donor_id: str, request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms1(
        "POST",
        f"/donors/{donor_id}/organs",
        request=request,
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.get("/donors/{donor_id}/consents")
async def list_consents_for_donor(donor_id: str, request: Request) -> Response:
    resp = await forward_to_ms1(
        "GET",
        f"/donors/{donor_id}/consents",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.post("/donors/{donor_id}/consents")
async def create_consent_for_donor(donor_id: str, request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms1(
        "POST",
        f"/donors/{donor_id}/consents",
        request=request,
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


# -----------------------------
# Organs
# -----------------------------

@router.get("/organs")
async def list_organs(request: Request) -> Response:
    resp = await forward_to_ms1(
        "GET",
        "/organs",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.get("/organs/{organ_id}")
async def get_organ(organ_id: str, request: Request) -> Response:
    resp = await forward_to_ms1(
        "GET",
        f"/organs/{organ_id}",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.put("/organs/{organ_id}")
async def update_organ(organ_id: str, request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms1(
        "PUT",
        f"/organs/{organ_id}",
        request=request,
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.delete("/organs/{organ_id}")
async def delete_organ(organ_id: str, request: Request) -> Response:
    resp = await forward_to_ms1(
        "DELETE",
        f"/organs/{organ_id}",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


# -----------------------------
# Consents
# -----------------------------

@router.get("/consents")
async def list_consents(request: Request) -> Response:
    resp = await forward_to_ms1(
        "GET",
        "/consents",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.get("/consents/{consent_id}")
async def get_consent(consent_id: str, request: Request) -> Response:
    resp = await forward_to_ms1(
        "GET",
        f"/consents/{consent_id}",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.put("/consents/{consent_id}")
async def update_consent(consent_id: str, request: Request) -> Response:
    body = await request.json()
    resp = await forward_to_ms1(
        "PUT",
        f"/consents/{consent_id}",
        request=request,
        json=body,
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)


@router.delete("/consents/{consent_id}")
async def delete_consent(consent_id: str, request: Request) -> Response:
    resp = await forward_to_ms1(
        "DELETE",
        f"/consents/{consent_id}",
        request=request,
        params=dict(request.query_params),
    )
    headers = _copy_relevant_headers(resp.headers)
    return Response(content=resp.content, status_code=resp.status_code, headers=headers)
