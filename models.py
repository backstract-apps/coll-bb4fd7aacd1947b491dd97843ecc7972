from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text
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




class Products(Base):
    __tablename__ = 'products'
    product_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    product_code = Column(String, primary_key=False )


class Locations(Base):
    __tablename__ = 'locations'
    location_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )


class StockLevels(Base):
    __tablename__ = 'stock_levels'
    stock_level_id = Column(Integer, primary_key=True, autoincrement=True )
    product_id = Column(Integer, primary_key=False )
    location_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )


class Suppliers(Base):
    __tablename__ = 'suppliers'
    supplier_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    contact_details = Column(String, primary_key=False )


class Customers(Base):
    __tablename__ = 'customers'
    customer_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    delivery_information = Column(String, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )


class Movements(Base):
    __tablename__ = 'movements'
    movement_id = Column(Integer, primary_key=True, autoincrement=True )
    product_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    movement_date = Column(String, primary_key=False )
    from_location_id = Column(Integer, primary_key=False )
    to_location_id = Column(Integer, primary_key=False )
    supplier_id = Column(Integer, primary_key=False )
    customer_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )


