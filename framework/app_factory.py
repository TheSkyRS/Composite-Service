from __future__ import annotations

from fastapi import FastAPI
from resources import api

def create_app() -> FastAPI:
    app = FastAPI(
        title="Composite Gateway Service",
        description=(
            "Composite microservice that exposes MS1 + MS2 APIs and delegates "
            "requests to the underlying atomic microservices."
        ),
        version="0.1.0",
    )

    app.include_router(api)

    return app
