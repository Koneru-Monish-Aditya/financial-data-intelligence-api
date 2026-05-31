<img width="2474" height="1642" alt="image" src="https://github.com/user-attachments/assets/e518bb6c-3a7c-45aa-a9ff-3c51feecb95d" />

# Financial Data Intelligence API

A FastAPI-based financial data service that provides stock quotes, company information, historical market data, and basic financial analytics.

## Features

* Real-time stock quote retrieval
* Company profile information
* Historical stock price data
* Financial analytics
* Response validation
* Dockerized deployment
* Interactive API documentation via Swagger

## Technology Stack

* Python
* FastAPI
* Pydantic
* HTTPX
* Docker
* Alpha Vantage API

## Project Structure

```text
app/
├── api/
├── core/
├── models/
├── services/
```

## Endpoints

### Health Check

```http
GET /health
```

### Stock Quote

```http
GET /stock/{symbol}
```

### Company Profile

```http
GET /company/{symbol}
```

### Historical Data

```http
GET /historical/{symbol}
```

Returns the most recent 30 trading days.

### Analytics

```http
GET /analytics/{symbol}
```

Provides:

* Current close
* 30-day high
* 30-day low
* Average close
* Return percentage

## Running Locally

Create virtual environment:

```bash
python -m venv ai-env
source ai-env/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Running with Docker

Build image:

```bash
docker build -t financial-api .
```

Run container:

```bash
docker run -p 8000:8000 financial-api
```

Open:

```text
http://localhost:8000/docs
```

## Future Improvements

* AI-powered financial analysis
* Forecasting models
* Automated testing
* Cloud deployment
* CI/CD pipeline
