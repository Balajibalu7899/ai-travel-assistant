import re
from decimal import Decimal


def calculate_budget(
    travelers: int,
    days: int,
    nights: int,
    budget: Decimal,
    currency: str,
    transport_per_person: Decimal,
    accommodation_per_night: Decimal,
    food_per_person_per_day: Decimal,
    activities_per_person: Decimal,
    other_expenses: Decimal = Decimal("0"),
) -> dict:
    """Calculate estimated group travel expenses."""

    currency = currency.strip().upper()

    if not re.fullmatch(r"[A-Z]{3}", currency):
        raise ValueError("Currency must be a three-letter code.")

    if travelers < 1 or days < 1:
        raise ValueError("Travelers and days must be positive.")

    if nights < 0 or nights > days:
        raise ValueError("Nights must be between zero and trip days.")

    amounts = (
        budget,
        transport_per_person,
        accommodation_per_night,
        food_per_person_per_day,
        activities_per_person,
        other_expenses,
    )

    if any(not amount.is_finite() or amount < 0 for amount in amounts):
        raise ValueError("Amounts must be finite and non-negative.")

    transport = transport_per_person * travelers
    accommodation = accommodation_per_night * nights
    food = food_per_person_per_day * days * travelers
    activities = activities_per_person * travelers

    total = transport + accommodation + food + activities + other_expenses

    remaining_budget = budget - total

    return {
        "travelers": travelers,
        "days": days,
        "nights": nights,
        "currency": currency,
        "budget": str(budget),
        "expenses": {
            "transport": str(transport),
            "accommodation": str(accommodation),
            "food": str(food),
            "activities": str(activities),
            "other": str(other_expenses),
        },
        "total_estimated_cost": str(total),
        "remaining_budget": str(remaining_budget),
        "within_budget": remaining_budget >= 0,
        "cost_per_person": str((total / travelers).quantize(Decimal("0.01"))),
        "price_type": "estimate",
    }
