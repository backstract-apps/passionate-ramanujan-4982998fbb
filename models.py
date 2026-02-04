from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, nullable=True)
    password_hash = Column(String, nullable=True)
    first_name = Column(String, nullable=True)
    last_name = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class Trips(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, autoincrement=True)
    owner_user_id = Column(Integer, nullable=True)
    name = Column(String, nullable=True)
    start_date_dt = Column(Date, nullable=True)
    end_date_dt = Column(Date, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class ItineraryItems(Base):
    __tablename__ = "itinerary_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    trip_id = Column(Integer, nullable=True)
    name = Column(String, nullable=True)
    scheduled_time_dt = Column(DateTime, nullable=True, server_default=text("now()"))
    item_type = Column(String, nullable=True)
    address = Column(String, nullable=True)


class TripCollaborators(Base):
    __tablename__ = "trip_collaborators"

    trip_id = Column(Integer, primary_key=True)
    user_id = Column(Integer, primary_key=True)
    permission_level = Column(String, nullable=True)


class ItemCosts(Base):
    __tablename__ = "item_costs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    item_id = Column(Integer, nullable=True)
    amount = Column(Float, nullable=True)
    is_actual = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


