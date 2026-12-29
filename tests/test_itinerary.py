from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.schemas.itinerary import ItineraryCreate


@pytest.fixture
def itinerary_data() -> dict:
    return {
        "destination_id": str(uuid4()),
        "title": "Singapore Vacation",
        "origin_city": "Bengaluru",
        "start_date": "2027-02-01",
        "end_date": "2027-02-03",
        "travelers": 2,
        "budget": "60000",
        "currency": "INR",
        "activities": [
            {
                "day_number": 1,
                "activity": "Visit Merlion Park",
            },
        ],
    }


def test_valid_itinerary(itinerary_data: dict) -> None:
    itinerary = ItineraryCreate(**itinerary_data)

    assert itinerary.travelers == 2
    assert itinerary.currency == "INR"


def test_invalid_date_range(itinerary_data: dict) -> None:
    itinerary_data["end_date"] = "2027-01-01"

    with pytest.raises(ValidationError):
        ItineraryCreate(**itinerary_data)


def test_activity_outside_trip(itinerary_data: dict) -> None:
    itinerary_data["activities"][0]["day_number"] = 10

    with pytest.raises(ValidationError):
        ItineraryCreate(**itinerary_data)


def test_negative_budget(itinerary_data: dict) -> None:
    itinerary_data["budget"] = "-1000"

    with pytest.raises(ValidationError):
        ItineraryCreate(**itinerary_data)


def test_invalid_currency(itinerary_data: dict) -> None:
    itinerary_data["currency"] = "INVALID"

    with pytest.raises(ValidationError):
        ItineraryCreate(**itinerary_data)
