import asyncio
from decimal import Decimal

from sqlalchemy.dialects.postgresql import insert

from app.database.connection import (
    close_database_connection,
    session_scope,
)
from app.database.models import Attraction, Destination

DESTINATIONS = [
    {
        "city": "Singapore",
        "country": "Singapore",
        "country_code": "SG",
        "currency": "SGD",
        "latitude": 1.3521,
        "longitude": 103.8198,
        "timezone": "Asia/Singapore",
        "description": "A modern city-state with diverse attractions.",
    },
    {
        "city": "Bangkok",
        "country": "Thailand",
        "country_code": "TH",
        "currency": "THB",
        "latitude": 13.7563,
        "longitude": 100.5018,
        "timezone": "Asia/Bangkok",
        "description": "Known for temples, markets and street food.",
    },
    {
        "city": "Dubai",
        "country": "United Arab Emirates",
        "country_code": "AE",
        "currency": "AED",
        "latitude": 25.2048,
        "longitude": 55.2708,
        "timezone": "Asia/Dubai",
        "description": "Known for architecture, shopping and desert tours.",
    },
    {
        "city": "Tokyo",
        "country": "Japan",
        "country_code": "JP",
        "currency": "JPY",
        "latitude": 35.6762,
        "longitude": 139.6503,
        "timezone": "Asia/Tokyo",
        "description": "A combination of modern technology and tradition.",
    },
    {
        "city": "Panaji",
        "country": "India",
        "country_code": "IN",
        "currency": "INR",
        "latitude": 15.4909,
        "longitude": 73.8278,
        "timezone": "Asia/Kolkata",
        "description": "Goa's capital, known for heritage and nearby beaches.",
    },
]

ATTRACTIONS = {
    "Singapore": [
        ("Gardens by the Bay", "nature", "35.00"),
        ("Universal Studios Singapore", "entertainment", "85.00"),
        ("Merlion Park", "landmark", "0.00"),
    ],
    "Bangkok": [
        ("Grand Palace", "heritage", "500.00"),
        ("Wat Arun", "religious", "200.00"),
        ("Chatuchak Market", "shopping", "0.00"),
    ],
    "Dubai": [
        ("Burj Khalifa", "landmark", "180.00"),
        ("Dubai Mall", "shopping", "0.00"),
        ("Desert Safari", "adventure", "150.00"),
    ],
    "Tokyo": [
        ("Senso-ji Temple", "religious", "0.00"),
        ("Tokyo Skytree", "landmark", "2500.00"),
        ("Shibuya Crossing", "landmark", "0.00"),
    ],
    "Panaji": [
        ("Miramar Beach", "nature", "0.00"),
        ("Fontainhas", "heritage", "0.00"),
        ("Goa State Museum", "museum", "0.00"),
    ],
}


async def seed_database() -> None:
    """Populate initial destination and attraction reference data."""

    async with session_scope() as session:
        for destination in DESTINATIONS:
            statement = insert(Destination).values(**destination)

            statement = statement.on_conflict_do_update(
                index_elements=["city", "country_code"],
                set_={
                    key: value
                    for key, value in destination.items()
                    if key not in {"city", "country_code"}
                },
            ).returning(Destination.id)

            result = await session.execute(statement)
            destination_id = result.scalar_one()

            for name, category, cost in ATTRACTIONS.get(destination["city"], []):
                attraction = insert(Attraction).values(
                    destination_id=destination_id,
                    name=name,
                    category=category,
                    estimated_cost=Decimal(cost),
                    currency=destination["currency"],
                )

                attraction = attraction.on_conflict_do_nothing(
                    index_elements=["destination_id", "name"],
                )

                await session.execute(attraction)


async def main() -> None:
    """Execute database seeding and release connections."""

    try:
        await seed_database()
    finally:
        await close_database_connection()


if __name__ == "__main__":
    asyncio.run(main())
