from datetime import date, datetime
from decimal import Decimal
from typing import Annotated
from uuid import UUID
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import httpx
from langchain.tools import ToolRuntime
from langchain_core.tools import tool
from pydantic import Field
from sqlalchemy.exc import SQLAlchemyError

from app.agents.context import AgentContext
from app.schemas.itinerary import ItineraryCreate
from app.services.budget_service import calculate_budget
from app.services.currency_service import convert_amount
from app.services.destination_service import (
    compare_destination_data,
    find_attractions,
    find_destination,
    find_destinations,
)
from app.services.itinerary_service import (
    create_itinerary,
    find_itinerary,
    list_itineraries,
)
from app.services.weather_service import (
    get_coordinates,
    get_forecast,
)


@tool
def get_current_date(
    timezone: Annotated[
        str,
        Field(description="IANA timezone, such as Asia/Kolkata"),
    ] = "UTC",
) -> dict:
    """Get the current local date and time for travel planning."""

    try:
        current_time = datetime.now(ZoneInfo(timezone))
    except ZoneInfoNotFoundError:
        return {"error": "Invalid timezone."}

    return {
        "date": current_time.date().isoformat(),
        "time": current_time.isoformat(),
        "timezone": timezone,
    }


@tool
async def get_destination_coordinates(
    city: Annotated[
        str,
        Field(min_length=2, max_length=120),
    ],
    country_code: Annotated[
        str | None,
        Field(description="Optional ISO country code, such as IN"),
    ] = None,
) -> dict:
    """Find geographic coordinates and timezone for a destination."""

    try:
        locations = await get_coordinates(city, country_code)

        return {
            "locations": locations,
            "count": len(locations),
        }

    except httpx.HTTPError:
        return {"error": "Destination lookup is currently unavailable."}


@tool
async def get_weather_forecast(
    latitude: Annotated[float, Field(ge=-90, le=90)],
    longitude: Annotated[float, Field(ge=-180, le=180)],
    timezone: str,
    start_date: date,
    end_date: date,
) -> dict:
    """Retrieve daily weather forecasts for a destination.

    Obtain coordinates and timezone using the destination lookup
    tool first. Forecasts are available up to 16 days ahead.
    """

    try:
        return await get_forecast(
            latitude=latitude,
            longitude=longitude,
            timezone=timezone,
            start_date=start_date,
            end_date=end_date,
        )

    except (ValueError, ZoneInfoNotFoundError) as error:
        return {"error": str(error)}

    except httpx.HTTPError:
        return {"error": "Weather forecast is currently unavailable."}


@tool
async def convert_currency(
    amount: Annotated[Decimal, Field(ge=0, le=1_000_000_000)],
    from_currency: Annotated[
        str,
        Field(description="Source currency code, such as INR"),
    ],
    to_currency: Annotated[
        str,
        Field(description="Target currency code, such as SGD"),
    ],
) -> dict:
    """Convert a travel budget between currencies.

    Uses the latest available reference exchange rate.
    """

    try:
        return await convert_amount(
            amount=amount,
            from_currency=from_currency,
            to_currency=to_currency,
        )

    except ValueError as error:
        return {"error": str(error)}

    except httpx.HTTPError:
        return {"error": "Currency conversion is currently unavailable."}


@tool
async def search_destinations(
    query: Annotated[
        str,
        Field(min_length=1, max_length=120),
    ],
    limit: Annotated[int, Field(ge=1, le=20)] = 10,
) -> dict:
    """Search supported destinations by city or country.

    Returns destination IDs for subsequent database tools.
    """

    try:
        destinations = await find_destinations(query, limit)

        return {
            "destinations": destinations,
            "count": len(destinations),
        }

    except ValueError as error:
        return {"error": str(error)}

    except SQLAlchemyError:
        return {"error": "Destination search is unavailable."}


@tool
async def get_destination_details(
    destination_id: UUID,
) -> dict:
    """Retrieve destination details using a destination ID.

    Obtain the ID from the search_destinations tool.
    Never invent a destination ID.
    """

    try:
        destination = await find_destination(destination_id)

        if destination is None:
            return {"error": "Destination not found."}

        return destination

    except SQLAlchemyError:
        return {"error": "Destination details are unavailable."}


