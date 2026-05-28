from fastapi import APIRouter
from app.services.finance_service import get_stock_quote

router = APIRouter()

@router.get("/health")
def health():
    return{"status": "ok"}

@router.get("/stock/{symbol}")
async def stock(symbol: str):
    data = await get_stock_quote(symbol)
    return data    