import random

def market_trend(city):
    growth = growth_score(10)

    return {
        "city": city,
        "predicted_growth": growth,
        "risk_level": risk_level(),
        "confidence": random.randint(70, 95)
    }


def rental_forecast(city):
    yield_rate = rental_yield()

    return {
        "city": city,
        "predicted_yield": yield_rate
    }


def price_forecast(price, years):
    return forecast_price(price, years)


def growth_score(value):
    return round(random.uniform(6, 14), 2)

def rental_yield():
    return round(random.uniform(2, 4), 2)

def investment_rating():
    return round(random.uniform(6.5, 9), 1)

def risk_level():
    return random.choice(["Low", "Moderate", "High"])

def forecast_price(price, years):
    rate = random.uniform(6, 12)
    future = price * ((1 + rate/100) ** years)
    
    return {
        "future_price": round(future),
        "growth_rate": round(rate, 2)
    }
