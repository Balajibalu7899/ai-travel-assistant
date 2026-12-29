import re
from decimal import ROUND_HALF_UP, Decimal

import httpx

from app.core.config import get_settings

CURRENCY_API_URL = "https://api.frankfurter.dev/v2/rate"


async def convert_amount(
    amount: Decimal,
    from_currency: str,
    to_currency: str,
) -> dict:
    """Convert an amount using the latest reference exchange rate."""

    from_currency = from_currency.strip().upper()
    to_currency = to_currency.strip().upper()

    if not amount.is_finite() or amount < 0:
        raise ValueError("Amount must be finite and non-negative.")

    for currency in (from_currency, to_currency):
        if not re.fullmatch(r"[A-Z]{3}", currency):
            raise ValueError("Currency must be a three-letter code.")

    if from_currency == to_currency:
        return {
            "amount": str(amount),
            "from_currency": from_currency,
            "to_currency": to_currency,
            "exchange_rate": "1",
            "converted_amount": str(amount),
            "rate_date": None,
            "source": "Identity conversion",
        }

    url = f"{CURRENCY_API_URL}/{from_currency}/{to_currency}"

    async with httpx.AsyncClient(
        timeout=get_settings().http_timeout,
    ) as client:
        response = await client.get(url)
        response.raise_for_status()

    data = response.json(parse_float=Decimal)

    exchange_rate = Decimal(str(data["rate"]))

    converted_amount = (amount * exchange_rate).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )

    return {
        "amount": str(amount),
        "from_currency": from_currency,
        "to_currency": to_currency,
        "exchange_rate": str(exchange_rate),
        "converted_amount": str(converted_amount),
        "rate_date": data["date"],
        "source": "Frankfurter",
    }
