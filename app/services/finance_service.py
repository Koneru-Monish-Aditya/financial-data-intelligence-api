import httpx
from app.core.config import AV_API_KEY

BASE_URL = "https://www.alphavantage.co/query"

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