from decimal import Decimal

from sqlalchemy import Numeric
from sqlalchemy.orm import configure_mappers

from app.database.base import Base
from app.database.models import (
    Attraction,
    Conversation,
    Destination,
    Expense,
    ItineraryItem,
    Trip,
    User,
)


def test_models_are_registered() -> None:
    """Verify registration of all application tables."""

    expected_tables = {
        "travel.users",
        "travel.destinations",
        "travel.attractions",
        "travel.trips",
        "travel.itinerary_items",
        "travel.expenses",
        "travel.conversations",
    }

    assert set(Base.metadata.tables) == expected_tables


def test_all_models_have_primary_keys() -> None:
    """Verify that every model has a primary key."""

    models = [
        User,
        Destination,
        Attraction,
        Trip,
        ItineraryItem,
        Expense,
        Conversation,
    ]

    for model in models:
        assert model.__table__.c.id.primary_key


def test_trip_budget_uses_numeric_type() -> None:
    """Verify precise monetary storage."""

    budget_type = Trip.__table__.c.budget.type

    assert isinstance(budget_type, Numeric)
    assert budget_type.precision == 14
    assert budget_type.scale == 2


def test_trip_budget_accepts_decimal() -> None:
    """Verify Decimal-based application values."""

    trip = Trip(
        budget=Decimal("60000.00"),
    )

    assert trip.budget == Decimal("60000.00")


def test_expense_foreign_key() -> None:
    """Verify the expense-to-trip relationship."""

    foreign_keys = Expense.__table__.c.trip_id.foreign_keys

    foreign_key = next(iter(foreign_keys))

    assert foreign_key.target_fullname == "travel.trips.id"
    assert foreign_key.ondelete == "CASCADE"


def test_orm_mappers_are_valid() -> None:
    """Verify SQLAlchemy mapper configuration."""

    configure_mappers()


def test_conversation_model() -> None:
    """Verify conversation table configuration."""

    table = Conversation.__table__

    assert table.name == "conversations"
    assert table.schema == "travel"

    assert table.c.id.primary_key is True
    assert table.c.user_id.nullable is False
    assert table.c.title.nullable is False
    assert table.c.title.type.length == 200

    assert table.c.created_at.nullable is False
    assert table.c.updated_at.nullable is False

    assert table.c.created_at.type.timezone is True
    assert table.c.updated_at.type.timezone is True


def test_conversation_foreign_key() -> None:
    """Verify conversation ownership and cascade configuration."""

    table = Conversation.__table__

    foreign_key = next(iter(table.c.user_id.foreign_keys))

    assert foreign_key.target_fullname == "travel.users.id"
    assert foreign_key.ondelete == "CASCADE"

    assert table.c.user_id.index is True
