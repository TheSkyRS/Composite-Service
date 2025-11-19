from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def root():
    return {"message": "Composite MicroService API — see /docs"}