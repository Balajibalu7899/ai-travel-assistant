from datetime import date
from decimal import Decimal
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator


class ItineraryActivity(BaseModel):
    """Represent an individual travel activity."""

    model_config = ConfigDict(extra="forbid")

    day_number: int = Field(ge=1, le=90)
    activity: str = Field(min_length=1, max_length=250)
    location: str | None = Field(default=None, max_length=250)
    description: str | None = Field(default=None, max_length=2000)


class ItineraryCreate(BaseModel):
    """Validate a travel itinerary before saving."""

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    destination_id: UUID
    title: str = Field(min_length=1, max_length=200)
    origin_city: str = Field(min_length=1, max_length=120)

    start_date: date
    end_date: date

    travelers: int = Field(ge=1, le=50)

    budget: Decimal = Field(
        ge=0,
        max_digits=14,
        decimal_places=2,
    )

    currency: Annotated[
        str,
        Field(pattern=r"^[A-Z]{3}$"),
    ]

    activities: list[ItineraryActivity] = Field(
        min_length=1,
        max_length=300,
    )

    @model_validator(mode="after")
    def validate_itinerary(self) -> "ItineraryCreate":
        """Validate trip duration and activity dates."""

        if self.end_date < self.start_date:
            raise ValueError("Invalid trip date range.")

        days = (self.end_date - self.start_date).days + 1

        if days > 90:
            raise ValueError("Trip duration cannot exceed 90 days.")

        if any(activity.day_number > days for activity in self.activities):
            raise ValueError("Activity falls outside the trip dates.")

        return self
