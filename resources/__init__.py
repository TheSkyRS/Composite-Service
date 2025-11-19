from fastapi import APIRouter

from .ms1_proxy import router as ms1
from .ms2_proxy import router as ms2
from .aggregate import router as aggregate
from .root import router as root

api = APIRouter()
api.include_router(root)
api.include_router(ms1)
api.include_router(ms2)
api.include_router(aggregate)