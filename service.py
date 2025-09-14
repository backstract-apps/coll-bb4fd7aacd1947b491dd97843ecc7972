from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_locations(db: Session):

    query = db.query(models.Locations)

    locations_all = query.all()
    locations_all = (
        [new_data.to_dict() for new_data in locations_all]
        if locations_all
        else locations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"locations_all": "locations_all"},
    }
    return res


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_all": "customers_all"},
    }
    return res


async def delete_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": "products_deleted"},
    }
    return res


async def get_products(db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": "products_all"},
    }
    return res


async def get_products_product_id(db: Session, product_id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": "products_one"},
    }
    return res


async def post_products(db: Session, raw_data: schemas.PostProducts):
    name: str = raw_data.name
    description: str = raw_data.description
    product_code: str = raw_data.product_code

    record_to_be_added = {
        "name": name,
        "description": description,
        "product_code": product_code,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": "products_inserted_record"},
    }
    return res


async def put_products_product_id(db: Session, raw_data: schemas.PutProductsProductId):
    product_id: int = raw_data.product_id
    name: str = raw_data.name
    description: str = raw_data.description
    product_code: str = raw_data.product_code

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.product_id == product_id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "name": name,
            "product_id": product_id,
            "description": description,
            "product_code": product_code,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()
        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": "products_edited_record"},
    }
    return res


async def get_locations_location_id(db: Session, location_id: int):

    query = db.query(models.Locations)
    query = query.filter(and_(models.Locations.location_id == location_id))

    locations_one = query.first()

    locations_one = (
        (
            locations_one.to_dict()
            if hasattr(locations_one, "to_dict")
            else vars(locations_one)
        )
        if locations_one
        else locations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"locations_one": "locations_one"},
    }
    return res


async def post_locations(db: Session, raw_data: schemas.PostLocations):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_locations = models.Locations(**record_to_be_added)
    db.add(new_locations)
    db.commit()
    db.refresh(new_locations)
    locations_inserted_record = new_locations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"locations_inserted_record": "locations_inserted_record"},
    }
    return res


async def put_locations_location_id(
    db: Session, raw_data: schemas.PutLocationsLocationId
):
    location_id: int = raw_data.location_id
    name: str = raw_data.name

    query = db.query(models.Locations)
    query = query.filter(and_(models.Locations.location_id == location_id))
    locations_edited_record = query.first()

    if locations_edited_record:
        for key, value in {"name": name, "location_id": location_id}.items():
            setattr(locations_edited_record, key, value)

        db.commit()
        db.refresh(locations_edited_record)

        locations_edited_record = (
            locations_edited_record.to_dict()
            if hasattr(locations_edited_record, "to_dict")
            else vars(locations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"locations_edited_record": "locations_edited_record"},
    }
    return res


async def delete_locations_location_id(db: Session, location_id: int):

    query = db.query(models.Locations)
    query = query.filter(and_(models.Locations.location_id == location_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        locations_deleted = record_to_delete.to_dict()
    else:
        locations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"locations_deleted": "locations_deleted"},
    }
    return res


async def get_stock_levels(db: Session):

    query = db.query(models.StockLevels)

    stock_levels_all = query.all()
    stock_levels_all = (
        [new_data.to_dict() for new_data in stock_levels_all]
        if stock_levels_all
        else stock_levels_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stock_levels_all": "stock_levels_all"},
    }
    return res


async def get_stock_levels_stock_level_id(db: Session, stock_level_id: int):

    query = db.query(models.StockLevels)
    query = query.filter(and_(models.StockLevels.stock_level_id == stock_level_id))

    stock_levels_one = query.first()

    stock_levels_one = (
        (
            stock_levels_one.to_dict()
            if hasattr(stock_levels_one, "to_dict")
            else vars(stock_levels_one)
        )
        if stock_levels_one
        else stock_levels_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stock_levels_one": "stock_levels_one"},
    }
    return res


