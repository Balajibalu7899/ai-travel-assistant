from uuid import UUID

from sqlalchemy import func, or_, select

from app.database.connection import session_scope
from app.database.models import Attraction, Destination


def serialize_destination(destination: Destination) -> dict:
    """Convert a destination into a serializable dictionary."""

    return {
        "id": str(destination.id),
        "city": destination.city,
        "country": destination.country,
        "country_code": destination.country_code,
        "currency": destination.currency,
        "latitude": destination.latitude,
        "longitude": destination.longitude,
        "timezone": destination.timezone,
        "description": destination.description,
    }


async def find_destinations(
    query: str,
    limit: int = 10,
) -> list[dict]:
    """Search supported destinations by city or country."""

    query = query.strip()

    if not query:
        raise ValueError("Search query cannot be empty.")

    statement = (
        select(Destination)
        .where(
            or_(
                Destination.city.icontains(query, autoescape=True),
                Destination.country.icontains(query, autoescape=True),
            )
        )
        .order_by(Destination.city)
        .limit(limit)
    )

    async with session_scope() as session:
        result = await session.scalars(statement)

        return [serialize_destination(destination) for destination in result.all()]


async def find_destination(
    destination_id: UUID,
) -> dict | None:
    """Retrieve a destination using its unique identifier."""

    async with session_scope() as session:
        destination = await session.get(
            Destination,
            destination_id,
        )

        if destination is None:
            return None

        return serialize_destination(destination)


async def find_attractions(
    destination_id: UUID,
    category: str | None = None,
    limit: int = 10,
) -> list[dict]:
    """Retrieve attractions belonging to a destination."""

    statement = select(Attraction).where(Attraction.destination_id == destination_id)

    if category:
        statement = statement.where(
            func.lower(Attraction.category) == category.strip().lower()
        )

    statement = statement.order_by(Attraction.name).limit(limit)

    async with session_scope() as session:
        result = await session.scalars(statement)

        return [
            {
                "id": str(attraction.id),
                "name": attraction.name,
                "category": attraction.category,
                "description": attraction.description,
                "estimated_cost": (
                    str(attraction.estimated_cost)
                    if attraction.estimated_cost is not None
                    else None
                ),
                "currency": attraction.currency,
                "price_type": "sample_estimate",
            }
            for attraction in result.all()
        ]


async def compare_destination_data(
    destination_ids: list[UUID],
) -> dict:
    """Retrieve reference information for multiple destinations."""

    statement = select(Destination).where(Destination.id.in_(destination_ids))

    async with session_scope() as session:
        result = await session.scalars(statement)

        destinations = {
            destination.id: serialize_destination(destination)
            for destination in result.all()
        }

        return {
            "destinations": [
                destinations[destination_id]
                for destination_id in destination_ids
                if destination_id in destinations
            ],
            "not_found": [
                str(destination_id)
                for destination_id in destination_ids
                if destination_id not in destinations
            ],
        }
