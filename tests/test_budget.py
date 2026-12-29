from decimal import Decimal

import pytest

from app.services.budget_service import calculate_budget


@pytest.fixture
def budget_inputs() -> dict:
    return {
        "travelers": 2,
        "days": 3,
        "nights": 2,
        "budget": Decimal("30000"),
        "currency": "INR",
        "transport_per_person": Decimal("4000"),
        "accommodation_per_night": Decimal("2500"),
        "food_per_person_per_day": Decimal("1000"),
        "activities_per_person": Decimal("1500"),
    }


def test_calculate_budget(budget_inputs: dict) -> None:
    result = calculate_budget(**budget_inputs)

    assert Decimal(result["total_estimated_cost"]) == Decimal("22000")
    assert Decimal(result["remaining_budget"]) == Decimal("8000")
    assert result["within_budget"] is True


def test_budget_exceeded(budget_inputs: dict) -> None:
    budget_inputs["budget"] = Decimal("10000")

    result = calculate_budget(**budget_inputs)

    assert result["within_budget"] is False
    assert Decimal(result["remaining_budget"]) == Decimal("-12000")


def test_invalid_travelers(budget_inputs: dict) -> None:
    budget_inputs["travelers"] = 0

    with pytest.raises(ValueError, match="positive"):
        calculate_budget(**budget_inputs)


def test_negative_expense(budget_inputs: dict) -> None:
    budget_inputs["transport_per_person"] = Decimal("-100")

    with pytest.raises(ValueError, match="non-negative"):
        calculate_budget(**budget_inputs)