async def post_stock_levels(db: Session, raw_data: schemas.PostStockLevels):
    product_id: int = raw_data.product_id
    location_id: int = raw_data.location_id
    quantity: int = raw_data.quantity

    record_to_be_added = {
        "quantity": quantity,
        "product_id": product_id,
        "location_id": location_id,
    }
    new_stock_levels = models.StockLevels(**record_to_be_added)
    db.add(new_stock_levels)
    db.commit()
    db.refresh(new_stock_levels)
    stock_levels_inserted_record = new_stock_levels.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stock_levels_inserted_record": "stock_levels_inserted_record"},
    }
    return res


async def put_stock_levels_stock_level_id(
    db: Session, raw_data: schemas.PutStockLevelsStockLevelId
):
    stock_level_id: int = raw_data.stock_level_id
    product_id: int = raw_data.product_id
    location_id: int = raw_data.location_id
    quantity: int = raw_data.quantity

    query = db.query(models.StockLevels)
    query = query.filter(and_(models.StockLevels.stock_level_id == stock_level_id))
    stock_levels_edited_record = query.first()

    if stock_levels_edited_record:
        for key, value in {
            "quantity": quantity,
            "product_id": product_id,
            "location_id": location_id,
            "stock_level_id": stock_level_id,
        }.items():
            setattr(stock_levels_edited_record, key, value)

        db.commit()
        db.refresh(stock_levels_edited_record)

        stock_levels_edited_record = (
            stock_levels_edited_record.to_dict()
            if hasattr(stock_levels_edited_record, "to_dict")
            else vars(stock_levels_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stock_levels_edited_record": "stock_levels_edited_record"},
    }
    return res


async def delete_stock_levels_stock_level_id(db: Session, stock_level_id: int):

    query = db.query(models.StockLevels)
    query = query.filter(and_(models.StockLevels.stock_level_id == stock_level_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        stock_levels_deleted = record_to_delete.to_dict()
    else:
        stock_levels_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stock_levels_deleted": "stock_levels_deleted"},
    }
    return res


async def get_suppliers(db: Session):

    query = db.query(models.Suppliers)

    suppliers_all = query.all()
    suppliers_all = (
        [new_data.to_dict() for new_data in suppliers_all]
        if suppliers_all
        else suppliers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_all": "suppliers_all"},
    }
    return res


async def get_suppliers_supplier_id(db: Session, supplier_id: int):

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.supplier_id == supplier_id))

    suppliers_one = query.first()

    suppliers_one = (
        (
            suppliers_one.to_dict()
            if hasattr(suppliers_one, "to_dict")
            else vars(suppliers_one)
        )
        if suppliers_one
        else suppliers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_one": "suppliers_one"},
    }
    return res


async def post_suppliers(db: Session, raw_data: schemas.PostSuppliers):
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details

    record_to_be_added = {"name": name, "contact_details": contact_details}
    new_suppliers = models.Suppliers(**record_to_be_added)
    db.add(new_suppliers)
    db.commit()
    db.refresh(new_suppliers)
    suppliers_inserted_record = new_suppliers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_inserted_record": "suppliers_inserted_record"},
    }
    return res


async def put_suppliers_supplier_id(
    db: Session, raw_data: schemas.PutSuppliersSupplierId
):
    supplier_id: int = raw_data.supplier_id
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.supplier_id == supplier_id))
    suppliers_edited_record = query.first()

    if suppliers_edited_record:
        for key, value in {
            "name": name,
            "supplier_id": supplier_id,
            "contact_details": contact_details,
        }.items():
            setattr(suppliers_edited_record, key, value)

        db.commit()
        db.refresh(suppliers_edited_record)

        suppliers_edited_record = (
            suppliers_edited_record.to_dict()
            if hasattr(suppliers_edited_record, "to_dict")
            else vars(suppliers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_edited_record": "suppliers_edited_record"},
    }
    return res


async def delete_suppliers_supplier_id(db: Session, supplier_id: int):

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.supplier_id == supplier_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        suppliers_deleted = record_to_delete.to_dict()
    else:
        suppliers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_deleted": "suppliers_deleted"},
    }
    return res


async def get_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_one": "customers_one"},
    }
    return res


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    name: str = raw_data.name
    delivery_information: str = raw_data.delivery_information

    record_to_be_added = {"name": name, "delivery_information": delivery_information}
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_inserted_record": "customers_inserted_record"},
    }
    return res


