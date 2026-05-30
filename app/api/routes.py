from fastapi import APIRouter

from app.services.finance_service import (
    get_stock_quote,
    get_company_profile,
    get_historical_data,
    get_analytics,
)

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok"}


@router.get("/stock/{symbol}")
async def stock(symbol: str):
    data = await get_stock_quote(symbol)
    return data


@router.get("/company/{symbol}")
async def company(symbol: str):
    data = await get_company_profile(symbol)
    return data


@router.get("/historical/{symbol}")
async def historical(symbol: str):
    data = await get_historical_data(symbol)
    return data

@router.get("/analytics/{symbol}")
async def analytics(symbol: str):
    data = await get_analytics(symbol)
    return data    