from datetime import date, datetime
from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class TimestampMixin:
    """Provide creation and modification timestamps."""

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )


class User(TimestampMixin, Base):
    """Represent an application user."""

    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid4,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )


class Destination(TimestampMixin, Base):
    """Represent a supported travel destination."""

    __tablename__ = "destinations"

    __table_args__ = (
        UniqueConstraint(
            "city",
            "country_code",
            name="uq_destination_city_country",
        ),
        CheckConstraint(
            "latitude BETWEEN -90 AND 90",
            name="valid_latitude",
        ),
        CheckConstraint(
            "longitude BETWEEN -180 AND 180",
            name="valid_longitude",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid4,
    )

    city: Mapped[str] = mapped_column(
        String(120),
        nullable=False,
    )

    country: Mapped[str] = mapped_column(
        String(120),
        nullable=False,
    )

    country_code: Mapped[str] = mapped_column(
        String(2),
        nullable=False,
    )

    currency: Mapped[str] = mapped_column(
        String(3),
        nullable=False,
    )

    latitude: Mapped[float]
    longitude: Mapped[float]

    timezone: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(Text)


class Attraction(TimestampMixin, Base):
    """Represent a tourist attraction."""

    __tablename__ = "attractions"

    __table_args__ = (
        UniqueConstraint(
            "destination_id",
            "name",
            name="uq_attraction_destination_name",
        ),
        CheckConstraint(
            "estimated_cost >= 0",
            name="non_negative_cost",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid4,
    )

    destination_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "travel.destinations.id",
            ondelete="CASCADE",
        ),
        index=True,
        nullable=False,
    )

    name: Mapped[str] = mapped_column(String(200))

    category: Mapped[str] = mapped_column(String(100))

    description: Mapped[str | None] = mapped_column(Text)

    estimated_cost: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 2),
    )

    currency: Mapped[str] = mapped_column(String(3))


class Trip(TimestampMixin, Base):
    """Represent a user's saved travel plan."""

    __tablename__ = "trips"

    __table_args__ = (
        CheckConstraint(
            "end_date >= start_date",
            name="valid_date_range",
        ),
        CheckConstraint(
            "travelers > 0",
            name="positive_travelers",
        ),
        CheckConstraint(
            "budget >= 0",
            name="non_negative_budget",
        ),
        CheckConstraint(
            "status IN ('planned', 'completed', 'cancelled')",
            name="valid_status",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid4,
    )

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "travel.users.id",
            ondelete="CASCADE",
        ),
        index=True,
    )

    destination_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "travel.destinations.id",
            ondelete="RESTRICT",
        ),
        index=True,
    )

    title: Mapped[str] = mapped_column(String(200))

    origin_city: Mapped[str] = mapped_column(String(120))

    start_date: Mapped[date]
    end_date: Mapped[date]

    travelers: Mapped[int] = mapped_column(default=1)

    budget: Mapped[Decimal] = mapped_column(
        Numeric(14, 2),
    )

    currency: Mapped[str] = mapped_column(
        String(3),
        default="INR",
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="planned",
        server_default="planned",
    )


class ItineraryItem(TimestampMixin, Base):
    """Represent an activity within a travel itinerary."""

    __tablename__ = "itinerary_items"

    __table_args__ = (
        CheckConstraint(
            "day_number > 0",
            name="positive_day_number",
        ),
        CheckConstraint(
            "estimated_cost >= 0",
            name="non_negative_cost",
        ),
        CheckConstraint(
            "sequence > 0",
            name="positive_sequence",
        ),
        UniqueConstraint(
            "trip_id",
            "day_number",
            "sequence",
            name="uq_itinerary_day_sequence",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid4,
    )

    trip_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "travel.trips.id",
            ondelete="CASCADE",
        ),
        index=True,
    )

    day_number: Mapped[int]

    sequence: Mapped[int]

    activity: Mapped[str] = mapped_column(String(250))

    description: Mapped[str | None] = mapped_column(Text)

    location: Mapped[str | None] = mapped_column(
        String(250),
    )

    estimated_cost: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 2),
    )

    currency: Mapped[str] = mapped_column(String(3))


class Expense(TimestampMixin, Base):
    """Represent an estimated expense for a trip."""

    __tablename__ = "expenses"

    __table_args__ = (
        CheckConstraint(
            "amount >= 0",
            name="non_negative_amount",
        ),
        CheckConstraint(
            "category IN ("
            "'transport', 'accommodation', 'food', "
            "'activities', 'shopping', 'other')",
            name="valid_category",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid4,
    )

    trip_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "travel.trips.id",
            ondelete="CASCADE",
        ),
        index=True,
    )

    category: Mapped[str] = mapped_column(String(30))

    description: Mapped[str] = mapped_column(String(250))

    amount: Mapped[Decimal] = mapped_column(
        Numeric(14, 2),
    )

    currency: Mapped[str] = mapped_column(String(3))


class Conversation(TimestampMixin, Base):
    """Represent a user-owned conversation."""

    __tablename__ = "conversations"

    id: Mapped[UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid4,
    )

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "travel.users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(200),
        default="New conversation",
        server_default="New conversation",
        nullable=False,
    )
