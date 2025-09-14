from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Products(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    product_code: Optional[str]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    product_code: Optional[str]=None
    class Config:
        from_attributes = True


class Locations(BaseModel):
    name: Optional[str]=None


class ReadLocations(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class StockLevels(BaseModel):
    product_id: Optional[int]=None
    location_id: Optional[int]=None
    quantity: Optional[int]=None


class ReadStockLevels(BaseModel):
    product_id: Optional[int]=None
    location_id: Optional[int]=None
    quantity: Optional[int]=None
    class Config:
        from_attributes = True


class Suppliers(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None


class ReadSuppliers(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    class Config:
        from_attributes = True


class Customers(BaseModel):
    name: Optional[str]=None
    delivery_information: Optional[str]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    delivery_information: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class Movements(BaseModel):
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    movement_date: Optional[Any]=None
    from_location_id: Optional[int]=None
    to_location_id: Optional[int]=None
    supplier_id: Optional[int]=None
    customer_id: Optional[int]=None
    user_id: Optional[int]=None


class ReadMovements(BaseModel):
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    movement_date: Optional[Any]=None
    from_location_id: Optional[int]=None
    to_location_id: Optional[int]=None
    supplier_id: Optional[int]=None
    customer_id: Optional[int]=None
    user_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    product_code: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsProductId(BaseModel):
    product_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    product_code: Optional[str]=None

    class Config:
        from_attributes = True



class PostLocations(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutLocationsLocationId(BaseModel):
    location_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostStockLevels(BaseModel):
    product_id: Optional[int]=None
    location_id: Optional[int]=None
    quantity: Optional[int]=None

    class Config:
        from_attributes = True



class PutStockLevelsStockLevelId(BaseModel):
    stock_level_id: Optional[int]=None
    product_id: Optional[int]=None
    location_id: Optional[int]=None
    quantity: Optional[int]=None

    class Config:
        from_attributes = True



class PostSuppliers(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PutSuppliersSupplierId(BaseModel):
    supplier_id: Optional[int]=None
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    name: Optional[str]=None
    delivery_information: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersCustomerId(BaseModel):
    customer_id: Optional[int]=None
    name: Optional[str]=None
    delivery_information: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostMovements(BaseModel):
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    movement_date: Optional[str]=None
    from_location_id: Optional[int]=None
    to_location_id: Optional[int]=None
    supplier_id: Optional[int]=None
    customer_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutMovementsMovementId(BaseModel):
    movement_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    movement_date: Optional[str]=None
    from_location_id: Optional[int]=None
    to_location_id: Optional[int]=None
    supplier_id: Optional[int]=None
    customer_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True