async def put_customers_customer_id(
    db: Session, raw_data: schemas.PutCustomersCustomerId
):
    customer_id: int = raw_data.customer_id
    name: str = raw_data.name
    delivery_information: str = raw_data.delivery_information

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "name": name,
            "customer_id": customer_id,
            "delivery_information": delivery_information,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()
        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_edited_record": "customers_edited_record"},
    }
    return res


async def delete_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_deleted": "customers_deleted"},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": "users_all"},
    }
    return res


async def get_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": "users_one"},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": "users_inserted_record"},
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    name: str = raw_data.name

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {"name": name, "user_id": user_id}.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": "users_edited_record"},
    }
    return res


async def delete_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": "users_deleted"},
    }
    return res


async def get_movements(db: Session):

    query = db.query(models.Movements)

    movements_all = query.all()
    movements_all = (
        [new_data.to_dict() for new_data in movements_all]
        if movements_all
        else movements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movements_all": "movements_all"},
    }
    return res


async def get_movements_movement_id(db: Session, movement_id: int):

    query = db.query(models.Movements)
    query = query.filter(and_(models.Movements.movement_id == movement_id))

    movements_one = query.first()

    movements_one = (
        (
            movements_one.to_dict()
            if hasattr(movements_one, "to_dict")
            else vars(movements_one)
        )
        if movements_one
        else movements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movements_one": "movements_one"},
    }
    return res


async def post_movements(db: Session, raw_data: schemas.PostMovements):
    product_id: int = raw_data.product_id
    quantity: int = raw_data.quantity
    movement_date: str = raw_data.movement_date
    from_location_id: int = raw_data.from_location_id
    to_location_id: int = raw_data.to_location_id
    supplier_id: int = raw_data.supplier_id
    customer_id: int = raw_data.customer_id
    user_id: int = raw_data.user_id

    record_to_be_added = {
        "user_id": user_id,
        "quantity": quantity,
        "product_id": product_id,
        "customer_id": customer_id,
        "supplier_id": supplier_id,
        "movement_date": movement_date,
        "to_location_id": to_location_id,
        "from_location_id": from_location_id,
    }
    new_movements = models.Movements(**record_to_be_added)
    db.add(new_movements)
    db.commit()
    db.refresh(new_movements)
    movements_inserted_record = new_movements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movements_inserted_record": "movements_inserted_record"},
    }
    return res


async def put_movements_movement_id(
    db: Session, raw_data: schemas.PutMovementsMovementId
):
    movement_id: int = raw_data.movement_id
    product_id: int = raw_data.product_id
    quantity: int = raw_data.quantity
    movement_date: str = raw_data.movement_date
    from_location_id: int = raw_data.from_location_id
    to_location_id: int = raw_data.to_location_id
    supplier_id: int = raw_data.supplier_id
    customer_id: int = raw_data.customer_id
    user_id: int = raw_data.user_id

    query = db.query(models.Movements)
    query = query.filter(and_(models.Movements.movement_id == movement_id))
    movements_edited_record = query.first()

    if movements_edited_record:
        for key, value in {
            "user_id": user_id,
            "quantity": quantity,
            "product_id": product_id,
            "customer_id": customer_id,
            "movement_id": movement_id,
            "supplier_id": supplier_id,
            "movement_date": movement_date,
            "to_location_id": to_location_id,
            "from_location_id": from_location_id,
        }.items():
            setattr(movements_edited_record, key, value)

        db.commit()
        db.refresh(movements_edited_record)

        movements_edited_record = (
            movements_edited_record.to_dict()
            if hasattr(movements_edited_record, "to_dict")
            else vars(movements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movements_edited_record": "movements_edited_record"},
    }
    return res


async def delete_movements_movement_id(db: Session, movement_id: int):

    query = db.query(models.Movements)
    query = query.filter(and_(models.Movements.movement_id == movement_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        movements_deleted = record_to_delete.to_dict()
    else:
        movements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movements_deleted": "movements_deleted"},
    }
    return res