@tool
async def search_attractions(
    destination_id: UUID,
    category: str | None = None,
    limit: Annotated[int, Field(ge=1, le=20)] = 10,
) -> dict:
    """Find attractions for a supported destination.

    Obtain the destination ID from search_destinations.
    Optional categories include nature, heritage, shopping,
    entertainment, religious, adventure and landmark.

    Returned prices are sample estimates, not live prices.
    """

    try:
        attractions = await find_attractions(
            destination_id,
            category,
            limit,
        )

        return {
            "attractions": attractions,
            "count": len(attractions),
        }

    except SQLAlchemyError:
        return {"error": "Attraction search is unavailable."}


@tool
async def compare_destinations(
    destination_ids: Annotated[
        list[UUID],
        Field(min_length=2, max_length=5),
    ],
) -> dict:
    """Retrieve reference data for comparing destinations.

    Obtain destination IDs using search_destinations.
    Returns country, currency, location and descriptions.
    Does not provide live prices or destination rankings.
    """

    try:
        if len(set(destination_ids)) < 2:
            return {"error": "Provide two distinct destinations."}

        return await compare_destination_data(destination_ids)

    except SQLAlchemyError:
        return {"error": "Destination comparison is unavailable."}


Money = Annotated[
    Decimal,
    Field(ge=0, le=1_000_000_000, decimal_places=2),
]


@tool
def calculate_trip_budget(
    travelers: Annotated[int, Field(ge=1, le=50)],
    days: Annotated[int, Field(ge=1, le=90)],
    nights: Annotated[int, Field(ge=0, le=90)],
    budget: Money,
    currency: str,
    transport_per_person: Money,
    accommodation_per_night: Money,
    food_per_person_per_day: Money,
    activities_per_person: Money,
    other_expenses: Money = Decimal("0"),
) -> dict:
    """Calculate total trip expenses and remaining budget.

    All monetary amounts must use the same currency.

    Transport is the entire trip cost per person.
    Accommodation is the total group cost per night.
    Food is the daily cost per person.
    Activities are the entire trip cost per person.
    Other expenses are the total group expenses.

    Use supplied or explicitly identified estimated costs.
    Never represent estimated costs as live prices.
    """

    try:
        return calculate_budget(
            travelers=travelers,
            days=days,
            nights=nights,
            budget=budget,
            currency=currency,
            transport_per_person=transport_per_person,
            accommodation_per_night=accommodation_per_night,
            food_per_person_per_day=food_per_person_per_day,
            activities_per_person=activities_per_person,
            other_expenses=other_expenses,
        )

    except ValueError as error:
        return {"error": str(error)}


@tool
async def save_itinerary(
    itinerary: ItineraryCreate,
    runtime: ToolRuntime[AgentContext],
) -> dict:
    """Save a completed travel itinerary.

    Only use this tool when the user explicitly requests
    that their itinerary be saved.

    Obtain the destination ID from search_destinations.
    Never invent destination IDs or missing trip details.
    """

    try:
        trip = await create_itinerary(
            user_id=runtime.context.user_id,
            itinerary=itinerary,
        )

        return {
            "success": True,
            "trip": trip,
        }

    except ValueError as error:
        return {"error": str(error)}

    except SQLAlchemyError:
        return {"error": "Unable to save the itinerary."}


@tool
async def get_saved_itineraries(
    runtime: ToolRuntime[AgentContext],
    limit: Annotated[int, Field(ge=1, le=20)] = 10,
) -> dict:
    """Retrieve the current user's previously saved trips."""

    try:
        trips = await list_itineraries(
            user_id=runtime.context.user_id,
            limit=limit,
        )

        return {
            "trips": trips,
            "count": len(trips),
        }

    except SQLAlchemyError:
        return {"error": "Unable to retrieve saved trips."}


@tool
async def get_itinerary_details(
    trip_id: UUID,
    runtime: ToolRuntime[AgentContext],
) -> dict:
    """Retrieve a saved trip and its day-wise activities.

    Obtain the trip ID from get_saved_itineraries.
    Never invent a trip ID.
    """

    try:
        itinerary = await find_itinerary(
            user_id=runtime.context.user_id,
            trip_id=trip_id,
        )

        if itinerary is None:
            return {"error": "Itinerary not found."}

        return itinerary

    except SQLAlchemyError:
        return {"error": "Unable to retrieve itinerary details."}


TRAVEL_TOOLS = [
    get_current_date,
    get_destination_coordinates,
    get_weather_forecast,
    convert_currency,
    search_destinations,
    get_destination_details,
    search_attractions,
    compare_destinations,
    calculate_trip_budget,
    save_itinerary,
    get_saved_itineraries,
    get_itinerary_details,
]
