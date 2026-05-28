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
        "price": data["05. price"],
        "volume": data["06. volume"],
        "latest_trading_day": data["07. latest trading day"],
        "previous_close": data["08. previous close"],
        "change": data["09. change"],
        "change_percent": data["10. change percent"],
        }