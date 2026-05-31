from fastapi import APIRouter

from app.models.schemas import (
    StockResponse,
    CompanyResponse,
    HistoricalRecord,
    AnalyticsResponse,
)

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


@router.get("/stock/{symbol}", response_model=StockResponse)
async def stock(symbol: str):
    data = await get_stock_quote(symbol)
    return data


@router.get("/company/{symbol}", response_model=CompanyResponse)
async def company(symbol: str):
    data = await get_company_profile(symbol)
    return data


@router.get("/historical/{symbol}", response_model=list[HistoricalRecord])
async def historical(symbol: str):
    data = await get_historical_data(symbol)
    return data

@router.get("/analytics/{symbol}", response_model=AnalyticsResponse)
async def analytics(symbol: str):
    data = await get_analytics(symbol)
    return data    