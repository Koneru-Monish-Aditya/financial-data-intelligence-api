from fastapi import APIRouter
from app.services.finance_service import get_company_profile

router = APIRouter()

@router.get("/health")
def health():
    return{"status": "ok"}

@router.get("/company/{symbol}")
async def company(symbol: str):
    data = await get_company_profile(symbol)
    return data    