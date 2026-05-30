import httpx
from fastapi import HTTPException
from app.core.config import AV_API_KEY

BASE_URL = "https://www.alphavantage.co/query"

def validate_symbol(data): #if not in data changed to this, because for historical data, the error message is in a different format.
    if "Error Message" in data:
        raise HTTPException(
            status_code=404,
            detail="Stock symbol not found"
        )

async def get_stock_quote(symbol: str):
    url = (
        f"{BASE_URL}"
        f"?function=GLOBAL_QUOTE"
        f"&symbol={symbol}"
        f"&apikey={AV_API_KEY}"
    )
    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    data = response.json()["Global Quote"]
    
    validate_symbol(data)

    return {
        "symbol": data["01. symbol"],
        "open": data["02. open"],
        "high": data["03. high"],
        "low": data["04. low"],
        "price": float(data["05. price"]),
        "volume": int(data["06. volume"]),
        "latest_trading_day": data["07. latest trading day"],
        "previous_close": data["08. previous close"],
        "change": data["09. change"],
        "change_percent": data["10. change percent"],
        }

async def get_company_profile(symbol: str):
    url = (
        f"{BASE_URL}"
        f"?function=OVERVIEW"
        f"&symbol={symbol}"
        f"&apikey={AV_API_KEY}"
        )
    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    data = response.json()

    validate_symbol(data)

    return {
        "symbol": data["Symbol"],
        "name": data["Name"],
        "description": data["Description"],
        "sector": data["Sector"],
        "industry": data["Industry"],
        "country": data["Country"],
        "market_capitalization": int(data["MarketCapitalization"]),
        "pe_ratio": float(data["PERatio"]),
        "eps": float(data["EPS"]),
    }

async def get_historical_data(symbol: str):
    url = (
            f"{BASE_URL}"
            f"?function=TIME_SERIES_DAILY"
            f"&symbol={symbol}"
            f"&apikey={AV_API_KEY}"
        )
    async with httpx.AsyncClient() as client:
            response = await client.get(url)

    data = response.json()
    print(response.json())

    validate_symbol(data)
    
    daily_data = data["Time Series (Daily)"]
    result = []

    for date, values in list(daily_data.items())[:30]:  # Get last 30 days  
        result.append(
            {
                "date": date,
                "open": float(values["1. open"]),
                "high": float(values["2. high"]),
                "low": float(values["3. low"]),
                "close": float(values["4. close"]),
                "volume": int(values["5. volume"]),
            })

    return result

async def get_analytics(symbol: str):
    historical_data = await get_historical_data(symbol)   #We are reusing our own service. Not calling Alpha Vantage again.
    
    close_prices = []
    
    for data in historical_data:
        close_prices.append(data["close"])
    
    current_close = close_prices[0]    

    high_price = max(close_prices)

    low_price = min(close_prices)

    average_close = sum(close_prices) / len(close_prices)

    oldest_close = close_prices[-1]

    return_percent = ((current_close - oldest_close)/ oldest_close) * 100

    return {
    "symbol": symbol,
    "current_close": round(current_close, 2),
    "30_day_high": round(high_price, 2),
    "30_day_low": round(low_price, 2),
    "average_close": round(average_close, 2),
    "return_percent": round(return_percent, 2),
            }

