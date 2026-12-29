from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import httpx

from app.core.config import get_settings

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


async def get_coordinates(
    city: str,
    country_code: str | None = None,
) -> list[dict]:
    """Retrieve matching geographic locations for a city."""

    params = {
        "name": city,
        "count": 5,
        "language": "en",
        "format": "json",
    }

    if country_code:
        params["countryCode"] = country_code.upper()

    async with httpx.AsyncClient(
        timeout=get_settings().http_timeout,
    ) as client:
        response = await client.get(
            GEOCODING_URL,
            params=params,
        )
        response.raise_for_status()

    results = response.json().get("results", [])

    return [
        {
            "city": item["name"],
            "country": item.get("country"),
            "country_code": item.get("country_code"),
            "region": item.get("admin1"),
            "latitude": item["latitude"],
            "longitude": item["longitude"],
            "timezone": item.get("timezone"),
        }
        for item in results
    ]


async def get_forecast(
    latitude: float,
    longitude: float,
    timezone: str,
    start_date: date,
    end_date: date,
) -> dict:
    """Retrieve a daily weather forecast for a location."""

    today = datetime.now(ZoneInfo(timezone)).date()

    if end_date < start_date:
        raise ValueError("End date must not precede start date.")

    if start_date < today:
        raise ValueError("Forecast dates cannot be in the past.")

    if end_date > today + timedelta(days=15):
        raise ValueError("Weather forecasts are available for up to 16 days.")

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "timezone": timezone,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "temperature_unit": "celsius",
        "daily": ",".join(
            [
                "weather_code",
                "temperature_2m_max",
                "temperature_2m_min",
                "precipitation_probability_max",
                "wind_speed_10m_max",
            ]
        ),
    }

    async with httpx.AsyncClient(
        timeout=get_settings().http_timeout,
    ) as client:
        response = await client.get(
            WEATHER_URL,
            params=params,
        )
        response.raise_for_status()

    data = response.json()
    daily = data["daily"]

    forecast = [
        {
            "date": day,
            "weather_code": daily["weather_code"][index],
            "max_temperature_c": daily["temperature_2m_max"][index],
            "min_temperature_c": daily["temperature_2m_min"][index],
            "rain_probability_percent": daily["precipitation_probability_max"][index],
            "max_wind_speed_kmh": daily["wind_speed_10m_max"][index],
        }
        for index, day in enumerate(daily["time"])
    ]

    return {
        "source": "Open-Meteo",
        "timezone": data["timezone"],
        "latitude": latitude,
        "longitude": longitude,
        "forecast": forecast,
    }
