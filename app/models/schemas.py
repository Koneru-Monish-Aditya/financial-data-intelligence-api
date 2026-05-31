from pydantic import BaseModel


class StockResponse(BaseModel):
    symbol: str
    open: str
    high: str
    low: str
    price: float
    volume: int
    latest_trading_day: str
    previous_close: str
    change: str
    change_percent: str

class CompanyResponse(BaseModel):
    symbol: str
    name: str
    description: str
    sector: str
    industry: str
    country: str
    market_capitalization: int
    pe_ratio: float
    eps: float

class HistoricalRecord(BaseModel):
    date: str
    open: float
    high: float
    low: float
    close: float
    volume: int    

class AnalyticsResponse(BaseModel):
    symbol: str
    current_close: float
    thirty_day_high: float
    thirty_day_low: float
    average_close: float
    return_percent: float