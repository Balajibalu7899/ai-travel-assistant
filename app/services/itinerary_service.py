from collections import defaultdict
from uuid import UUID, uuid4

from sqlalchemy import select

from app.database.connection import session_scope
from app.database.models import (
    Destination,
    ItineraryItem,
    Trip,
)
from app.schemas.itinerary import ItineraryCreate


def serialize_trip(trip: Trip) -> dict:
    """Convert a trip into a serializable dictionary."""

    return {
        "id": str(trip.id),
        "destination_id": str(trip.destination_id),
        "title": trip.title,
        "origin_city": trip.origin_city,
        "start_date": trip.start_date.isoformat(),
        "end_date": trip.end_date.isoformat(),
        "travelers": trip.travelers,
        "budget": str(trip.budget),
        "currency": trip.currency,
        "status": trip.status,
    }


async def create_itinerary(
    user_id: UUID,
    itinerary: ItineraryCreate,
) -> dict:
    """Persist a trip and its activities atomically."""

    async with session_scope() as session:
        destination = await session.get(
            Destination,
            itinerary.destination_id,
        )

        if destination is None:
            raise ValueError("Destination not found.")

        trip = Trip(
            id=uuid4(),
            user_id=user_id,
            destination_id=itinerary.destination_id,
            title=itinerary.title,
            origin_city=itinerary.origin_city,
            start_date=itinerary.start_date,
            end_date=itinerary.end_date,
            travelers=itinerary.travelers,
            budget=itinerary.budget,
            currency=itinerary.currency,
            status="planned",
        )

        session.add(trip)
        await session.flush()

        sequences: dict[int, int] = defaultdict(int)

        for activity in itinerary.activities:
            sequences[activity.day_number] += 1

            item = ItineraryItem(
                trip_id=trip.id,
                day_number=activity.day_number,
                sequence=sequences[activity.day_number],
                activity=activity.activity,
                location=activity.location,
                description=activity.description,
                currency=itinerary.currency,
            )

            session.add(item)

        await session.flush()

        result = serialize_trip(trip)
        result["destination"] = destination.city
        result["activity_count"] = len(itinerary.activities)

        return result


async def list_itineraries(
    user_id: UUID,
    limit: int = 10,
) -> list[dict]:
    """Retrieve trips belonging to the supplied user."""

    statement = (
        select(Trip)
        .where(Trip.user_id == user_id)
        .order_by(Trip.created_at.desc())
        .limit(limit)
    )

    async with session_scope() as session:
        result = await session.scalars(statement)

        return [serialize_trip(trip) for trip in result.all()]


async def find_itinerary(
    user_id: UUID,
    trip_id: UUID,
) -> dict | None:
    """Retrieve a user-owned trip and its activities."""

    async with session_scope() as session:
        statement = select(Trip).where(
            Trip.id == trip_id,
            Trip.user_id == user_id,
        )

        trip = await session.scalar(statement)

        if trip is None:
            return None

        activity_statement = (
            select(ItineraryItem)
            .where(ItineraryItem.trip_id == trip.id)
            .order_by(
                ItineraryItem.day_number,
                ItineraryItem.sequence,
            )
        )

        activities = await session.scalars(activity_statement)

        result = serialize_trip(trip)

        result["activities"] = [
            {
                "day_number": item.day_number,
                "sequence": item.sequence,
                "activity": item.activity,
                "location": item.location,
                "description": item.description,
            }
            for item in activities.all()
        ]

        return result
